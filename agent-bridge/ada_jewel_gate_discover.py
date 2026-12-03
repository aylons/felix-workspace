import json, sys, urllib.request
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
row = broker.get_request("req_e9df5aa89853")
print("gate row state=", row.get("state"), "proc=", row.get("procedure"),
      "target=", row.get("target"))
print("gate params=", json.dumps(row.get("params") or {}, default=str)[:1500])
print("gate result=", json.dumps(row.get("result") or {}, default=str)[:800])

tok = ""
with open("/etc/felix-bridge/bridge.env") as f:
    for line in f:
        line = line.strip()
        if line.startswith("FELIX_BRIDGE_TOKEN="):
            tok = line.split("=", 1)[1].strip()
            break
body = json.dumps({"level": 2, "procedure": "operator.gate_dispatch"}).encode()
req = urllib.request.Request("http://127.0.0.1:8472/v2/axi/discover", data=body,
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + tok},
    method="POST")
with urllib.request.urlopen(req, timeout=30) as r:
    disc = json.loads(r.read().decode())
print("DISCOVER:")
print(json.dumps(disc, indent=2)[:4000])
