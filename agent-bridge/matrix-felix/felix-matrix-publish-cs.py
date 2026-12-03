#!/usr/bin/env python3
"""One-shot cross-signing publish for @felix:matrix.aylons.com.

Run BY GUSTAVO (he types the @felix password at a hidden prompt).
Why this exists: publishing Felix's cross-signing public keys is the
one step Synapse protects with password UIAA. The payload being
published contains ONLY public keys (generated and signed on Felix's
VM — the private seeds never leave it). This script:

  1. reads the public payload JSON (arg 1, default next to script),
  2. prompts for the @felix password (hidden, never written anywhere),
  3. logs in with the password, creating a THROWAWAY device session,
  4. uploads the payload, answering the UIAA password challenge with
     the session from the first (rejected) attempt,
  5. verifies the master key is live via /keys/query,
  6. logs the throwaway session out, destroying its token.

Felix's own access token is never used or needed here.
Transport: curl (the homeserver's proxy blocks Python's default UA).
"""
import getpass, json, os, subprocess, sys

HS = "https://matrix.aylons.com"
USER = "@felix:matrix.aylons.com"
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0"


def api(method, path, body=None, token=None):
    args = ["curl", "-sS", "-m", "60", "-X", method, "-A", UA,
            "-H", "Content-Type: application/json", "-w", "\n%{http_code}"]
    if token:
        args += ["-H", "Authorization: Bearer " + token]
    if body is not None:
        args += ["-d", json.dumps(body)]
    args.append(HS + path)
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        sys.exit("curl failed: " + p.stderr[:300])
    text, _, code = p.stdout.rpartition("\n")
    return int(code), json.loads(text or "{}")


def main():
    payload_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "cross-signing-upload-payload.json")
    with open(payload_path) as f:
        payload = json.load(f)
    want_master = payload["master_key"]["keys"]
    print("Publishing cross-signing keys for", USER)
    print("Master key in payload:", json.dumps(want_master))

    pw = getpass.getpass("Password for " + USER + " (hidden): ")
    code, login = api("POST", "/_matrix/client/v3/login", {
        "type": "m.login.password",
        "identifier": {"type": "m.id.user", "user": USER},
        "password": pw,
        "initial_device_display_name": "felix-cs-publish-oneshot",
    })
    if code != 200:
        sys.exit(f"login failed: {code} {login.get('errcode')} {login.get('error')}")
    token, device = login["access_token"], login["device_id"]
    print("Throwaway session created, device:", device)
    try:
        code, resp = api("POST", "/_matrix/client/v3/keys/device_signing/upload",
                         payload, token)
        if code == 401 and "session" in resp:
            auth = {
                "type": "m.login.password",
                "session": resp["session"],
                "identifier": {"type": "m.id.user", "user": USER},
                "password": pw,
            }
            code, resp = api("POST", "/_matrix/client/v3/keys/device_signing/upload",
                             dict(payload, auth=auth), token)
        if code != 200:
            sys.exit(f"upload failed: {code} {json.dumps(resp)[:300]}")
        print("Upload accepted.")
        code, q = api("POST", "/_matrix/client/v3/keys/query",
                      {"device_keys": {USER: []}}, token)
        live = (q.get("master_keys") or {}).get(USER, {}).get("keys", {})
        if set(live.values()) & set(want_master.values()):
            print("VERIFIED: master key is live on the server:", json.dumps(live))
        else:
            sys.exit("Could not verify master key after upload: " + json.dumps(live))
    finally:
        code, _ = api("POST", "/_matrix/client/v3/logout", {}, token)
        print("Throwaway session logged out (logout status", str(code) + ").")
        pw = None


if __name__ == "__main__":
    main()
