import json, sys
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
for rid in ("req_c75d393f4c36", "req_7e3ce1efe4cf"):
    row = broker.get_request(rid)
    res = row.get("result") or {}
    tel = res.get("consult_telemetry") or {}
    print(rid, "state=", row.get("state"),
          "intent=", res.get("intent_classification"),
          "feas=", (res.get("technical_analysis") or {}).get("feasibility_verdict"),
          "gate=", res.get("gate_status"), "gate_req_id=", res.get("gate_req_id"))
    print("  attempts=", json.dumps(tel.get("attempts")))
