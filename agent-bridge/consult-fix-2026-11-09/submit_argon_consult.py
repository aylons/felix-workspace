#!/usr/bin/env python3
"""Coordinator one-off: submit argon.consult with the required `prompt` param.
Modeled on felix_axi_submit.py. Token read from the standard file, never printed."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

def main():
    qfile = sys.argv[1]
    with open(qfile, encoding="utf-8") as f:
        prompt = f.read()
    with open(TOKEN_FILE, encoding="utf-8") as f:
        tok = f.read().strip()
    body = {
        "caller": "felix",
        "target": "argon",
        "procedure": "argon.consult",
        "params": {"prompt": prompt, "caller": "felix"},
        "priority": "normal",
        "ttl_sec": 172800,
    }
    req = urllib.request.Request(
        BASE + "/v2/axi/submit", data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + tok,
                 "Content-Type": "application/json", "Connection": "close"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print("HTTP", r.status)
            print(r.read().decode("utf-8", "replace")[:800])
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode("utf-8", "replace")[:800])
        sys.exit(1)

main()
