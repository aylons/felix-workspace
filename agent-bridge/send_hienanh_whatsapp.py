#!/usr/bin/env python3
"""
Send a WhatsApp text FROM the Bruno Concierge number (Evolution API instance
hienanh_concierge on bruno-home) to a recipient — used by Félix to reply to
Hiển Anh (default recipient: her number, 13098257262).

The Evolution API key is read on the VPS from the evolution_api container's
environment and never leaves the VPS / is never printed.

Usage: python3 send_hienanh_whatsapp.py [--to 13098257262] "message text"
Prints only the HTTP status / Evolution response status.
"""
import subprocess
import sys

REMOTE = r'''
import json, os, subprocess, sys, urllib.request

to = sys.argv[1]
text = sys.argv[2]
key = subprocess.run(["docker", "exec", "evolution_api", "printenv",
                      "AUTHENTICATION_API_KEY"],
                     capture_output=True, text=True).stdout.strip()
payload = json.dumps({"number": to, "text": text, "delay": 800}).encode()
r = urllib.request.Request(
    "http://127.0.0.1:8085/message/sendText/hienanh_concierge", data=payload,
    method="POST",
    headers={"apikey": key, "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(r, timeout=20) as resp:
        body = json.load(resp)
        print("HTTP", resp.status, "status:", body.get("status"),
              "to:", body.get("key", {}).get("remoteJid"))
except urllib.error.HTTPError as e:
    print("HTTPError", e.code, e.read()[:300])
    sys.exit(1)
'''

def main():
    args = sys.argv[1:]
    to = "13098257262"
    if args and args[0] == "--to":
        to = args[1]
        args = args[2:]
    if len(args) != 1:
        print("usage: send_hienanh_whatsapp.py [--to NUMBER] \"text\"", file=sys.stderr)
        return 2
    remote_cmd = "sudo -n python3 -c %s %s %s" % (
        _q(REMOTE), _q(to), _q(args[0]))
    out = subprocess.run(["/home/hatch/workspace/agent-bridge/ssh-vps.sh", remote_cmd],
                         capture_output=True, text=True, timeout=120)
    print(out.stdout.strip())
    if out.returncode != 0:
        print(out.stderr[-500:], file=sys.stderr)
        return 1
    return 0

def _q(s):
    return "'" + s.replace("'", "'\\''") + "'"

if __name__ == "__main__":
    sys.exit(main())
