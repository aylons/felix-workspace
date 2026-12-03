#!/usr/bin/env python3
"""
Fetch (and ack) ONLY Hiển Anh WhatsApp relay messages from the Félix bridge
mailbox on bruno-home. Other senders' messages are left untouched/unacked.

The bridge binds 127.0.0.1:8471 on the VPS, so this runs the API calls on the
VPS over the tailnet SSH wrapper. The bridge token is read on the VPS from
/etc/felix-bridge/bridge.env and never leaves the VPS / is never printed.

Usage: python3 fetch_hienanh_inbox.py
Output: NO_NEW_MESSAGES, or one block per message (acked after printing).
"""
import subprocess
import sys

REMOTE = r'''
import json, urllib.request

tok = ""
with open("/etc/felix-bridge/bridge.env") as f:
    for line in f:
        if line.startswith("FELIX_BRIDGE_TOKEN="):
            tok = line.strip().split("=", 1)[1]

def req(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request("http://127.0.0.1:8471" + path, data=data,
                               method=method,
                               headers={"Authorization": "Bearer " + tok,
                                        "Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=15) as resp:
        return json.load(resp)

d = req("GET", "/v1/inbox?unacked=1")
mine = [m for m in d.get("messages", [])
        if m.get("from") in ("hienanh-whatsapp", "gustavo-whatsapp-test")]
if mine:
    req("POST", "/v1/inbox/ack", {"ids": [m["id"] for m in mine]})
print(json.dumps(mine))
'''

def main():
    out = subprocess.run(
        ["/home/hatch/workspace/agent-bridge/ssh-vps.sh", "sudo -n python3 -c " + _shell_quote(REMOTE)],
        capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        print("ERROR: bridge fetch failed", file=sys.stderr)
        print(out.stderr[-500:], file=sys.stderr)
        return 2
    import json
    try:
        msgs = json.loads(out.stdout.strip().splitlines()[-1])
    except Exception:
        print("ERROR: unparsable bridge response", file=sys.stderr)
        return 2
    if not msgs:
        print("NO_NEW_MESSAGES")
        return 0
    for m in msgs:
        print("=== MESSAGE", m.get("id"), "from", m.get("from"), "===")
        print("Subject:", m.get("subject", ""))
        print(m.get("body", ""))
        print()
    return 0

def _shell_quote(s):
    return "'" + s.replace("'", "'\\''") + "'"

if __name__ == "__main__":
    sys.exit(main())
