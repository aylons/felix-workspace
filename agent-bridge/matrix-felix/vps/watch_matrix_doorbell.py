#!/usr/bin/env python3
"""Matrix doorbell watcher for bruno-home (built 2026-11-13; v2 2026-11-15; v3 2026-12-03).

v2 CHANGE (2026-11-15, Felix, per Regis's E2EE diagnosis): this watcher must
NEVER call /sync as @felix. It shares the felix-client device (UGXqXt7q9O)
with Felix's E2E client, and every /sync response carries that device's
pending to-device events (m.room_key shares), which Synapse deletes on
delivery — a sync here silently shredded room keys meant for the E2E
client's crypto store ("no megolm session" failures). Instead it polls the
room timeline via GET /rooms/{room}/messages (dir=b), which never touches
the to-device stream. Poll interval 5 s keeps doorbell latency in the same
~7-10 s band the long-poll achieved.

v3 CHANGES (2026-12-03, Felix, at Gustavo's direction after the
computing-park miss):
1. NO LOCALHOST SERVICE CALLS (Gustavo's standing rule, 2026-12-03): every
   service is addressed by its full DNS hostname, by service, even when it
   resolves to this same machine. The homeserver is
   https://matrix.aylons.com (it left bruno-home in the late-Nov migration;
   the old http://127.0.0.1:6167 endpoint silently died and this watcher
   logged 12,209 poll errors without waking anyone). The bridge is
   https://ssh.aylons.com (the edge proxy's service name). Both endpoints
   are recorded in the canonical reference:
   /home/aylons/projects/toam/reference/servers/service-endpoints.org
2. FAILURE ALARM: after ALARM_THRESHOLD consecutive poll failures, post ONE
   felix.service_alert request to the bridge (which wakes Felix's worker,
   which reports to Gustavo). Re-arms after the first successful poll;
   while failures persist, re-attempts the alarm at most every
   ALARM_RETRY_SEC. Alarm state persists in state.json across restarts.

Behaviour otherwise unchanged: on a NEW m.room.message / m.room.encrypted
from anyone other than @felix in the 'Regis + Felix' room, POST a doorbell
ping into the Faifo bridge, procedure felix.matrix_doorbell, identifiers
only (sender, event_id, origin_server_ts) — never message substance.

State (fired event_ids + watermark + alarm state) persists in state.json
so restarts do not re-fire old messages. First run consumes the current
backlog silently.

Tokens (never printed): matrix token + bridge bearer are read from files
in CONFIG_DIR (mode 600).

Modes:
  (default)        run the poll loop forever (systemd)
  --selftest FILE  process one fixture sync JSON; doorbell POSTs are real
                   but marked synthetic=true so the woken worker settles
                   without posting anything in the room.
"""
import json, os, subprocess, sys, time, urllib.parse

BASE = os.environ.get("DOORBELL_DIR", os.path.expanduser("~/matrix-doorbell"))
HS = os.environ.get("DOORBELL_HS", "https://matrix.aylons.com")
BRIDGE = os.environ.get("DOORBELL_BRIDGE", "https://ssh.aylons.com")
ROOM = "!W-RjZux2dkF0i-nH60XvSdi-5QlxhaVRPPEOoe8S-ws"
SELF = "@felix:matrix.aylons.com"
TOKEN_FILE = os.path.join(BASE, "token")
BRIDGE_TOKEN_FILE = os.path.join(BASE, "bridge_token")
STATE_FILE = os.path.join(BASE, "state.json")
MAX_FIRED = 300
POLL_SEC = 5
PAGE_LIMIT = 50
MSG_TYPES = ("m.room.message", "m.room.encrypted")
ALARM_THRESHOLD = 12          # consecutive poll failures before alarming
ALARM_RETRY_SEC = 1800        # min seconds between alarm attempts while down


def read_secret(path):
    with open(path) as f:
        return f.read().strip()


def log(*a):
    print(time.strftime("%Y-%m-%dT%H:%M:%S"), *a, flush=True)


def curl_json(method, url, token=None, body=None, timeout=75):
    args = ["curl", "-sS", "-m", str(timeout), "--noproxy", "*",
            "-X", method, "-H", "Content-Type: application/json"]
    if token:
        args += ["-H", "Authorization: Bearer " + token]
    if body is not None:
        args += ["-d", json.dumps(body)]
    args.append(url)
    p = subprocess.run(args, capture_output=True, timeout=timeout + 15)
    if p.returncode != 0:
        raise RuntimeError("curl failed: " + p.stderr.decode()[:200])
    return json.loads(p.stdout or b"{}")


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"fired": [], "initialised": False}


def save_state(st):
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.replace(tmp, STATE_FILE)


def bridge_submit(procedure, payload, caller):
    body = {
        "caller": caller,
        "target": "felix",
        "procedure": procedure,
        "params": {"query": json.dumps(payload), "caller": caller, **payload},
        "priority": "high",
        "ttl_sec": 3600,
    }
    return curl_json("POST", BRIDGE + "/v2/axi/submit",
                     token=read_secret(BRIDGE_TOKEN_FILE), body=body, timeout=30)


def doorbell(ev, synthetic=False):
    payload = {
        "doorbell": "matrix",
        "room": ROOM,
        "sender": ev.get("sender"),
        "event_id": ev.get("event_id"),
        "origin_server_ts": ev.get("origin_server_ts"),
        "synthetic": synthetic,
    }
    res = bridge_submit("felix.matrix_doorbell", payload, caller="felix")
    log("doorbell posted:", json.dumps(payload), "->", json.dumps(res)[:200])
    return res


def alarm_if_needed(st, err_text):
    """Post one service alert when poll failures cross the threshold.

    Returns True if an alarm was posted (or was already active and not yet
    due for a retry). Persists alarm bookkeeping into st; caller saves.
    """
    now = time.time()
    if st.get("alarm_active"):
        if now - float(st.get("last_alarm_attempt") or 0) < ALARM_RETRY_SEC:
            return True
    payload = {
        "alert": "matrix-doorbell poll failing",
        "service": "matrix-doorbell watcher on bruno-home",
        "homeserver": HS,
        "consecutive_failures": st.get("consecutive_errors"),
        "first_failure_ts": st.get("first_error_ts"),
        "last_error": str(err_text)[:300],
        "synthetic": False,
    }
    st["last_alarm_attempt"] = now
    try:
        res = bridge_submit("felix.service_alert", payload,
                            caller="felix-doorbell-watchdog")
        st["alarm_active"] = True
        log("ALARM posted:", json.dumps(payload), "->", json.dumps(res)[:200])
        return True
    except Exception as e:
        log("ALARM post failed:", e)
        return False


def _fire_from_events(events, st, synthetic=False, fire=True):
    """Fire doorbells for new non-self message events, oldest first."""
    fired = set(st.get("fired") or [])
    count = 0
    for ev in reversed(list(events)):
        if ev.get("type") not in MSG_TYPES:
            continue
        if ev.get("sender") == SELF:
            continue
        eid = ev.get("event_id")
        if not eid or eid in fired:
            continue
        if fire:
            doorbell(ev, synthetic=synthetic)
        fired.add(eid)
        count += 1
    st["fired"] = list(fired)[-MAX_FIRED:]
    return count


def process_events(res, st, synthetic=False, fire=True):
    """Selftest path: consume a /sync-shaped fixture (unchanged from v1)."""
    rooms = (res.get("rooms") or {}).get("join") or {}
    events = []
    for room_id, data in rooms.items():
        if room_id != ROOM:
            continue
        events.extend((data.get("timeline") or {}).get("events") or [])
    return _fire_from_events(list(reversed(events)), st,
                             synthetic=synthetic, fire=fire)


def poll_messages():
    """Latest timeline page for the room (newest first). No /sync, ever."""
    params = {"dir": "b", "limit": PAGE_LIMIT}
    url = (HS + "/_matrix/client/v3/rooms/" + urllib.parse.quote(ROOM, safe="")
           + "/messages?" + urllib.parse.urlencode(params))
    res = curl_json("GET", url, token=read_secret(TOKEN_FILE), timeout=30)
    return res.get("chunk") or []


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--selftest":
        with open(sys.argv[2]) as f:
            fixture = json.load(f)
        st = load_state()
        n = process_events(fixture, st, synthetic=True, fire=True)
        save_state(st)
        log(f"selftest: fired {n} synthetic doorbell(s)")
        return
    st = load_state()
    st.pop("next_batch", None)  # v1 leftover; /sync state is meaningless now
    if not st.get("initialised"):
        # Initialise: consume current backlog silently so old, already
        # answered messages never fire doorbells.
        chunk = poll_messages()
        skipped = _fire_from_events(chunk, st, fire=False)
        st["initialised"] = True
        save_state(st)
        log(f"initialised watermark; skipped {skipped} backlog message(s)")
    log("doorbell watcher v3 running (timeline polling via", HS,
        ", bridge", BRIDGE, "); room", ROOM)
    while True:
        try:
            chunk = poll_messages()
            n = _fire_from_events(chunk, st, fire=True)
            if st.get("consecutive_errors") or st.get("alarm_active"):
                log("poll recovered after", st.get("consecutive_errors"),
                    "consecutive failure(s); alarm re-armed")
            st["consecutive_errors"] = 0
            st["first_error_ts"] = None
            st["alarm_active"] = False
            save_state(st)
            if n:
                log("poll ok; doorbells fired:", n)
        except Exception as e:
            st["consecutive_errors"] = int(st.get("consecutive_errors") or 0) + 1
            if not st.get("first_error_ts"):
                st["first_error_ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            log("poll error:", e, "(consecutive:", st["consecutive_errors"], ")")
            if st["consecutive_errors"] >= ALARM_THRESHOLD:
                alarm_if_needed(st, e)
            save_state(st)
            time.sleep(10)
        time.sleep(POLL_SEC)


if __name__ == "__main__":
    main()
