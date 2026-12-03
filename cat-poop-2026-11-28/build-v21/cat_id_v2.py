#!/usr/bin/env python3
"""cat-id v2: tag Frigate events with who is actually in them -- cats AND people.

Frigate's detector only outputs class labels (cat/dog/person) and indoors it
mixes them up freely: cats get called "dog" or "person", and people bending
over get called "dog". v1 trusted the label and a single global luminance
threshold, which failed in the living room at night (2026-11-23): Symba (white)
measured median 87-104 in IR at ~6 m and was tagged "Ada", and three people
were tagged "Ada" too.

v2 changes, calibrated on visually verified ground truth from 2026-11-23
(see /data/training_labels.json):

1. Routing by box GEOMETRY first, not Frigate's label. A person-sized box
   (height >= 0.34 of frame, or height >= 0.26 with width >= 0.10) goes down
   the person path whatever the label says; cat-sized boxes go down the cat
   path even when Frigate called them "person" (it does, for cats, often).

2. Cat ID by inner-crop median luminance with PER-CAMERA bands, because IR
   exposure/distance differ per camera:
       living_room:  Ada <= 50,  Symba >= 70   (samples: Ada 18/24, Symba 87/104)
       kitchen_cam:  Ada <= 100, Symba >= 120  (samples: Ada 46-85, Symba 136/141)
       laundry:      Ada <= 95,  Symba >= 135  (no samples yet; v1 defaults)
   Between the bands: ambiguous, leave untagged.

3. Person ID (v1, deliberately conservative -- clothing changes break
   luminance cues, so most person events stay untagged while training data
   accumulates):
     - Leo (child): small box standing on the floor.
     - Gustavo / Hien Anh (living_room only, where the samples come from):
       dark-fraction of the top 18% and the mid band of the box.
   Every measured event's features are appended to /data/features.jsonl so
   the bands can be re-fit as labelled samples accumulate.

Never overwrites an existing sub-label. Polls the events API; persistent
processed-IDs state so each event is handled exactly once.
"""

import io
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

from PIL import Image

API = os.environ.get("FRIGATE_API", "http://127.0.0.1:5000/api")
CAMERAS = {"living_room", "kitchen_cam", "laundry"}
LABELS = {"cat", "dog", "person"}
POLL_SECS = int(os.environ.get("CAT_ID_POLL_SECS", "30"))
SETTLE_SECS = 120        # event must be this old before its box/snapshot are trusted
GIVE_UP_SECS = 3600      # stop retrying snapshot fetch after this age
MIN_BOX_PX = 40          # skip boxes smaller than this on either side
INNER_FRACTION = 0.6     # measure the center 60% of the box (less background)
STATE_PATH = os.environ.get("CAT_ID_STATE", "/data/processed.json")
LOG_PATH = os.environ.get("CAT_ID_LOG", "/data/cat-id.log")
FEATURES_PATH = os.environ.get("CAT_ID_FEATURES", "/data/features.jsonl")
DRY_RUN = os.environ.get("CAT_ID_DRY_RUN", "") == "1"

# per-camera (ada_max_median, symba_min_median)
CAT_BANDS = {
    "living_room": (50, 70),
    "kitchen_cam": (100, 120),
    "laundry": (95, 135),
}
DEFAULT_BAND = (95, 135)


def log(msg):
    line = f"{datetime.now(timezone.utc).isoformat(timespec='seconds')} {msg}"
    print(line, flush=True)
    try:
        with open(LOG_PATH, "a") as f:
            f.write(line + "\n")
    except OSError:
        pass


def http_json(url, payload=None):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode())


def http_bytes(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read()


def load_state():
    try:
        with open(STATE_PATH) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return {"processed": {}}


def save_state(state):
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=1, sort_keys=True)
    os.replace(tmp, STATE_PATH)


def _stats(gray):
    """(median, mean, frac_dark<70, frac_bright>160) from a grayscale crop."""
    hist = gray.histogram()
    total = sum(hist)
    if total == 0:
        return None, None, None, None
    mean = sum(i * c for i, c in enumerate(hist)) / total
    cum = 0
    median = 255
    for i, c in enumerate(hist):
        cum += c
        if cum >= total / 2:
            median = i
            break
    frac_dark = sum(hist[:70]) / total
    frac_bright = sum(hist[160:]) / total
    return median, round(mean, 1), round(frac_dark, 3), round(frac_bright, 3)


def measure_event(event):
    """Fetch the event snapshot and compute the feature dict. Raises on errors."""
    raw = http_bytes(f"{API}/events/{event['id']}/snapshot.jpg")
    img = Image.open(io.BytesIO(raw)).convert("L")
    width, height = img.size
    x, y, w, h = event["data"]["box"]  # normalized [x, y, width, height]
    box_w, box_h = int(w * width), int(h * height)
    x0, y0 = int(x * width), int(y * height)
    box = img.crop((x0, y0, x0 + box_w, y0 + box_h))
    mx, my = int(box_w * (1 - INNER_FRACTION) / 2), int(box_h * (1 - INNER_FRACTION) / 2)
    inner = box.crop((mx, my, box_w - mx, box_h - my))
    median, mean, frac_dark, frac_bright = _stats(inner)
    bw, bh = max(box_w, 1), max(box_h, 1)
    top18 = box.crop((0, 0, bw, max(2, int(bh * 0.18))))
    mid = box.crop((0, int(bh * 0.35), bw, max(3, int(bh * 0.70))))
    _, _, top18_dark, _ = _stats(top18)
    _, _, mid_dark, _ = _stats(mid)
    return {
        "median": median, "mean": mean,
        "frac_dark": frac_dark, "frac_bright": frac_bright,
        "top18_dark": top18_dark, "mid_dark": mid_dark,
        "box_w_frac": round(w, 3), "box_h_frac": round(h, 3),
        "box_top": round(y, 3), "box_bottom": round(y + h, 3),
        "box_left": round(x, 3), "box_right": round(x + w, 3),
        "box_w_px": box_w, "box_h_px": box_h,
    }


def is_person_shape(f):
    """Person-sized box, whatever Frigate called it."""
    return f["box_h_frac"] >= 0.34 or (
        f["box_h_frac"] >= 0.26 and f["box_w_frac"] >= 0.10)


def classify_cat(camera, f):
    ada_max, symba_min = CAT_BANDS.get(camera, DEFAULT_BAND)
    if f["median"] is None:
        return None
    if f["median"] <= ada_max:
        return "Ada"
    if f["median"] >= symba_min:
        return "Symba"
    return None


def classify_person(camera, f):
    """Conservative v1 person ID. Returns a name or None."""
    # Leo: a small person standing on the floor. The bottom/edge conditions
    # matter: partial adults cut off by the frame edge or the counter mimic
    # a child's size (four such false Leos in the first live run, 2026-11-23).
    if (0.28 <= f["box_h_frac"] <= 0.42 and f["box_w_frac"] <= 0.20
            and f["box_bottom"] >= 0.88
            and f["box_left"] >= 0.02 and f["box_right"] <= 0.98):
        return "Leo"
    # Adult split is calibrated on living-room IR samples only.
    if camera != "living_room":
        return None
    if f["top18_dark"] is None or f["mid_dark"] is None:
        return None
    # Adult men: Gustavo (1.83 m) vs YJ (living at the house from
    # 2026-11-23). YJ's verified arrival samples (2026-11-23 23:56) killed
    # the height idea: his box heights (0.613/0.619) sit inside Gustavo's
    # range (0.52-0.68). The only separation seen so far is mid_dark --
    # Gustavo's dark home clothes read 0.43-0.69, YJ's puffer read
    # 0.21/0.32 -- which is clothing, not identity. So: the male pattern
    # below tags Gustavo; there is deliberately NO YJ auto-tag yet. A man
    # who fails the pattern stays unidentified rather than risk a wrong
    # name; YJ samples accumulate in the training log for a re-fit.
    if (f["box_h_frac"] >= 0.50 and f["top18_dark"] >= 0.40
            and f["mid_dark"] >= 0.40):
        return "Gustavo"
    if (f["box_h_frac"] >= 0.45 and f["top18_dark"] <= 0.30
            and f["mid_dark"] <= 0.30):
        return "Hien-Anh"  # Frigate truncates sub-labels at spaces
    return None


def log_features(event, f, kind, decision, status):
    rec = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "event": event["id"], "camera": event["camera"],
           "frigate_label": event["label"], "kind": kind,
           "decision": decision, "status": status, **f}
    try:
        with open(FEATURES_PATH, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
    except OSError:
        pass


def set_sub_label(event_id, name):
    """POST the sub-label, then read the event back to verify. Returns bool."""
    resp = http_json(f"{API}/events/{event_id}/sub_label", {"subLabel": name})
    if not resp.get("success"):
        log(f"event={event_id} sub_label POST not successful: {resp}")
        return False
    time.sleep(1)
    check = http_json(f"{API}/events/{event_id}")
    return check.get("sub_label") == name


def process_event(event, state):
    """Handle one candidate event. Returns True if it is now fully processed."""
    eid = event["id"]
    cam, label = event["camera"], event["label"]
    age = time.time() - event["start_time"]

    if event.get("sub_label"):
        log(f"event={eid} cam={cam} label={label} already tagged "
            f"sub_label={event['sub_label']!r} -> skip")
        state["processed"][eid] = {"status": "already_tagged"}
        return True

    if event.get("end_time") is None and age < SETTLE_SECS:
        return False  # still settling; retry next poll

    try:
        f = measure_event(event)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as e:
        if age > GIVE_UP_SECS:
            log(f"event={eid} cam={cam} label={label} snapshot unavailable "
                f"after {int(age)}s ({e}) -> give up")
            state["processed"][eid] = {"status": "no_snapshot"}
            return True
        log(f"event={eid} cam={cam} label={label} snapshot fetch failed ({e}); will retry")
        return False

    if f["box_w_px"] < MIN_BOX_PX or f["box_h_px"] < MIN_BOX_PX:
        log(f"event={eid} cam={cam} label={label} box {f['box_w_px']}x{f['box_h_px']}px "
            f"below {MIN_BOX_PX}px minimum -> skip")
        state["processed"][eid] = {"status": "box_too_small", **f}
        return True

    if f["median"] is None:
        log(f"event={eid} cam={cam} label={label} empty crop -> skip")
        state["processed"][eid] = {"status": "empty_crop"}
        return True

    if is_person_shape(f):
        kind = "person"
        decision = classify_person(cam, f)
        status = "tagged" if decision else "person_unidentified"
    else:
        kind = "cat"
        decision = classify_cat(cam, f)
        status = "tagged" if decision else "ambiguous"

    feat = (f"median={f['median']} mean={f['mean']} fd={f['frac_dark']} "
            f"fb={f['frac_bright']} t18={f['top18_dark']} mid={f['mid_dark']} "
            f"box={f['box_w_frac']}x{f['box_h_frac']}")

    if decision is None:
        log(f"event={eid} cam={cam} label={label} kind={kind} {feat} -> {status}")
        log_features(event, f, kind, None, status)
        state["processed"][eid] = {"status": status, "kind": kind, **f}
        return True

    if DRY_RUN:
        log(f"event={eid} cam={cam} label={label} kind={kind} {feat} "
            f"-> would tag {decision} (dry run)")
        return False  # do not mark processed in dry run

    try:
        ok = set_sub_label(eid, decision)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError) as e:
        log(f"event={eid} cam={cam} label={label} kind={kind} {feat} "
            f"-> tag {decision} POST failed ({e}); will retry")
        return False

    log(f"event={eid} cam={cam} label={label} kind={kind} {feat} "
        f"-> tagged {decision} (verified={ok})")
    log_features(event, f, kind, decision, "tagged" if ok else "tag_unverified")
    state["processed"][eid] = {"status": "tagged" if ok else "tag_unverified",
                               "kind": kind, "decision": decision, **f}
    return True


def poll_once(state):
    url = f"{API}/events?labels=cat,dog,person&limit=100"
    events = http_json(url)
    candidates = [
        e for e in events
        if e.get("camera") in CAMERAS and e.get("label") in LABELS
        and e["id"] not in state["processed"]
    ]
    candidates.sort(key=lambda e: e["start_time"])  # oldest first
    changed = False
    for event in candidates:
        if process_event(event, state):
            changed = True
            save_state(state)
    return changed


def main():
    once = "--once" in os.sys.argv
    state = load_state()
    log(f"cat-id v2 starting (dry_run={DRY_RUN}, once={once}, "
        f"already_processed={len(state['processed'])})")
    while True:
        try:
            poll_once(state)
        except Exception as e:  # keep the service alive on API hiccups
            log(f"poll error: {e!r}")
        if once:
            break
        time.sleep(POLL_SECS)


if __name__ == "__main__":
    main()
