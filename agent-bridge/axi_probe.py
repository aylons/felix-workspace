#!/usr/bin/env python3
"""Probe read-only AXI endpoints for a req_id. Usage: axi_probe.py <req_id>"""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")
rid = sys.argv[1]
with open(TOKEN_FILE, encoding="utf-8") as f:
    tok = f.read().strip()

def attempt(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Authorization": "Bearer " + tok, "Connection": "close"}
    if data:
        headers["Content-Type"] = "application/json"
    r = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            body = resp.read().decode("utf-8", "replace")
            print(f"{method} {path} -> HTTP {resp.status}: {body[:800]}")
            return body
    except urllib.error.HTTPError as e:
        print(f"{method} {path} -> HTTP {e.code}: {e.read().decode('utf-8','replace')[:300]}")
    except Exception as e:
        print(f"{method} {path} -> ERR {e}")
    return None

attempt("GET", f"/v2/axi/request/{rid}")
attempt("GET", f"/v2/axi/requests/{rid}")
attempt("GET", f"/v2/axi/status/{rid}")
attempt("POST", "/v2/axi/discover", {"req_id": rid})
