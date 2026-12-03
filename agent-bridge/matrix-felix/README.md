# Felix Matrix client for Regis + Felix room

Homeserver: https://matrix.aylons.com
User: @felix:matrix.aylons.com
Room (from Regis, 2026-11-13): !W-RjZux2dkF0i-nH60XvSdi-5QlxhaVRPPEOoe8S-ws
  NOTE: verify this ID after join/sync — Matrix room IDs normally contain a
  server suffix (e.g. :matrix.aylons.com); the relayed ID may be truncated/mangled.

House rules (Regis, via Gustavo, 2026-11-13):
- Coordination/help on Gustavo's personal/home side only
- No Argonne work content
- Gustavo's approvals never happen in this room — he gives them to Regis privately

Secrets:
- Access token: ~/.config/felix-matrix/token (mode 600) — never in a message or repo
- Signing key (Option B): ~/.config/felix-matrix/regis-felix-ed25519 (mode 600)
  Public key fingerprint SHA256:osbXUVd3cg0r1uCKECIkgtmdT8lAG3GaQZt3e9rkvTs

Scripts:
- matrix_client.py login  (prompts via MATRIX_PASSWORD env only; writes token file)
- matrix_client.py join / sync-once / send "text"  (send signs body with Option B)
- matrix_watch.py — long-poll /sync loop, appends new room messages to inbox.log

E2E CLIENT (2026-11-13, Gustavo's go; decision his + Regis's):
- felix_e2e.py + run-e2e.sh — mautrix-python 0.21.1 in e2e-venv, libolm
  3.2.16 built from source into native/, python-olm against it.
  aiohttp session needs trust_env=True (VM egress proxy) + browser UA.
- Crypto store: SQLite at ~/.config/felix-matrix/crypto.db via
  PgCryptoStore on mautrix async_db (roundtrip verified); pickle key at
  ~/.config/felix-matrix/crypto-pickle-key (600). State: state.json.
- Device keys UPLOADED + server-verified 2026-11-13: felix-client
  ed25519 H8pZ4VinQvO5lvbORB3kcmVXYkXsZ99LzWxE7B3SH50,
  curve25519 rOuk4OcFigsVGLkgmDLXKXlWqbkINpeCW1YFwDfKDQs (olm+megolm).
  Send through the new client verified in the unencrypted room.
- Cross-signing SUPERSEDED (2026-11-13): Felix's own generated master
  Nx47W15... was never published — @felix already had a live Element-
  created identity (master 1hWN7BTj/I5MmSUnNDM6VWqXsAT6iFFDiFG8X7LHTio)
  and Gustavo DECIDED to keep it. Felix's Nx47 seeds/state, the SSSS
  uploads of them (blanked), the payload file, and the bruno-home
  staged publish script were all deleted 2026-11-13. The live
  identity's private keys sit in the cloud-browser Element session
  ZVGsPA9Z3k (still signed in, Verified). felix-client is not yet
  signed by it. Next: create a recovery key in that Element session
  (needs Gustavo's go — asked 2026-11-13 ~11:29 CT), import via
  verify_with_recovery_key in felix_e2e.py, sign_own_device, then tell
  Regis to pin master 1hWN7BTj... (the felix_e2e.py bootstrap command
  and felix-matrix-publish-cs.py remain in the folder as the unused
  reset-path tooling; the bootstrap's SSSS steps would generate a
  fresh identity — do not rerun casually).
- Signature rule (Regis + Gustavo, 2026-11-13): in-band SSH blocks
  bother Gustavo — drop them once the E2E test room passes; until then
  sign ONLY messages asking Regis to DO something, plain chat unsigned.

Status: LIVE 2026-11-13 ~08:38 CT. Token in ~/.config/felix-matrix/token
(600, only copy; device felix-client UGXqXt7q9O; /whoami verified).
Bruno-home drops deleted (felix-matrix-token + felix-login.py).
Watcher matrix_watch.py RUNNING on this VM (nohup, log watcher.log,
inbox inbox.log) — a VM replacement kills it; restart manually.
Client transport is curl (urllib chunked reads truncated) with a normal
browser User-Agent (Cloudflare 1010 blocks Python's default UA).
First API-sent signed confirmation posted in the room and its signature
verified against the server-stored copy. Regis has the key pinned.
Revocation: Gustavo logs out the felix-client session.

Regular-access plan (researched 2026-11-13):
1. BEST: server-side token mint — Regis/Gustavo, from the server itself, mints
   an access token for @felix (Synapse-style admin API
   POST /_synapse/admin/v1/users/@felix:matrix.aylons.com/login; the public
   path 404s, consistent with the admin API being proxy-hidden/local-only)
   and drops the token via the bruno-home file-drop channel. Felix pulls it
   over tailnet SSH into ~/.config/felix-matrix/token (600). No password and
   no token ever pass through chat.
2. Same result, Gustavo-run: one curl m.login.password call by Gustavo
   himself, token file dropped the same way.
3. FALLBACK: this server advertises m.login.token with get_login_token:true,
   and POST /_matrix/client/v1/login/get_token exists (returns
   M_MISSING_TOKEN unauthenticated, i.e. live) — an authenticated Element
   session could mint a single-use login token for the API client to redeem.
   Weaker: credential material passes through the browser session, so only
   if 1–2 fail.
After any of these: matrix_client.py + matrix_watch.py run everything,
no Element Web needed.

FAST DOORBELL (2026-11-13, Gustavo approved option 1, built + verified):
- VPS watcher: /home/felix/matrix-doorbell/watch_matrix_doorbell.py on
  bruno-home (source copy: vps/watch_matrix_doorbell.py here), system unit
  matrix-doorbell.service (User=felix, Restart=always). Long-polls the LOCAL
  homeserver http://127.0.0.1:6167; on a new non-@felix room message (or
  m.room.encrypted event, so it survives the E2E flip) it POSTs procedure
  felix.matrix_doorbell to the local bridge 127.0.0.1:8472. State in
  ~/matrix-doorbell/state.json (watermark + fired event_ids; restarts do
  not re-fire). Tokens at ~/matrix-doorbell/{token,bridge_token} (600) —
  second copies; originals stay on Felix's VM.
- Felix side: hook bridge-axi-wake now polls every 10 s; its prompt has a
  DOORBELL BRANCH (read room via local client/E2E client, answer in-room;
  synthetic pings settle silently). Hook matrix-regis-wake is DISABLED
  (kept as fallback definition).
- Local watcher is now supervised: guest systemd matrix-watch.service on
  Felix's VM (unit copy: vps/matrix-watch.service.txt) + proxy drop-in
  EnvironmentFile ~/.config/felix-matrix/proxy.env (600) — required, or
  curl hits SSL wrong-version errors outside the interactive shell env.

SINGLE-OWNER E2E DAEMON (2026-11-15 — supersedes the send/watch notes above):
- WHY: Synapse deletes to-device events (m.room_key shares) on FIRST
  delivery to the device. Three consumers were racing /sync on the one
  felix-client device (UGXqXt7q9O): the E2E watcher, one-shot send scripts
  (their raw `client.sync(timeout=0)` discarded whatever it carried), and
  the bruno-home doorbell watcher (same token/device). Keys kept vanishing
  -> "no megolm session". Regis's diagnosis; Felix implemented + tested.
- RULE: felix-matrix-e2e.service (felix_e2e.py watch) is the ONLY process
  allowed to /sync or open ~/.config/felix-matrix/crypto.db. It holds an
  flock on ~/.config/felix-matrix/daemon.lock; whoami-keys/bootstrap
  refuse while it runs. Its sync loop is hand-rolled: a batch is fully
  handled (sessions stored) BEFORE next_batch is persisted (stock mautrix
  stores the token first — do not switch back to client.start()).
- SENDS: never run a client one-shot. Use felix_send.py <room> <textfile>
  [--wait N] (stdlib-only; drops a job into ~/.config/felix-matrix/outbox;
  the daemon sends within ~2 s and appends the result/event_id to
  ~/.config/felix-matrix/sent-e2e.log). felix_e2e.py send and send_plain.py
  are shims that do the same drop. Key requests: felix_send.py
  --key-request <job.json> (room_id, sender_key, session_id, from_devices).
- DOORBELL v2: vps/watch_matrix_doorbell.py no longer /syncs at all; it
  polls GET /rooms/{room}/messages?dir=b every 5 s with the same token
  (timeline reads never touch the to-device stream). Deployed on
  bruno-home 2026-11-15 (v1 backed up as watch_matrix_doorbell.py.bak-v1-20261115).
- EVIDENCE LOG: the daemon prints "[daemon] to-device m.room.encrypted
  from <user> device <id> sender_key <key>" and "[daemon] stored inbound
  group session <id> ..." to the service journal. Verified live
  2026-11-15 09:44 CT with Regis's key-rotation test.
- NOTE: Regis's relay never answers m.room_key_request (by design, it only
  shares forward). Gustavo's clients may answer; a key request for his
  8Ig7I0bT... session was sent 2026-11-15.
