import json, urllib.request
BASE = "http://100.90.175.98:8123"
TOKEN = open("/home/aylons/.config/ha-mcp/token").read().strip()
def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method,
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode()
        return r.status, (json.loads(body) if body else None)
print("check_config:", call("POST", "/api/config/core/check_config"))
print("script reload:", call("POST", "/api/services/script/reload", {})[0])
s = call("GET", "/api/states/script.leo_wake_up_15min")[1]
print("script state:", s["state"], "| last_triggered:", s["attributes"].get("last_triggered"))
