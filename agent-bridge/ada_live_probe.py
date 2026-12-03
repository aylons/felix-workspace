import json
import sys
import time

sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker

DB = "/home/aylons/projects/faifo/data/faifo_hub.db"
QUERY = (
    "Post-fix acceptance probe (2026-11-27, Ada Phase 2): in two sentences, "
    "assess whether the browser_automation domain's current consult path is healthy "
    "for a quick lookup task, and name the real subsystems and the model family "
    "you would use first. No build, no procedure, just the assessment."
)

broker = FaifoAXIBroker(db_path=DB)
t0 = time.monotonic()
sub = broker.submit(
    caller="felix",
    target="browser_automation",
    procedure="browser_automation.consult",
    params={"query": QUERY, "caller": "felix"},
)
req_id = sub["req_id"]
print("SUBMITTED req_id=", req_id, flush=True)
deadline = t0 + 120.0
result = None
while time.monotonic() < deadline:
    req = broker.get_request(req_id)
    state = req.get("state")
    if state in ("COMPLETED", "FAILED"):
        result = req
        break
    time.sleep(5.0)
wall = time.monotonic() - t0
print(f"WALL_SEC={wall:.1f} FINAL_STATE={result.get('state') if result else 'TIMEOUT'}", flush=True)
if result is None:
    print("TIMEOUT waiting for consult result", flush=True)
    sys.exit(2)
print(json.dumps(result, indent=1, default=str)[:6000], flush=True)
