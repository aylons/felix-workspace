#!/usr/bin/env python3
"""Discover helper: POST /v2/axi/discover with a JSON body from argv file.
Usage: axi_discover.py <body_json_file> [outfile]
Prints HTTP status + body (truncated), optionally saves full body."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

with open(sys.argv[1], encoding="utf-8") as f:
    payload = json.load(f)
with open(TOKEN_FILE, encoding="utf-8") as f:
    tok = f.read().strip()
req = urllib.request.Request(
    BASE + "/v2/axi/discover", data=json.dumps(payload).encode(), method="POST",
    headers={"Authorization": "Bearer " + tok,
             "Content-Type": "application/json", "Connection": "close"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read().decode("utf-8", "replace")
        print("HTTP", r.status)
        if len(sys.argv) > 2:
            with open(sys.argv[2], "w", encoding="utf-8") as f:
                f.write(body)
            print("(saved", len(body), "bytes to", sys.argv[2] + ")")
        print(body[:3000])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode("utf-8", "replace")[:2000])
    sys.exit(1)
