import sys
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
for rid in ("req_95d2460ee4cb", "req_32ac20a8c354", "req_19dc3c618258",
            "req_55af306d0ad7", "req_64dd52b64814", "req_c49ad257cd21"):
    try:
        row = broker.get_request(rid)
    except Exception as e:
        print(rid, "ERROR", e)
        continue
    if not row:
        print(rid, "NOT FOUND")
        continue
    res = row.get("result") or {}
    print(rid, "state=", row.get("state"),
          "proc=", row.get("procedure") or row.get("target"),
          "feas=", (res.get("technical_analysis") or {}).get("feasibility_verdict"),
          "gate=", res.get("gate_status"))
