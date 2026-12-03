#!/usr/bin/env python3
"""poller.py — Monday poop-watch: one scoring cycle per run (cron every 2 min).

Fetches the current living_room frame from Frigate (read-only, via the
tailnet SSH wrapper to saopaulo CT 101), scores the three known floor spots
against a saved clean baseline with the prototype scorer from
~/workspace/cat-poop-detector/poop_check.py, and keeps per-spot state.

Alert rule (Gustavo, 2026-11-29): TWO consecutive positive cycles for the
same spot fire ONE Tier 2 alert (felix-notify). The spot's alerted flag
resets when that spot scores CLEAN again, so a later new deposit can alert
again. A HOLD verdict (change too big to be a deposit — a cat sitting
there, a moved object) is neutral: it neither advances nor resets the
count. A whole-frame lighting shift, or 2+ HOLDs at once, makes the cycle
ABSTAIN: logged, state untouched, no alert.

Events gate (added 2026-11-29 after a false SUSPECT at the stair gate on
two evening frames with a person moving nearby): each cycle also fetches
recent living_room Frigate events, and any spot a recent event box
overlaps (the prototype's events_overlapping_rois) is HOLD for this cycle
regardless of its blob score — someone/something was just there, so a
shadow or exposure artifact must not advance the count. Gate HOLDs do not
count toward the 2+ HOLD abstain rule (prototype semantics). If the
events fetch fails, the cycle logs it and runs ungated (fail open).

Modes:
    poller.py            one live cycle (may send one alert per spot)
    poller.py --arm      save the current frame as baseline.jpg, reset state
    poller.py --dry-run  score and log only; uses state_dryrun.json and
                         never sends an alert (crops go to alerts/dryrun/)
Testing overrides:
    --frame FILE         score this image file instead of fetching live
    --baseline FILE      score against this baseline instead of baseline.jpg
    --now-ts EPOCH       reference time for the events gate (default: the
                         frame file's mtime, or now for a live fetch)

Exit codes: 0 = cycle done (clean / watch / hold), 1 = alert fired
(or would fire, in --dry-run), 2 = abstain, 3 = error (fetch failed,
not armed, bad image) — on error the state file is never touched.

Runs for one day only: Monday 2026-11-30, from arming until 14:30 CST
(Symba's vet visit). Dependencies: Pillow, numpy (via poop_check).
"""
import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from zoneinfo import ZoneInfo

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DETECTOR_DIR = os.path.expanduser("~/workspace/cat-poop-detector")
BASELINE_PATH = os.path.join(BASE_DIR, "baseline.jpg")
STATE_PATH = os.path.join(BASE_DIR, "state.json")
STATE_DRYRUN_PATH = os.path.join(BASE_DIR, "state_dryrun.json")
LOG_PATH = os.path.join(BASE_DIR, "poller.log")
ALERTS_DIR = os.path.join(BASE_DIR, "alerts")
CURRENT_PATH = os.path.join(BASE_DIR, ".current.jpg")
ROIS_PATH = os.path.join(DETECTOR_DIR, "rois.json")
NOTIFY_SH = os.path.expanduser("~/workspace/felix-notify/felix-notify.sh")
CT = ZoneInfo("America/Chicago")

sys.path.insert(0, DETECTOR_DIR)
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from poop_check import (load_gray, score_roi, events_overlapping_rois,  # noqa: E402
                        MAX_GLOBAL_SHIFT)

SPOT_NAMES = {
    "gate_post": "stair gate",
    "piano_pedals_right": "piano pedals",
    "front_door_purifier": "front door",
}

SSH_PREFIX = [
    "ssh",
    "-o", "ProxyCommand=python3 /home/hatch/workspace/agent-bridge/tsconnect.py %h %p",
    "-o", "UserKnownHostsFile=/home/hatch/.ssh/known_hosts",
    "-o", "ConnectTimeout=20",
    "-i", "/home/hatch/.ssh/id_ed25519",
    "root@100.96.73.56",
]

FETCH_CMD = SSH_PREFIX + [
    "pct exec 101 -- curl -s http://127.0.0.1:5000/api/living_room/latest.jpg",
]


def now_ct():
    return datetime.now(CT)


def log(msg):
    line = f"{now_ct().isoformat(timespec='seconds')} {msg}"
    try:
        with open(LOG_PATH, "a") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line, file=sys.stderr)


def fetch_frame(dest):
    """Fetch latest.jpg over SSH. Returns True on success (validated JPEG)."""
    tmp = dest + ".tmp"
    try:
        with open(tmp, "wb") as f:
            r = subprocess.run(FETCH_CMD, stdout=f, stderr=subprocess.PIPE,
                               timeout=90)
    except (OSError, subprocess.TimeoutExpired) as e:
        log(f"FETCH FAIL: {e}")
        return False
    if r.returncode != 0:
        log(f"FETCH FAIL: ssh exit {r.returncode}: "
            f"{r.stderr.decode('utf-8', 'replace')[:200]}")
        return False
    try:
        if os.path.getsize(tmp) < 20000:
            log("FETCH FAIL: frame suspiciously small "
                f"({os.path.getsize(tmp)} bytes) — camera/host unhealthy")
            return False
        with Image.open(tmp) as im:
            im.verify()
        with Image.open(tmp) as im:
            if im.size[0] < 1280 or im.size[1] < 720:
                log(f"FETCH FAIL: unexpected frame size {im.size}")
                return False
    except Exception as e:
        log(f"FETCH FAIL: frame is not a valid image: {e}")
        return False
    os.replace(tmp, dest)
    return True


def fetch_events(ref_ts):
    """Fetch living_room events around ref_ts from Frigate (read-only).

    The query window (ref_ts - 1h .. ref_ts + 2min, newest first, limit
    50) makes "recent events" mean recent relative to the frame being
    scored: for a live cycle ref_ts is now; for a --frame test it is the
    frame's own time. events_overlapping_rois then applies its own
    recency window. Returns the event list, or None on any failure —
    the caller logs it and runs the cycle ungated (fail open)."""
    url = ("http://127.0.0.1:5000/api/events?camera=living_room"
           f"&limit=50&after={int(ref_ts) - 3600}&before={int(ref_ts) + 120}")
    cmd = SSH_PREFIX + [f"pct exec 101 -- curl -s '{url}'"]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        log(f"EVENTS FETCH FAIL: {e}")
        return None
    if r.returncode != 0:
        log(f"EVENTS FETCH FAIL: ssh exit {r.returncode}: "
            f"{r.stderr.decode('utf-8', 'replace')[:200]}")
        return None
    try:
        events = json.loads(r.stdout.decode("utf-8", "replace"))
    except ValueError as e:
        log(f"EVENTS FETCH FAIL: bad JSON: {e}")
        return None
    if not isinstance(events, list):
        log("EVENTS FETCH FAIL: response is not a list")
        return None
    return events


def fresh_state():
    return {"armed_at": None,
            "rois": {name: {"consecutive": 0, "alerted": False,
                            "first_seen": None, "last_seen": None,
                            "last_verdict": None}
                     for name in SPOT_NAMES}}


def load_state(path):
    try:
        with open(path) as f:
            s = json.load(f)
        for name in SPOT_NAMES:
            s.setdefault("rois", {}).setdefault(
                name, {"consecutive": 0, "alerted": False, "first_seen": None,
                       "last_seen": None, "last_verdict": None})
        return s
    except (OSError, ValueError):
        return fresh_state()


def save_state(path, state):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def save_alert_crop(frame_path, roi_name, roi, bbox, stamp, dry_run):
    """Save an annotated crop of the ROI (+ the full frame) under alerts/."""
    out_dir = os.path.join(ALERTS_DIR, "dryrun") if dry_run else ALERTS_DIR
    os.makedirs(out_dir, exist_ok=True)
    im = Image.open(frame_path).convert("RGB")
    w, h = im.size
    x0, y0 = int(roi[0] * w), int(roi[1] * h)
    x1, y1 = int(roi[2] * w), int(roi[3] * h)
    m = 40  # context margin, px
    cx0, cy0 = max(0, x0 - m), max(0, y0 - m)
    cx1, cy1 = min(w, x1 + m), min(h, y1 + m)
    crop = im.crop((cx0, cy0, cx1, cy1)).resize(
        ((cx1 - cx0) * 2, (cy1 - cy0) * 2), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    d.rectangle([(x0 - cx0) * 2, (y0 - cy0) * 2, (x1 - cx0) * 2 - 1,
                 (y1 - cy0) * 2 - 1], outline=(255, 200, 0), width=3)
    if bbox is not None:  # bbox is in ROI-subarray pixel coords
        bx0, bx1, by0, by1 = bbox
        d.rectangle([(x0 + bx0 - cx0) * 2, (y0 + by0 - cy0) * 2,
                     (x0 + bx1 - cx0) * 2, (y0 + by1 - cy0) * 2],
                    outline=(255, 0, 0), width=3)
    stem = os.path.join(out_dir, f"{stamp}_{roi_name}")
    crop.save(stem + ".jpg", quality=88)
    im.save(stem + "_full.jpg", quality=85)
    return stem + ".jpg"


def send_alert(roi_name, first_seen_iso, dry_run):
    """Tier 2 via felix-notify. Title/body are wrapped in single quotes:
    the notify wrapper joins its args into one remote command string, and
    the remote shell needs the quotes to keep multi-word values together
    (verified live 2026-11-29). Values are generated here and must never
    contain a single-quote character."""
    spot = SPOT_NAMES[roi_name]
    title = f"Possible deposit: {spot}"
    first_hhmm = first_seen_iso[11:16] if first_seen_iso else "earlier"
    body = (f"First seen {first_hhmm}, confirmed {now_ct():%H:%M} Chicago "
            f"time. Annotated photo saved in the poop-watch alerts folder. "
            f"The sample is wanted within about an hour of appearing.")
    key = f"poopwatch-{roi_name}-{now_ct():%Y%m%d%H%M%S}"
    assert "'" not in title and "'" not in body
    cmd = [NOTIFY_SH, "alert", "--tier", "2",
           "--title", f"'{title}'", "--body", f"'{body}'", "--key", key]
    if dry_run:
        log(f"DRY-RUN would alert: {' '.join(cmd)}")
        return True
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        log(f"ALERT FAIL {roi_name}: {e}")
        return False
    if r.returncode != 0:
        log(f"ALERT FAIL {roi_name}: exit {r.returncode}: "
            f"{(r.stderr or r.stdout)[:200]}")
        return False
    log(f"ALERT SENT {roi_name}: {title} | key {key} | "
        f"{(r.stdout or '').strip()[:160]}")
    return True


def main():
    ap = argparse.ArgumentParser(description="Monday poop-watch poller")
    ap.add_argument("--arm", action="store_true",
                    help="save current frame as baseline and reset state")
    ap.add_argument("--dry-run", action="store_true",
                    help="score and log only; never send an alert")
    ap.add_argument("--frame", help="score this file instead of fetching")
    ap.add_argument("--baseline", help="baseline file (default baseline.jpg)")
    ap.add_argument("--now-ts", type=float, default=None,
                    help="epoch used as 'now' for the events gate "
                         "(default: frame file mtime, or current time)")
    args = ap.parse_args()

    baseline_path = args.baseline or BASELINE_PATH
    state_path = STATE_DRYRUN_PATH if args.dry_run else STATE_PATH
    stamp = now_ct().strftime("%Y%m%d-%H%M%S")

    # ---- obtain the current frame -------------------------------------
    if args.frame:
        frame_path = args.frame
        if not os.path.isfile(frame_path):
            log(f"ERROR: --frame {frame_path} not found")
            return 3
    else:
        if not fetch_frame(CURRENT_PATH):
            return 3  # state untouched, no alert — camera/host offline
        frame_path = CURRENT_PATH

    # ---- arm -----------------------------------------------------------
    if args.arm:
        try:
            im = Image.open(frame_path).convert("RGB")
            tmp = BASELINE_PATH + ".tmp.jpg"
            im.save(tmp, quality=90)
            os.replace(tmp, BASELINE_PATH)
        except Exception as e:
            log(f"ARM FAIL: cannot save baseline: {e}")
            return 3
        state = fresh_state()
        state["armed_at"] = now_ct().isoformat(timespec="seconds")
        save_state(STATE_PATH, state)
        if args.dry_run:
            save_state(STATE_DRYRUN_PATH, state)
        log(f"ARMED: baseline saved from {frame_path} ({im.size[0]}x"
            f"{im.size[1]}), state reset")
        print(json.dumps({"armed": True, "baseline": BASELINE_PATH}))
        return 0

    # ---- score one cycle ------------------------------------------------
    if not os.path.isfile(baseline_path):
        log("ERROR: no baseline — run with --arm first (after Gustavo "
            "confirms the floor is clean)")
        return 3
    try:
        base = load_gray(baseline_path)
        cur = load_gray(frame_path)
    except Exception as e:
        log(f"ERROR: cannot load images: {e}")
        return 3
    if base.shape != cur.shape:
        im = Image.open(frame_path).convert("L").resize(
            (base.shape[1], base.shape[0]))
        cur = np.asarray(im).astype(int)
    scale = base.shape[1] / 1920.0
    with open(ROIS_PATH) as f:
        rois = json.load(f)["full_frame"]

    state = load_state(state_path)
    mode = "dry-run" if args.dry_run else "live"
    now_iso = now_ct().isoformat(timespec="seconds")

    global_shift = float(abs(np.median(cur) - np.median(base)))
    if global_shift > MAX_GLOBAL_SHIFT:
        log(f"cycle mode={mode} overall=ABSTAIN global median shift "
            f"{global_shift:.0f} gray — lighting/day-night changed, "
            f"state untouched")
        print(json.dumps({"overall": "ABSTAIN",
                          "global_median_shift": round(global_shift, 1)}))
        return 2

    # ---- events gate ---------------------------------------------------
    # A spot a recent Frigate event overlaps is HOLD this cycle whatever
    # the blob score says (prototype poop_check semantics, incl. gate
    # HOLDs not counting toward the 2+ HOLD abstain below). Fetch failure
    # fails open: log it and score ungated rather than going blind.
    if args.now_ts is not None:
        ref_ts = args.now_ts
    elif args.frame:
        ref_ts = os.path.getmtime(frame_path)
    else:
        ref_ts = time.time()
    events = fetch_events(ref_ts)
    if events is None:
        gated = {}
        log("events gate unavailable — cycle runs ungated (fail open)")
    else:
        gated = events_overlapping_rois(events, rois, ref_ts)
        if gated:
            log("events gate HOLD: " + ", ".join(sorted(gated)))

    results = {}
    for name, roi in rois.items():
        results[name] = score_roi(base, cur, roi, scale)
    if sum(1 for name, r in results.items()
           if r["verdict"] == "HOLD" and name not in gated) >= 2:
        log(f"cycle mode={mode} overall=ABSTAIN 2+ spots HOLD at once — "
            f"scene changed, state untouched")
        print(json.dumps({"overall": "ABSTAIN",
                          "rois": {k: v["verdict"]
                                   for k, v in results.items()}}))
        return 2

    fired = []
    parts = []
    for name, r in results.items():
        s = state["rois"][name]
        if name in gated:
            r = dict(r, verdict="HOLD", raw_verdict=r["verdict"],
                     gated=True)
            results[name] = r
        s["last_verdict"] = r["verdict"]
        if r["verdict"] == "SUSPECT":
            s["consecutive"] += 1
            s["first_seen"] = s["first_seen"] or now_iso
            s["last_seen"] = now_iso
            parts.append(f"{name}=SUSPECT({s['consecutive']})")
            if s["consecutive"] >= 2 and not s["alerted"]:
                crop = save_alert_crop(frame_path, name, rois[name],
                                       r.get("bbox_px"), stamp, args.dry_run)
                if send_alert(name, s["first_seen"], args.dry_run):
                    s["alerted"] = True
                    fired.append(name)
                    log(f"alert crop saved: {crop}")
        elif r["verdict"] == "CLEAN":
            s["consecutive"] = 0
            s["alerted"] = False
            s["first_seen"] = None
            parts.append(f"{name}=CLEAN")
        else:  # HOLD — neutral: keep count and alerted flag as they are
            parts.append(f"{name}=HOLD(events)" if name in gated
                         else f"{name}=HOLD")
    state["updated"] = now_iso
    save_state(state_path, state)

    overall = "ALERT" if fired else (
        "WATCH" if any(r["verdict"] == "SUSPECT" for r in results.values())
        else "CLEAN")
    log(f"cycle mode={mode} overall={overall} " + " ".join(parts))
    print(json.dumps({"overall": overall, "mode": mode, "fired": fired,
                      "gated": sorted(gated),
                      "rois": {k: {"verdict": v["verdict"],
                                   "cluster_px": v.get("cluster_px"),
                                   "dark_frac": v.get("dark_frac"),
                                   "gated": bool(v.get("gated")),
                                   "raw_verdict": v.get("raw_verdict")}
                               for k, v in results.items()}}))
    return 1 if fired else 0


if __name__ == "__main__":
    sys.exit(main())
