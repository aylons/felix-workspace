#!/usr/bin/env python3
"""Fetch a full AXI request record. Usage: axi_get.py <req_id> <outfile>"""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")
rid, outfile = sys.argv[1], sys.argv[2]
with open(TOKEN_FILE, encoding="utf-8") as f:
    tok = f.read().strip()
r = urllib.request.Request(BASE + f"/v2/axi/requests/{rid}", method="GET",
                           headers={"Authorization": "Bearer " + tok, "Connection": "close"})
with urllib.request.urlopen(r, timeout=60) as resp:
    body = resp.read().decode("utf-8", "replace")
with open(outfile, "w", encoding="utf-8") as f:
    f.write(body)
d = json.loads(body)
req = d.get("request", d)
print("state:", req.get("state"), "| reason:", req.get("state_reason"))
rj = req.get("result_json")
if rj:
    rd = json.loads(rj) if isinstance(rj, str) else rj
    print(json.dumps(rd, indent=1)[:6000])
ej = req.get("error_json") or req.get("error")
if ej:
    print("ERROR:", str(ej)[:1000])
print("saved to", outfile)
