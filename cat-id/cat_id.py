#!/usr/bin/env python3
"""cat-id: tag Frigate pet events with the right cat's name.

Ada is a black cat (dark), Symba is a white cat (bright). Frigate's detector
only outputs class labels (cat/dog) -- and indoors it sometimes calls a cat a
"dog" (there is no dog in this house, so indoor dog events are cats too).

For each finished/settled cat-or-dog event on the indoor cameras that has a
fetchable snapshot, this service crops the detected object's box from the
event snapshot, measures the luminance of the inner region, and writes the
cat's name back as the event's Frigate sub-label:

    median < 95   -> "Ada"
    median > 135  -> "Symba"
    in between    -> ambiguous, leave untagged

Polls the Frigate events API; keeps a persistent processed-IDs state file so
each event is handled exactly once; never overwrites an existing sub-label.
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
LABELS = {"cat", "dog"}
POLL_SECS = int(os.environ.get("CAT_ID_POLL_SECS", "30"))
SETTLE_SECS = 120        # event must be this old before its box/snapshot are trusted
GIVE_UP_SECS = 3600      # stop retrying snapshot fetch after this age
MIN_BOX_PX = 40          # skip boxes smaller than this on either side
ADA_MEDIAN_MAX = 95      # median luminance below this -> Ada (black cat)
SYMBA_MEDIAN_MIN = 135   # median luminance above this -> Symba (white cat)
INNER_FRACTION = 0.6     # measure the center 60% of the box (less background)
STATE_PATH = os.environ.get("CAT_ID_STATE", "/data/processed.json")
LOG_PATH = os.environ.get("CAT_ID_LOG", "/data/cat-id.log")
DRY_RUN = os.environ.get("CAT_ID_DRY_RUN", "") == "1"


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


def luminance_stats(gray_crop):
    """(median, mean) luminance 0-255 from a grayscale PIL image histogram."""
    hist = gray_crop.histogram()
    total = sum(hist)
    if total == 0:
        return None, None
    mean = sum(i * c for i, c in enumerate(hist)) / total
    half = total / 2
    cum = 0
    median = 255
    for i, c in enumerate(hist):
        cum += c
        if cum >= half:
            median = i
            break
    return median, round(mean, 1)


def measure_event(event):
    """Fetch the event snapshot, crop the box's inner region, measure it.

    Returns (median, mean, box_w_px, box_h_px). Raises on fetch/parse errors.
    """
    raw = http_bytes(f"{API}/events/{event['id']}/snapshot.jpg")
    img = Image.open(io.BytesIO(raw)).convert("L")
    width, height = img.size
    x, y, w, h = event["data"]["box"]  # normalized [x, y, width, height]
    box_w, box_h = int(w * width), int(h * height)
    x0, y0 = int(x * width), int(y * height)
    x1, y1 = x0 + box_w, y0 + box_h
    # inner region: center INNER_FRACTION of the box
    mx, my = int(box_w * (1 - INNER_FRACTION) / 2), int(box_h * (1 - INNER_FRACTION) / 2)
    crop = img.crop((x0 + mx, y0 + my, x1 - mx, y1 - my))
    median, mean = luminance_stats(crop)
    return median, mean, box_w, box_h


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
        median, mean, box_w, box_h = measure_event(event)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as e:
        if age > GIVE_UP_SECS:
            log(f"event={eid} cam={cam} label={label} snapshot unavailable "
                f"after {int(age)}s ({e}) -> give up")
            state["processed"][eid] = {"status": "no_snapshot"}
            return True
        log(f"event={eid} cam={cam} label={label} snapshot fetch failed ({e}); will retry")
        return False

    if box_w < MIN_BOX_PX or box_h < MIN_BOX_PX:
        log(f"event={eid} cam={cam} label={label} box {box_w}x{box_h}px "
            f"below {MIN_BOX_PX}px minimum -> skip")
        state["processed"][eid] = {"status": "box_too_small",
                                    "median": median, "mean": mean}
        return True

    if median is None:
        log(f"event={eid} cam={cam} label={label} empty crop -> skip")
        state["processed"][eid] = {"status": "empty_crop"}
        return True

    if median < ADA_MEDIAN_MAX:
        decision = "Ada"
    elif median > SYMBA_MEDIAN_MIN:
        decision = "Symba"
    else:
        decision = None

    if decision is None:
        log(f"event={eid} cam={cam} label={label} median={median} mean={mean} "
            f"-> ambiguous, untagged")
        state["processed"][eid] = {"status": "ambiguous",
                                    "median": median, "mean": mean}
        return True

    if DRY_RUN:
        log(f"event={eid} cam={cam} label={label} median={median} mean={mean} "
            f"-> would tag {decision} (dry run)")
        return False  # do not mark processed in dry run

    try:
        ok = set_sub_label(eid, decision)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError) as e:
        log(f"event={eid} cam={cam} label={label} median={median} mean={mean} "
            f"-> tag {decision} POST failed ({e}); will retry")
        return False

    log(f"event={eid} cam={cam} label={label} median={median} mean={mean} "
        f"-> tagged {decision} (verified={ok})")
    state["processed"][eid] = {"status": "tagged" if ok else "tag_unverified",
                                "median": median, "mean": mean, "decision": decision}
    return True


def poll_once(state):
    url = f"{API}/events?labels=cat,dog&limit=100"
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
    log(f"cat-id starting (dry_run={DRY_RUN}, once={once}, "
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
