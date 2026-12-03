import json, sys
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
row = broker.get_request("req_55af306d0ad7")
print("KEYS:", sorted(row.keys()))
print("state=", row.get("state"), "proc=", row.get("procedure"),
      "target=", row.get("target"))
res = row.get("result") or {}
print("gate_status=", res.get("gate_status"))
print("gate_req_id=", res.get("gate_req_id"))
print("intent=", res.get("intent_classification"))
ta = res.get("technical_analysis") or {}
print("feasibility=", ta.get("feasibility_verdict"))
print("diagnosis=", str(ta.get("diagnosis_or_critique", ""))[:1200])
print("params=", json.dumps(row.get("params") or row.get("params_json") or {}, default=str)[:800])
# also print any other gate-ish fields
for k in ("gate", "gate_id", "operator_gate", "dispatch"):
    if k in res:
        print(k, "=", res[k])
