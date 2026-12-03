#!/usr/bin/env python3
"""poop_check.py — read-only ROI frame-differencing checker for cat poop.

Compares a current Frigate living_room frame against a known-clean baseline
and scores each known poop spot (ROI) for a small, dark, compact new blob —
what a poop looks like on the light wood floor, day or IR night.

It does NOT send alerts and does NOT change anything. It prints one JSON
report to stdout and exits:
    0 = all ROIs clean, or first SUSPECT only (WATCH — recorded in state,
        no alert yet), or only HOLDs
    1 = ALERT — same ROI suspect on 2 consecutive runs (state file)
    2 = ABSTAIN — lighting/scene changed so much the comparison is untrusted
    3 = error (missing file, bad image, ...)

Usage:
    python3 poop_check.py --baseline clean.jpg --current now.jpg \
        --roi-set full_frame [--events events.json] [--state state.json]

--events is a Frigate /api/events JSON dump (list). Any event (any label —
labels/sub-labels are unreliable, see README) whose box overlaps an ROI
(expanded by 0.03) counts as "animal recently in ROI" and HOLDs that ROI
for this run instead of scoring it.

Thresholds were tuned on exactly one verified positive: the Nov 23 evening
front-door incident (before 22:54:15 vs after 23:09, 1800x1000 crops).
That poop is ~290 full-res px in a 32x12 px box, patch median gray 74 vs
129 baseline. A cat sitting in the ROI is ~15x bigger — hence the size gate.
See README for the full test table. Dependencies: Pillow, numpy.
"""
import argparse
import json
import os
import sys
from collections import deque
from datetime import datetime, timezone

import numpy as np
from PIL import Image

DIFF_DARK = -35          # gray levels darker than baseline to count as "new dark"
MIN_CLUSTER_PX = 80      # smallest suspect blob, at 1920 px frame width
MAX_CLUSTER_PX = 2000    # bigger than this is an animal / moved object -> HOLD
MAX_BBOX_W = 90          # suspect blob bounding box, px at 1920 width
MAX_BBOX_H = 45
MAX_DARK_FRAC = 0.05     # >5% of ROI dark = something big moved -> HOLD
MAX_CLUSTER_MEDIAN = 105  # suspect blob must be this dark or darker (gray)
MIN_DARKENING = 30       # ... and at least this much darker than the baseline patch
MAX_GLOBAL_SHIFT = 25    # |median(frame)-median(baseline)| above this -> ABSTAIN
EVENT_HOLD_MIN = 20      # events overlapping an ROI within this many minutes -> HOLD
ROI_EXPAND = 0.03        # event-box overlap margin, normalized


def load_gray(path):
    return np.asarray(Image.open(path).convert("L")).astype(int)


def largest_dark_cluster(dark):
    """Largest 4-connected cluster in a boolean array (4x downsampled BFS).

    Returns (n_full_px, bbox_px) with bbox in the array's own pixel coords,
    or (0, None). n is scaled back up x16 (4x4 blocks)."""
    small = dark[::4, ::4]
    seen = np.zeros_like(small, dtype=bool)
    best = 0
    best_box = None
    ys, xs = np.where(small)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]:
            continue
        q = deque([(y0, x0)])
        seen[y0, x0] = True
        n = 0
        mnx = mxx = x0
        mny = mxy = y0
        while q:
            y, x = q.popleft()
            n += 1
            mnx, mxx = min(mnx, x), max(mxx, x)
            mny, mxy = min(mny, y), max(mxy, y)
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if (0 <= ny < small.shape[0] and 0 <= nx < small.shape[1]
                        and small[ny, nx] and not seen[ny, nx]):
                    seen[ny, nx] = True
                    q.append((ny, nx))
        if n > best:
            best = n
            best_box = (int(mnx * 4), int(mxx * 4), int(mny * 4), int(mxy * 4))
    return best * 16, best_box


def score_roi(base, cur, roi, scale):
    """Score one ROI. Returns a dict with verdict CLEAN/SUSPECT/HOLD."""
    h, w = base.shape
    x0, x1 = int(roi[0] * w), int(roi[2] * w)
    y0, y1 = int(roi[1] * h), int(roi[3] * h)
    diff = cur[y0:y1, x0:x1] - base[y0:y1, x0:x1]
    dark = diff <= DIFF_DARK
    dark_frac = float(dark.mean())
    n_cl, bbox = largest_dark_cluster(dark)
    out = {"dark_px": int(dark.sum()), "dark_frac": round(dark_frac, 4),
           "cluster_px": n_cl, "bbox_px": bbox}
    if bbox is not None:
        bx0, bx1, by0, by1 = bbox
        patch_now = cur[y0 + by0:y0 + by1 + 1, x0 + bx0:x0 + bx1 + 1]
        patch_base = base[y0 + by0:y0 + by1 + 1, x0 + bx0:x0 + bx1 + 1]
        out["cluster_median_now"] = float(np.median(patch_now))
        out["cluster_median_base"] = float(np.median(patch_base))
    if n_cl == 0:
        out["verdict"] = "CLEAN"
        return out
    if dark_frac > MAX_DARK_FRAC or n_cl > MAX_CLUSTER_PX * scale:
        out["verdict"] = "HOLD"
        out["reason"] = "change too big for a poop (animal / moved object)"
        return out
    bw = (bbox[1] - bbox[0]) * scale
    bh = (bbox[3] - bbox[2]) * scale
    if (n_cl >= MIN_CLUSTER_PX * scale and bw <= MAX_BBOX_W and bh <= MAX_BBOX_H
            and out.get("cluster_median_now", 999) <= MAX_CLUSTER_MEDIAN
            and out.get("cluster_median_base", 0) - out.get("cluster_median_now", 0) >= MIN_DARKENING):
        out["verdict"] = "SUSPECT"
        out["reason"] = "small dark compact blob, much darker than baseline"
    else:
        out["verdict"] = "CLEAN"
        out["reason"] = "dark change present but not poop-shaped (too big/diffuse/pale)"
    return out


def events_overlapping_rois(events, rois, now_ts):
    """ROIs (by name) that a recent Frigate event box overlaps. Any label."""
    hit = {}
    for e in events or []:
        data = e.get("data") or {}
        box = data.get("box")
        if not box:
            continue
        age_min = (now_ts - e.get("start_time", 0)) / 60.0
        if age_min < 0 or age_min > EVENT_HOLD_MIN:
            continue
        ex0, ey0, ew, eh = box
        ex1, ey1 = ex0 + ew, ey0 + eh
        for name, roi in rois.items():
            if (ex0 < roi[2] + ROI_EXPAND and ex1 > roi[0] - ROI_EXPAND
                    and ey0 < roi[3] + ROI_EXPAND and ey1 > roi[1] - ROI_EXPAND):
                hit.setdefault(name, []).append(
                    {"label": e.get("label"), "sub_label": e.get("sub_label"),
                     "start": e.get("start_time"), "age_min": round(age_min, 1)})
    return hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--current", required=True)
    ap.add_argument("--roi-set", default="full_frame")
    ap.add_argument("--rois", default=os.path.join(os.path.dirname(__file__), "rois.json"))
    ap.add_argument("--events")
    ap.add_argument("--state")
    ap.add_argument("--now-ts", type=float, default=None,
                    help="epoch for the events gate (default: current mtime)")
    args = ap.parse_args()

    try:
        base = load_gray(args.baseline)
        cur = load_gray(args.current)
    except Exception as e:
        print(json.dumps({"error": f"cannot load images: {e}"}), file=sys.stderr)
        return 3
    if base.shape != cur.shape:
        im = Image.open(args.current).convert("L").resize(
            (base.shape[1], base.shape[0]))
        cur = np.asarray(im).astype(int)
    scale = base.shape[1] / 1920.0
    with open(args.rois) as f:
        rois = json.load(f)[args.roi_set]

    now_ts = args.now_ts if args.now_ts is not None else os.path.getmtime(args.current)
    events = None
    if args.events:
        with open(args.events) as f:
            events = json.load(f)
    held = events_overlapping_rois(events, rois, now_ts)

    global_shift = float(abs(np.median(cur) - np.median(base)))
    report = {"baseline": args.baseline, "current": args.current,
              "roi_set": args.roi_set, "frame": list(base.shape),
              "global_median_shift": round(global_shift, 1), "rois": {}}
    overall = "CLEAN"
    if global_shift > MAX_GLOBAL_SHIFT:
        overall = "ABSTAIN"
        report["abstain_reason"] = (f"global median shifted {global_shift:.0f} gray "
                                     "levels — different lighting/day vs night, re-baseline")
    holds = 0  # frame-diff HOLDs only; events-gate HOLDs do not count here
    for name, roi in rois.items():
        if name in held:
            report["rois"][name] = {"verdict": "HOLD",
                                     "reason": "recent Frigate event overlaps ROI",
                                     "events": held[name]}
            continue
        r = score_roi(base, cur, roi, scale)
        report["rois"][name] = r
        if r["verdict"] == "SUSPECT":
            overall = "WATCH"
        elif r["verdict"] == "HOLD":
            holds += 1
    if overall == "CLEAN" and holds >= 2:
        overall = "ABSTAIN"
        report["abstain_reason"] = "2+ ROIs HOLD at once — scene changed, not a spot change"
    report["overall"] = overall

    # Two-consecutive-suspect confirmation (state file).
    if args.state:
        try:
            with open(args.state) as f:
                state = json.load(f)
        except (OSError, ValueError):
            state = {}
        now_iso = datetime.fromtimestamp(now_ts, tz=timezone.utc).isoformat()
        alert_rois = []
        for name, r in report["rois"].items():
            s = state.setdefault(name, {"consecutive": 0, "first_seen": None})
            if r["verdict"] == "SUSPECT":
                s["consecutive"] += 1
                s["first_seen"] = s["first_seen"] or now_iso
                s["last_seen"] = now_iso
                if s["consecutive"] >= 2:
                    alert_rois.append(name)
            elif r["verdict"] == "CLEAN":
                s["consecutive"] = 0
                s["first_seen"] = None
            # HOLD: keep the count, neither confirm nor reset.
        with open(args.state, "w") as f:
            json.dump(state, f, indent=1, sort_keys=True)
        report["state"] = state
        if alert_rois:
            report["overall"] = "ALERT"
            report["alert_rois"] = alert_rois
    print(json.dumps(report, indent=1))
    return {"CLEAN": 0, "WATCH": 0, "ALERT": 1, "ABSTAIN": 2}.get(report["overall"], 0)


if __name__ == "__main__":
    sys.exit(main())
