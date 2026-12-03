#!/usr/bin/env python3
"""Long-poll /sync watcher for the Regis + Felix room.
Appends new m.room.message events to inbox.log next to this file.
Run after login; token from ~/.config/felix-matrix/token (never printed).
Intended to run as a systemd user service or nohup loop once Gustavo
confirms the login works — do not enable until then.
"""
import json, os, time
from matrix_client import sync_once, api

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inbox.log")
ROOM_HINT = "!W-RjZux2dkF0i-nH60XvSdi-5QlxhaVRPPEOoe8S-ws"

def main():
    while True:
        try:
            res = sync_once(timeout_ms=30000)
            rooms = (res.get("rooms") or {}).get("join") or {}
            for room_id, data in rooms.items():
                for ev in (data.get("timeline") or {}).get("events") or []:
                    if ev.get("type") == "m.room.message":
                        line = json.dumps({"room": room_id, "sender": ev.get("sender"),
                                           "ts": ev.get("origin_server_ts"),
                                           "body": (ev.get("content") or {}).get("body", "")})
                        with open(LOG, "a") as f:
                            f.write(line + "\n")
                        print(line, flush=True)
        except Exception as e:
            print("sync error:", e, flush=True)
            time.sleep(10)

if __name__ == "__main__":
    main()
