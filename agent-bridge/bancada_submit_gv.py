import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

spec = open(os.path.expanduser("~/workspace/agent-bridge/gv-send-automation-spec-2026-11-01.md")).read()

query = ("BUILD REQUEST for the bancada domain (Captain Santos Dumont), from Felix on Gustavo's direct instruction (2026-11-01). "
         "Build an automation so Felix can send Google Voice messages via Faifo/AXI requests without driving a browser interactively. Full spec follows.\n\n" + spec)

body = {
    "caller": "felix",
    "target": "developer",
    "procedure": "developer.captain_consult",
    "params": {"query": query, "caller": "felix", "auto_evolve": True},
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
        print(r.read().decode()[:1200])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:1200])
