import json, sys
sys.path.insert(0, "/home/aylons/projects/faifo")
from services.scout.faifo.axi_broker import FaifoAXIBroker
broker = FaifoAXIBroker(db_path="/home/aylons/projects/faifo/data/faifo_hub.db")
gate = broker.get_request("req_e9df5aa89853")
print("GATE created_at=", gate.get("created_at"), "completed_at=", gate.get("completed_at"),
      "updated_at=", gate.get("updated_at"), "state=", gate.get("state"))
print("GATE result=", json.dumps(gate.get("result") or {}))
print("GATE caller=", gate.get("caller"), "parent=", gate.get("parent_req_id"))
consult = broker.get_request("req_55af306d0ad7")
print("CONSULT created_at=", consult.get("created_at"), "completed_at=", consult.get("completed_at"),
      "updated_at=", consult.get("updated_at"))
# Look for downstream rows: children of the gate or consult, and any hacker rows mentioning jewel
import sqlite3
db = sqlite3.connect("/home/aylons/projects/faifo/data/faifo_hub.db")
db.row_factory = sqlite3.Row
tables = [r[0] for r in db.execute(
    "SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
print("TABLES:", tables)
# find the requests table name via broker module introspection instead: list recent rows by scanning
# Use broker's own list if available; fallback: query the table the broker uses
try:
    rows = db.execute(
        "SELECT req_id, procedure, target, state, created_at FROM axi_requests "
        "WHERE parent_req_id IN ('req_e9df5aa89853','req_55af306d0ad7') "
        "OR req_id LIKE '%jewel%' ORDER BY created_at DESC LIMIT 20").fetchall()
    for r in rows:
        print("CHILD:", dict(r))
except Exception as e:
    print("child query failed:", e)
    # try alternate table name
    try:
        rows = db.execute(
            "SELECT req_id, procedure, target, state, created_at FROM requests "
            "WHERE parent_req_id IN ('req_e9df5aa89853','req_55af306d0ad7') "
            "ORDER BY created_at DESC LIMIT 20").fetchall()
        for r in rows:
            print("CHILD:", dict(r))
    except Exception as e2:
        print("alt query failed:", e2)
