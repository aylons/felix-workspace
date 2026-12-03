#!/usr/bin/env python3
"""Felix's structured-params AXI submitter (authored 2026-11-10).
Usage: felix_axi_dispatch.py <target> <procedure> <params_json_file> [ttl_sec]
For procedures whose inputs are structured fields (e.g. captain_dispatch
gate_req_id/consult_req_id), not a prose query.
Reads the bridge bearer token from ~/.config/felix-bridge/token (never printed)."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

def main():
    target, procedure, pfile = sys.argv[1], sys.argv[2], sys.argv[3]
    ttl = int(sys.argv[4]) if len(sys.argv) > 4 else 172800
    with open(pfile, encoding="utf-8") as f:
        params = json.load(f)
    params.setdefault("caller", "felix")
    with open(TOKEN_FILE, encoding="utf-8") as f:
        tok = f.read().strip()
    body = {
        "caller": "felix",
        "target": target,
        "procedure": procedure,
        "params": params,
        "priority": "normal",
        "ttl_sec": ttl,
    }
    req = urllib.request.Request(
        BASE + "/v2/axi/submit", data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + tok,
                 "Content-Type": "application/json", "Connection": "close"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print("HTTP", r.status)
            print(r.read().decode("utf-8", "replace")[:1500])
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode("utf-8", "replace")[:1500])
        sys.exit(1)

main()
