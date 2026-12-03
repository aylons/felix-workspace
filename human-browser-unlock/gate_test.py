#!/usr/bin/env python3
"""Acceptance test for human-unlock-gate. Runs ON bruno-home, detached.

Reads the gate token from its config file (never prints it), exercises the
endpoints in order, and logs one line per step. The only PIN-like string it
ever sends is the labeled dry-run placeholder, always with dry_run=true,
so nothing is ever submitted to Bitwarden.
"""
import json
import time
import urllib.request
import urllib.error

BASE = "http://100.78.234.86:8795"
TOKEN = open("/home/felix/.config/human-unlock-gate/token").read().strip()
PLACEHOLDER = "DRYRUN-PLACEHOLDER-0000"


def call(method, path, obj=None, token=True):
    data = json.dumps(obj).encode() if obj is not None else None
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Gate-Token"] = TOKEN
    req = urllib.request.Request(BASE + path, data=data, headers=headers,
                                 method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}


def log(msg):
    print("[%s] %s" % (time.strftime("%H:%M:%S"), msg), flush=True)


log("TEST START")
code, r = call("GET", "/status", token=False)
log("1 status without token -> %s (expect 401)" % code)
code, r = call("GET", "/status")
log("2 status -> %s %s (expect 200 idle)" % (code, r))
code, r = call("POST", "/release", {"pin": PLACEHOLDER, "dry_run": True})
log("3 release with no window -> %s %s (expect 409 no_pending_window)"
    % (code, r))
code, r = call("POST", "/request-unlock",
               {"context": "ACCEPTANCE TEST A (gate build, Felix): "
                           "unlock window dry-run, no action needed."})
log("4 request-unlock -> %s state=%s dims=%s alert_id=%s"
    % (code, r.get("state"),
       (r.get("screenshot") or {}).get("dimensions"),
       (r.get("notify") or {}).get("alert_id")))
code, r = call("GET", "/status")
log("5 status -> %s %s (expect pending)" % (code, r))
code, r = call("POST", "/release", {"pin": PLACEHOLDER, "dry_run": True})
log("6 dry-run release inside window -> %s %s "
    "(200 dry_run_ok = typed+cleared, 422 = no PIN field on screen)" % (code, r))
code, r = call("GET", "/status")
log("7 status after release -> %s %s" % (code, r))
code, r = call("POST", "/request-unlock",
               {"context": "ACCEPTANCE TEST B (gate build, Felix): "
                           "expiry test window, no action needed."})
log("8 request-unlock B -> %s state=%s" % (code, r.get("state")))
log("waiting 66s for window B to expire...")
time.sleep(66)
code, r = call("GET", "/status")
log("9 status after expiry -> %s %s (expect idle + last_result expired)"
    % (code, r))
code, r = call("POST", "/release", {"pin": PLACEHOLDER, "dry_run": True})
log("10 release after expiry -> %s %s (expect 409)" % (code, r))
log("TEST DONE")
