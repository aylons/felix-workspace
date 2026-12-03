#!/usr/bin/env python3
"""YNAB API write helper — POST/PUT/DELETE via the custom.ynab surrogate credential.

Sibling of ynab_api.py (read-only). Added 2026-11-25 for the authorized
reconciliation write phase. Every call is logged by the caller.

Usage:
  ynab_write.py request <METHOD> <path> [json-body-file|-]   raw request
  ynab_write.py create-category <budget_id> <group_id> <name>
  ynab_write.py create-transactions <budget_id> <json-file>  ({"transactions":[...]})
  ynab_write.py update-transaction <budget_id> <tx_id> <json-file>  ({"transaction":{...}})
  ynab_write.py delete-transaction <budget_id> <tx_id>
"""
import json, sys, urllib.request, urllib.error
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.ynab.com/v1"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def request(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.ynab", allowed_hosts=["api.ynab.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as resp:
            return resp.status, read_json_response(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        return e.code, {"error_body": body[:2000]}

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(2)
    cmd = args[0]
    if cmd == "request":
        method, path = args[1], args[2]
        payload = None
        if len(args) > 3:
            payload = json.load(sys.stdin) if args[3] == "-" else json.load(open(args[3]))
        status, out = request(method, path, payload)
    elif cmd == "create-category":
        status, out = request("POST", f"/budgets/{args[1]}/categories",
                              {"category": {"name": args[3], "category_group_id": args[2]}})
    elif cmd == "create-transactions":
        payload = json.load(open(args[2]))
        status, out = request("POST", f"/budgets/{args[1]}/transactions", payload)
    elif cmd == "update-transaction":
        payload = json.load(open(args[3]))
        status, out = request("PUT", f"/budgets/{args[1]}/transactions/{args[2]}", payload)
    elif cmd == "delete-transaction":
        status, out = request("DELETE", f"/budgets/{args[1]}/transactions/{args[2]}")
    else:
        print(__doc__); sys.exit(2)
    print(json.dumps({"http_status": status, "response": out}, indent=1))
    sys.exit(0 if 200 <= status < 300 else 1)
