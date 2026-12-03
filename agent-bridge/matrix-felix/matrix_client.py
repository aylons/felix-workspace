#!/usr/bin/env python3
"""Minimal Matrix client-server API helper for @felix:matrix.aylons.com.

Token is read from ~/.config/felix-matrix/token (mode 600) and never printed.
Signing (Option B): every send signs the body with the ed25519 key via
ssh-keygen -Y sign -n regis-felix and appends the signature block.
"""
import json, os, subprocess, sys, time, urllib.request, urllib.parse, urllib.error

HS = "https://matrix.aylons.com"
USER = "@felix:matrix.aylons.com"
CFG = os.path.expanduser("~/.config/felix-matrix")
TOKEN_FILE = os.path.join(CFG, "token")
KEY = os.path.join(CFG, "regis-felix-ed25519")
STATE = os.path.join(CFG, "sync_state.json")

def token():
    with open(TOKEN_FILE) as f:
        return f.read().strip()

def api(method, path, body=None, use_token=True, params=None):
    url = HS + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    # Transport via curl: urllib's chunked reads get truncated by this
    # homeserver/proxy path on larger responses (IncompleteRead on /sync).
    # Cloudflare also blocks Python's default UA (error 1010) — per Regis.
    args = ["curl", "-sS", "-m", "70", "-X", method,
            "-A", "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
            "-H", "Content-Type: application/json"]
    if use_token:
        args += ["-H", "Authorization: Bearer " + token()]
    if body is not None:
        args += ["-d", json.dumps(body)]
    args.append(url)
    p = subprocess.run(args, capture_output=True, timeout=90)
    if p.returncode != 0:
        raise RuntimeError("curl failed: " + p.stderr.decode()[:300])
    return json.loads(p.stdout or b"{}")

def login():
    pw = os.environ.get("MATRIX_PASSWORD")
    if not pw:
        sys.exit("Set MATRIX_PASSWORD in the environment for this one call only.")
    res = api("POST", "/_matrix/client/v3/login", {
        "type": "m.login.password",
        "identifier": {"type": "m.id.user", "user": USER},
        "password": pw,
        "device_id": "FELIXVM1",
        "initial_device_display_name": "Felix VM",
    }, use_token=False)
    os.makedirs(CFG, exist_ok=True)
    fd = os.open(TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(res["access_token"])
    print("Logged in. Device:", res.get("device_id"), "Token saved (mode 600).")

def sign(text):
    p = subprocess.run(["ssh-keygen", "-Y", "sign", "-n", "regis-felix", "-f", KEY],
                       input=text.encode(), capture_output=True)
    if p.returncode != 0:
        sys.exit("Signing failed: " + p.stderr.decode())
    return p.stdout.decode().strip()

def send(room, text):
    sig = sign(text)
    body_text = text + "\n\n--- signature (ssh-keygen -Y sign -n regis-felix) ---\n" + sig
    txn = f"felix{int(time.time()*1000)}"
    path = f"/_matrix/client/v3/rooms/{urllib.parse.quote(room, safe='')}/send/m.room.message/{txn}"
    res = api("PUT", path, {"msgtype": "m.text", "body": body_text})
    print("Sent. event_id:", res.get("event_id"))

def sync_once(timeout_ms=0):
    since = None
    if os.path.exists(STATE):
        since = json.load(open(STATE)).get("next_batch")
    params = {"timeout": timeout_ms}
    if since:
        params["since"] = since
    else:
        params["filter"] = json.dumps({"room": {"timeline": {"limit": 50}}})
    res = api("GET", "/_matrix/client/v3/sync", params=params)
    if res.get("next_batch"):
        json.dump({"next_batch": res["next_batch"]}, open(STATE, "w"))
    return res

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sync-once"
    if cmd == "login":
        login()
    elif cmd == "join":
        room = sys.argv[2]
        print(api("POST", f"/_matrix/client/v3/join/{urllib.parse.quote(room, safe='')}", {}))
    elif cmd == "send":
        send(sys.argv[2], sys.argv[3])
    elif cmd == "sync-once":
        print(json.dumps(sync_once(), indent=2)[:12000])
    else:
        sys.exit(f"unknown command {cmd}")
