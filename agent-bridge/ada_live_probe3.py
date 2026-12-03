import json
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, "/home/aylons/projects/faifo")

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
    "target": "browser_automation",
    "procedure": "browser_automation.consult",
    "params": {"query": QUERY, "caller": "felix"},
}).encode()
req = urllib.request.Request(
    "http://127.0.0.1:8472/v2/axi/submit",
    data=body,
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + tok},
    method="POST",
)
t0 = time.monotonic()
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        resp = json.loads(r.read().decode())
        print(f"SUBMIT HTTP {r.status} WALL_SEC={time.monotonic() - t0:.1f}", flush=True)
        print(json.dumps(resp, indent=1)[:800], flush=True)
except urllib.error.HTTPError as e:
    print(f"SUBMIT HTTP {e.code} WALL_SEC={time.monotonic() - t0:.1f}", flush=True)
    print(e.read().decode()[:1000], flush=True)
    sys.exit(3)

req_id = resp.get("req_id")
assert req_id, "no req_id in submit response"
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
deadline = t0 + 150.0
result = None
while time.monotonic() < deadline:
    row = broker.get_request(req_id)
    state = row.get("state")
    if state in ("COMPLETED", "FAILED"):
        result = row
        break
    time.sleep(5.0)
wall = time.monotonic() - t0
print(f"POLL WALL_SEC={wall:.1f} FINAL_STATE={result.get('state') if result else 'TIMEOUT'}", flush=True)
if result is None:
    sys.exit(2)
res = result.get("result") or {}
err = result.get("error") or {}
print("RESULT_KEYS:", sorted(res.keys()) if isinstance(res, dict) else type(res), flush=True)
for k in ("domain", "intent_classification", "degraded_mode", "grounding_health",
          "consult_latency_ms", "consult_telemetry"):
    if isinstance(res, dict) and k in res:
        print(f"{k} = {json.dumps(res[k], default=str)[:1200]}", flush=True)
ta = (res.get("technical_analysis") or {}) if isinstance(res, dict) else {}
print("feasibility_verdict =", ta.get("feasibility_verdict"), flush=True)
print("gap_detected =", ta.get("gap_detected"), flush=True)
print("analysis =", str(ta.get("diagnosis_or_critique", ""))[:800], flush=True)
if err:
    print("ERROR =", json.dumps(err, default=str)[:1000], flush=True)
print("FULL_RESULT_TAIL:", json.dumps(result, default=str)[:6000], flush=True)
