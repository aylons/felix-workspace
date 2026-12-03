#!/usr/bin/env python3
"""One-time interactive login for @felix:matrix.aylons.com.

Run BY GUSTAVO on bruno-home (as user felix):
    python3 ~/felix-matrix-login.py
It prompts for the @felix password with echo off, calls the Matrix
client-server /login API, and writes ONLY the access token (+ device id)
to ~/.config/felix-matrix/token (mode 600) on that machine.
The password is never stored; the token is never printed.
"""
import getpass, json, os, sys, urllib.request

HS = "https://matrix.aylons.com"
USER = "@felix:matrix.aylons.com"
CFG = os.path.expanduser("~/.config/felix-matrix")

def main():
    pw = getpass.getpass(f"Password for {USER} (input hidden): ")
    if not pw:
        sys.exit("No password entered, nothing done.")
    body = json.dumps({
        "type": "m.login.password",
        "identifier": {"type": "m.id.user", "user": USER},
        "password": pw,
        "device_id": "FELIXBRUNO1",
        "initial_device_display_name": "Felix bruno-home client",
    }).encode()
    req = urllib.request.Request(HS + "/_matrix/client/v3/login", data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            res = json.loads(r.read())
    except Exception as e:
        sys.exit(f"Login failed: {e}")
    os.makedirs(CFG, exist_ok=True)
    os.chmod(CFG, 0o700)
    fd = os.open(os.path.join(CFG, "token"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(res["access_token"])
    with open(os.path.join(CFG, "device_id"), "w") as f:
        f.write(res.get("device_id", ""))
    print(f"OK: logged in as {res.get('user_id')}, device {res.get('device_id')}.")
    print(f"Token written to {CFG}/token (mode 600), not printed.")

if __name__ == "__main__":
    main()
