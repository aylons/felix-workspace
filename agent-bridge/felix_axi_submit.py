#!/usr/bin/env python3
"""Felix's own AXI submitter (authored 2026-11-08).
Usage: felix_axi_submit.py <target> <procedure> <query_file> [ttl_sec]
Reads the bridge bearer token from ~/.config/felix-bridge/token (never printed).
Prints HTTP status and the response body (truncated)."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

def main():
    target, procedure, qfile = sys.argv[1], sys.argv[2], sys.argv[3]
    ttl = int(sys.argv[4]) if len(sys.argv) > 4 else 172800
    with open(qfile, encoding="utf-8") as f:
        query = f.read()
    with open(TOKEN_FILE, encoding="utf-8") as f:
        tok = f.read().strip()
    body = {
        "caller": "felix",
        "target": target,
        "procedure": procedure,
        "params": {"query": query, "caller": "felix"},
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
            try:
                print(r.read().decode("utf-8", "replace")[:1500])
            except Exception as read_err:
                partial = getattr(read_err, "partial", b"")
                if isinstance(partial, bytes) and partial:
                    print(partial.decode("utf-8", "replace")[:1500])
                else:
                    print("(response body unreadable:", read_err, ")")
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode("utf-8", "replace")[:1500])
        sys.exit(1)

main()
