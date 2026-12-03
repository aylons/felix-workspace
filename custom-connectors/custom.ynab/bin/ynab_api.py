#!/usr/bin/env python3
"""Minimal YNAB API helper — read-only GETs via the custom.ynab surrogate credential.

Usage:
  ynab_api.py budgets
  ynab_api.py accounts <budget_id>
  ynab_api.py transactions <budget_id> [--since YYYY-MM-DD]
  ynab_api.py categories <budget_id>
  ynab_api.py get <path>   (raw GET path under https://api.ynab.com/v1)
"""
import json, sys, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.ynab.com/v1"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def get(path):
    request = urllib.request.Request(BASE + path)
    add_surrogate_to_request(request, "custom.ynab", allowed_hosts=["api.ynab.com"])
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=60) as response:
        return read_json_response(response)

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(2)
    cmd, rest = args[0], args[1:]
    if cmd == "budgets":
        out = get("/budgets")
    elif cmd == "accounts":
        out = get(f"/budgets/{rest[0]}/accounts")
    elif cmd == "categories":
        out = get(f"/budgets/{rest[0]}/categories")
    elif cmd == "transactions":
        path = f"/budgets/{rest[0]}/transactions"
        if "--since" in rest:
            path += "?since_date=" + rest[rest.index("--since") + 1]
        out = get(path)
    elif cmd == "get":
        out = get(rest[0])
    else:
        print(__doc__); sys.exit(2)
    print(json.dumps(out, indent=1))
