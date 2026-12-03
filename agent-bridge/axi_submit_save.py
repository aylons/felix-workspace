#!/usr/bin/env python3
"""AXI submit + save FULL response body to a file.
Usage: axi_submit_save.py <target> <procedure> <params_json_file> <outfile> [ttl]
Params file is a JSON object (structured) — caller defaults to felix."""
import json, os, sys, urllib.request, urllib.error

BASE = "https://ssh.aylons.com"
TOKEN_FILE = os.path.expanduser("~/.config/felix-bridge/token")

target, procedure, pfile, outfile = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
ttl = int(sys.argv[5]) if len(sys.argv) > 5 else 172800
with open(pfile, encoding="utf-8") as f:
    params = json.load(f)
params.setdefault("caller", "felix")
with open(TOKEN_FILE, encoding="utf-8") as f:
    tok = f.read().strip()
body = {"caller": "felix", "target": target, "procedure": procedure,
        "params": params, "priority": "normal", "ttl_sec": ttl}
req = urllib.request.Request(
    BASE + "/v2/axi/submit", data=json.dumps(body).encode(), method="POST",
    headers={"Authorization": "Bearer " + tok,
             "Content-Type": "application/json", "Connection": "close"})
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        text = r.read().decode("utf-8", "replace")
        print("HTTP", r.status)
except urllib.error.HTTPError as e:
    text = e.read().decode("utf-8", "replace")
    print("HTTP", e.code)
with open(outfile, "w", encoding="utf-8") as f:
    f.write(text)
try:
    d = json.loads(text)
    print("req_id:", d.get("req_id"), "| state:", d.get("state"), "| reason:", d.get("state_reason"))
    rj = d.get("result_json")
    if rj:
        rd = json.loads(rj) if isinstance(rj, str) else rj
        if isinstance(rd, dict):
            print("result keys:", list(rd.keys()), "| count:", rd.get("count"))
        else:
            print("result:", str(rd)[:300])
    if d.get("error") or d.get("error_json"):
        print("error:", str(d.get("error") or d.get("error_json"))[:500])
except Exception as ex:
    print("(unparsed body, first 500):", text[:500], "| parse err:", ex)
print("saved to", outfile)
