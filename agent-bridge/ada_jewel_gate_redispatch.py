import json, sys, time, urllib.request
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
gate = broker.get_request("req_e9df5aa89853")
params = gate.get("params") or {}
print("PARAM KEYS:", sorted(params.keys()))
print("target_files n=", len(params.get("target_files") or []))
print("qa_plan=", (params.get("qa_plan") or "")[:600])
print("recommended_model=", params.get("recommended_model"))

tok = ""
with open("/etc/felix-bridge/bridge.env") as f:
    for line in f:
        line = line.strip()
        if line.startswith("FELIX_BRIDGE_TOKEN="):
            tok = line.split("=", 1)[1].strip()
            break
assert tok, "no bridge token"
body = json.dumps({"target": "operator", "procedure": "operator.gate_dispatch",
                   "params": params}).encode()
req = urllib.request.Request("http://127.0.0.1:8472/v2/axi/submit", data=body,
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + tok},
    method="POST")
t0 = time.monotonic()
with urllib.request.urlopen(req, timeout=30) as r:
    resp = json.loads(r.read().decode())
print("SUBMIT RESP:", json.dumps(resp, default=str))
new_id = resp.get("req_id")
# poll briefly for the new gate row state
for _ in range(6):
    time.sleep(5)
    row = broker.get_request(new_id)
    print(f"POLL t+{time.monotonic()-t0:.0f}s state=", row.get("state"),
          "result=", json.dumps(row.get("result") or {}, default=str)[:300])
    if row.get("state") not in ("QUEUED", "RUNNING", "PENDING", "ACKNOWLEDGED"):
        break
print("WALL_SEC=", round(time.monotonic() - t0, 1))
