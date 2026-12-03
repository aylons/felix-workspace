import json, sys, sqlite3
sys.path.insert(0, "/home/aylons/projects/faifo")
db = sqlite3.connect("/home/aylons/projects/faifo/data/faifo_hub.db")
db.row_factory = sqlite3.Row
cols = [r[1] for r in db.execute("PRAGMA table_info(hub_requests)").fetchall()]
print("COLS:", cols)
q = ("SELECT req_id, procedure, target, state, parent_req_id, created_at, completed_at "
     "FROM hub_requests WHERE parent_req_id IN ('req_e9df5aa89853','req_55af306d0ad7') "
     "ORDER BY created_at")
for r in db.execute(q).fetchall():
    print("CHILD:", dict(r))
q2 = ("SELECT req_id, procedure, target, state, parent_req_id, created_at "
      "FROM hub_requests WHERE (procedure LIKE '%hacker%' OR target LIKE '%hacker%' "
      "OR procedure LIKE '%jewel%' OR target LIKE '%jewel%') "
      "ORDER BY created_at DESC LIMIT 15")
for r in db.execute(q2).fetchall():
    print("HACKER/JEWEL:", dict(r))
