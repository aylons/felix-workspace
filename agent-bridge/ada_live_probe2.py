import json
import time
import urllib.request
import urllib.error

TOKEN_FILE = "/etc/felix-bridge/bridge.env"
tok = ""
with open(TOKEN_FILE) as f:
    for line in f:
        line = line.strip()
        if line.startswith("FELIX_BRIDGE_TOKEN="):
            tok = line.split("=", 1)[1].strip()
            break
assert tok, "no bridge token found"

QUERY = (
    "Post-fix acceptance probe (2026-11-27, Ada Phase 2): in two sentences, "
    "assess whether the browser_automation domain's current consult path is healthy "
    "for a quick lookup task, and name the real subsystems and the model family "
    "you would use first. No build, no procedure, just the assessment."
)
body = json.dumps({
    "action": "browser_automation.consult",
    "caller_agent": "felix",
    "params": {"query": QUERY, "caller": "felix"},
}).encode()
req = urllib.request.Request(
    "http://127.0.0.1:8472/v2/action/call",
    data=body,
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + tok},
    method="POST",
)
t0 = time.monotonic()
try:
    with urllib.request.urlopen(req, timeout=180) as r:
        payload = r.read().decode()
        print(f"HTTP {r.status} WALL_SEC={time.monotonic() - t0:.1f}", flush=True)
        print(payload[:6000], flush=True)
except urllib.error.HTTPError as e:
    payload = e.read().decode()
    print(f"HTTP {e.code} WALL_SEC={time.monotonic() - t0:.1f}", flush=True)
    print(payload[:3000], flush=True)
