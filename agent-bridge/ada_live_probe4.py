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
    "Is the browser_automation domain's consult path healthy for a quick lookup task "
    "right now? Answer in two sentences, naming the real subsystems and the model "
    "family you would use first."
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
with urllib.request.urlopen(req, timeout=30) as r:
    resp = json.loads(r.read().decode())
req_id = resp.get("req_id")
print(f"SUBMITTED {req_id}", flush=True)
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
deadline = t0 + 150.0
result = None
while time.monotonic() < deadline:
    row = broker.get_request(req_id)
    if row.get("state") in ("COMPLETED", "FAILED"):
        result = row
        break
    time.sleep(5.0)
wall = time.monotonic() - t0
print(f"WALL_SEC={wall:.1f} FINAL_STATE={result.get('state') if result else 'TIMEOUT'}", flush=True)
if result is None:
    sys.exit(2)
res = result.get("result") or {}
print("intent =", res.get("intent_classification"), flush=True)
print("feasibility =", (res.get("technical_analysis") or {}).get("feasibility_verdict"), flush=True)
print("grounding =", json.dumps(res.get("grounding_health"), default=str), flush=True)
print("degraded =", res.get("degraded_mode"), "gate =", res.get("gate_status"), flush=True)
print("latency_ms =", res.get("consult_latency_ms"), "model =", (res.get("consult_telemetry") or {}).get("model_used"), flush=True)
print("analysis =", str((res.get("technical_analysis") or {}).get("diagnosis_or_critique", ""))[:600], flush=True)
