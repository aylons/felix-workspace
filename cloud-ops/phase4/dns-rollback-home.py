#!/usr/bin/env python3
"""Phase 4 partial rollback: home.aylons.com back to bruno-home (207.211.188.207).
Reason: Home Assistant rejects X-Forwarded-For from untrusted proxies; its
trusted_proxies lists only the old ingress (100.78.234.86). b1 (100.80.94.13)
must be added there (HA config edit, needs Gustavo's OK) before home can move.
Runs on bruno-home as root; token from /etc/cloud-ops/cloudflare.token."""
import json, sys, urllib.request, urllib.error

API = "https://api.cloudflare.com/client/v4"
ZONE, RID, NAME = "a77301dbaefcb7bd13100dad984e9ff1", "f92178f87873afa8735b3e4c9acc9d4c", "home.aylons.com"

def call(method, path, token, body=None):
    req = urllib.request.Request(API + path, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Content-Type", "application/json")
    data = json.dumps(body).encode() if body is not None else None
    try:
        with urllib.request.urlopen(req, data=data, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        return {"success": False, "errors": [{"code": e.code, "message": e.read().decode()[:300]}]}

with open("/etc/cloud-ops/cloudflare.token") as f:
    token = f.read().strip()
path = f"/zones/{ZONE}/dns_records/{RID}"
cur = call("GET", path, token)
assert cur.get("success"), cur.get("errors")
r = cur["result"]
print(f"pre: {r['name']} content={r['content']} proxied={r['proxied']} ttl={r['ttl']}")
assert r["content"] == "147.224.154.232" and r["proxied"] is True, "unexpected pre-state"
body = {"type": "A", "name": NAME, "content": "207.211.188.207", "proxied": True, "ttl": r["ttl"]}
put = call("PUT", path, token, body)
assert put.get("success"), put.get("errors")
back = call("GET", path, token)["result"]
print(f"post: {back['name']} content={back['content']} proxied={back['proxied']} ttl={back['ttl']}")
assert back["content"] == "207.211.188.207" and back["proxied"] is True
print("HOME ROLLBACK OK")
