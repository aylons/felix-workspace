#!/usr/bin/env python3
"""
Felix side of the agent bridge: poll the mailbox on Gustavo's VPS for new
inbox messages, print them for the cron worker to triage, then ack them
(custody transfer — each message is delivered to Felix exactly once).

Designed to run from a cron job every few minutes:
    python3 ~/workspace/agent-bridge/poll_inbox.py

Config (env, or the token file):
    FELIX_BRIDGE_URL    e.g. https://bridge.example.com   (required)
    FELIX_BRIDGE_TOKEN  bearer token                      (or token file)
Token file: ~/.config/felix-bridge/token  (chmod 600). Env wins if set.

Output:
    NO_NEW_MESSAGES            — inbox empty, nothing to do
    or one block per message, then acks them.

Exit codes: 0 = ok (even when empty), 2 = config/network error.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

URL = os.environ.get("FELIX_BRIDGE_URL", "").rstrip("/")
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")


def get_token():
    tok = os.environ.get("FELIX_BRIDGE_TOKEN", "").strip()
    if tok:
        return tok
    try:
        with open(TOKEN_FILE, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return ""


def req(method, path, payload=None):
    token = get_token()
    if not token:
        raise RuntimeError("no bridge token (set FELIX_BRIDGE_TOKEN or "
                           "~/.config/felix-bridge/token)")
    data = None
    headers = {"Authorization": "Bearer " + token,
               "Connection": "close"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    r = urllib.request.Request(URL + path, data=data, headers=headers,
                               method=method)
    last_err = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(r, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise RuntimeError("bridge HTTP %d on %s %s" % (e.code, method, path))
        except Exception as e:
            # The egress path intermittently drops connections for ~a minute;
            # back off longer so a single run usually rides it out.
            last_err = e
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("bridge %s %s failed after 5 tries: %s"
                       % (method, path, last_err))


def main():
    if not URL:
        print("ERROR: FELIX_BRIDGE_URL is not set", file=sys.stderr)
        return 2
    if not URL.startswith("https://"):
        print("WARNING: bridge URL is not https — bearer token would travel "
              "in cleartext", file=sys.stderr)
    try:
        inbox = req("GET", "/v1/inbox?unacked=1").get("messages", [])
    except Exception as e:
        print("ERROR polling bridge inbox: %s" % e, file=sys.stderr)
        return 2

    if not inbox:
        print("NO_NEW_MESSAGES")
        return 0

    for m in inbox:
        print("--- MESSAGE %s | priority=%s | ts=%s" %
              (m.get("id"), m.get("priority"), m.get("ts")))
        print("from: %s" % m.get("from"))
        if m.get("subject"):
            print("subject: %s" % m.get("subject"))
        print(m.get("body", ""))
        print()

    ids = [m["id"] for m in inbox if m.get("id")]
    try:
        res = req("POST", "/v1/inbox/ack", {"ids": ids})
        print("ACKED %d message(s)" % res.get("acked", 0))
    except Exception as e:
        print("ERROR acking messages (they will be re-delivered next poll): "
              "%s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
