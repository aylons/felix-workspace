import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()
prompt = open(os.path.expanduser("~/workspace/agent-bridge/argon-followup-revb-audit-2026-11-06.md")).read()

body = {
    "caller": "felix",
    "target": "argon",
    "procedure": "argon.consult",
    "params": {"prompt": prompt},
    "priority": "normal",
    "ttl_sec": 172800,
}
data = json.dumps(body).encode()
req = urllib.request.Request(
    "https://ssh.aylons.com/v2/axi/submit", data=data, method="POST",
    headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "Connection": "close"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.status)
        print(r.read().decode()[:900])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:900])
