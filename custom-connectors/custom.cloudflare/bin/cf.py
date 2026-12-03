#!/usr/bin/env python3
"""Cloudflare API helper for custom.cloudflare connector.
Commands:
  verify                 GET /user/tokens/verify
  zones                  GET /zones
  dns --zone-id ID       GET /zones/{id}/dns_records (paginated)
  zone --zone-id ID      GET /zones/{id}
  ssl --zone-id ID       GET /zones/{id}/settings/ssl
  settings --zone-id ID  GET /zones/{id}/settings
All read-only. Credentials via dynamic_credentials surrogate, never printed.
"""
import argparse, json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.cloudflare.com/client/v4"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    req = urllib.request.Request(BASE + path, headers={"Accept": "application/json"})
    add_surrogate_to_request(req, "custom.cloudflare", allowed_hosts=["api.cloudflare.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=30) as r:
            return r.status, read_json_response(r)
    except urllib.error.HTTPError as e:
        try:
            body = read_json_response(e)
        except Exception:
            body = {"errors": [{"message": str(e)}]}
        return e.code, body

def get_all_pages(path):
    results, page = [], 1
    while True:
        sep = "&" if "?" in path else "?"
        status, body = get(f"{path}{sep}per_page=100&page={page}")
        if status != 200 or not body.get("success"):
            return status, body
        results.extend(body.get("result") or [])
        info = body.get("result_info") or {}
        if page >= (info.get("total_pages") or 1):
            return 200, {"success": True, "result": results, "result_info": info}
        page += 1

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify")
    av = sub.add_parser("verify-account")
    av.add_argument("--account-id", required=True)
    sub.add_parser("zones")
    for name in ("dns", "zone", "ssl", "settings"):
        sp = sub.add_parser(name)
        sp.add_argument("--zone-id", required=True)
    a = p.parse_args()
    if a.cmd == "verify":
        status, body = get("/user/tokens/verify")
    elif a.cmd == "verify-account":
        status, body = get(f"/accounts/{a.account_id}/tokens/verify")
    elif a.cmd == "zones":
        status, body = get_all_pages("/zones")
    elif a.cmd == "dns":
        status, body = get_all_pages(f"/zones/{a.zone_id}/dns_records")
    elif a.cmd == "zone":
        status, body = get(f"/zones/{a.zone_id}")
    elif a.cmd == "ssl":
        status, body = get(f"/zones/{a.zone_id}/settings/ssl")
    elif a.cmd == "settings":
        status, body = get(f"/zones/{a.zone_id}/settings")
    print(json.dumps({"http_status": status, **body}, indent=2))
    return 0 if status == 200 and body.get("success") else 1

if __name__ == "__main__":
    sys.exit(main())
