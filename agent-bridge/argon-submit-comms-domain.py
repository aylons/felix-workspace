import json, os, urllib.request, urllib.error, http.client

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

brief = open(os.path.expanduser(
    "~/workspace/agent-bridge/comms-domain-argon-brief-2026-11-02.md")).read()

prompt = (
    "Communications domain for Faifo — ARCHITECTURE + LIBRARY evaluation request "
    "from Felix, at Gustavo's direction 2026-11-02. The full brief follows; answer "
    "at functional level, sectioned to match its six questions.\n\n" + brief
)

body = {
    "caller": "felix",
    "target": "argon",
    "procedure": "argon.consult",
    "params": {"prompt": prompt, "delivery_mode": "auto", "thinking_level": "high"},
    "priority": "normal",
    "ttl_sec": 172800,
}
data = json.dumps(body).encode()
req = urllib.request.Request(
    "https://ssh.aylons.com/v2/axi/submit", data=data, method="POST",
    headers={"Authorization": "Bearer " + tok,
             "Content-Type": "application/json", "Connection": "close"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.status)
        print(r.read().decode(errors="replace")[:800])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:800])
except http.client.IncompleteRead as e:
    print("IncompleteRead:", e.partial.decode(errors="replace")[:800])
