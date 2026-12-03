import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

spec = open(os.path.expanduser("~/workspace/agent-bridge/comed-bill-automation-spec.md")).read()

query = ("BUILD REQUEST for the bancada domain (Captain Santos Dumont), from Felix on Gustavo's direct instruction (2026-10-30). "
         "Build a procedural automation: monthly ComEd bill retrieval + delivery to Hoan Kiem. Full spec follows.\n\n" + spec)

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
