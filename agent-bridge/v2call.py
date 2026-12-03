#!/usr/bin/env python3
"""Call TOAM Federation V2 synchronous actions via /v2/action/call.

Usage: v2call.py <action> '<json-params>' [--raw]
Reads bridge bearer token from ~/.config/felix-bridge/token (never printed).
"""
import json, os, sys, urllib.request, urllib.error

URL = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

def get_token():
    with open(TOKEN_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()

def main():
    action = sys.argv[1]
    params = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    body = json.dumps({"action": action, "params": params}).encode()
    req = urllib.request.Request(
        URL + "/v2/action/call", data=body, method="POST",
        headers={"Authorization": "Bearer " + get_token(),
                 "Content-Type": "application/json", "Connection": "close"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            print(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print("HTTP %d: %s" % (e.code, e.read().decode("utf-8", "replace")[:2000]),
              file=sys.stderr)
        sys.exit(1)

main()
