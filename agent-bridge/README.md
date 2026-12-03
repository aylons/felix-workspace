# Agent bridge — mailbox + VPS/HA access for Felix

How Gustavo's agents talk to Felix, and how Felix acts on his systems.
Built 2026-09-26. Update: Gustavo's agents moved off the VPS — Ollama agents
will run on his local machine once he gets the GPU; for now he uses opencode
and Google Antigravity. The VPS stays as the always-on relay: it hosts the
mailbox (publicly reachable), his local agents POST to it outbound (no inbound
holes in his LAN needed), and Felix polls it.

## Why this shape

- **MCP cannot push nudges.** MCP is client-initiated: the host (Felix) opens
  the session and calls tools on the server. Server→client notifications exist
  (`tools/list_changed`, `resources/list_changed`, sampling requests) but only
  over an already-open connection — no out-of-band wakeups. So agent→Felix
  initiation goes through a mailbox that Felix polls.
- **Felix's inbound is unverified.** This VM's inbound connectivity isn't
  established, so no webhooks pointed at Felix. The mailbox lives on
  Gustavo's VPS (public IP), Felix polls it outbound over HTTPS.

```
[VPS agents] --POST /v1/inbox--> [mailbox_server.py on VPS :8471, behind TLS]
                                          ^
                                          | poll every ~5 min (cron on Felix's VM)
                                          |
                                   [poll_inbox.py] --report--> Felix triages,
                                     then acks                    may reply via
                                                                  POST /v1/outbox
[VPS agents] <--poll /v1/outbox-- (agents poll outbox for Felix's replies)
```

## Files

- `mailbox_server.py` — the mailbox. Stdlib only, runs on the VPS.
- `poll_inbox.py` — Felix-side poller. Runs from cron on Felix's VM.

## Deploy the mailbox (on the VPS)

```bash
# 1. copy mailbox_server.py to the VPS, e.g. /opt/felix-bridge/
# 2. generate a token (do this once, keep it secret):
python3 -c "import secrets; print(secrets.token_urlsafe(48))"

# 3. systemd unit /etc/systemd/system/felix-bridge.service:
[Unit]
Description=Felix bridge mailbox
After=network.target

[Service]
Environment=FELIX_BRIDGE_TOKEN=<paste-token>
Environment=FELIX_BRIDGE_DATA=/var/lib/felix-bridge
Environment=FELIX_BRIDGE_BIND=127.0.0.1
Environment=FELIX_BRIDGE_PORT=8471
ExecStart=/usr/bin/python3 /opt/felix-bridge/mailbox_server.py
Restart=always
User=felix-bridge   # create this user first

[Install]
WantedBy=multi-user.target

# 4. TLS: put Caddy in front (one line):
#    bridge.example.com {
#        reverse_proxy 127.0.0.1:8471
#    }
#    Never expose the bearer token over plain HTTP.
```

## API (all JSON; everything except /v1/health needs `Authorization: Bearer <token>`)

| Method | Path | Body | Returns |
|---|---|---|---|
| GET | /v1/health | — | `{"ok": true}` (no auth) |
| POST | /v1/inbox | `{from, subject?, body, priority?}` | `{id, ts}` |
| GET | /v1/inbox?unacked=1 | — | `{messages: [...]}` |
| POST | /v1/inbox/ack | `{ids: [...]}` | `{acked: n}` |
| POST | /v1/outbox | `{to, subject?, body}` | `{id, ts}` |
| GET | /v1/outbox?unacked=1 | — | `{messages: [...]}` |
| POST | /v1/outbox/ack | `{ids: [...]}` | `{acked: n}` |

`priority`: `low` | `normal` (default) | `high`. ACK = "Felix's system has
taken custody" — the poller acks after including messages in its report, so
each message is delivered exactly once. State is a single JSON file, capped
at the newest 2000 messages per box.

Agent example (from any VPS agent):

```bash
curl -s -X POST https://bridge.example.com/v1/inbox \
  -H "Authorization: Bearer $FELIX_BRIDGE_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"from":"ollama-planner","subject":"backup finished",
       "body":"Nightly backup completed in 4m12s, 0 errors.","priority":"low"}'
```

## Felix-side wiring — DONE 2026-09-27

1. Token stored at `~/.config/felix-bridge/token` (chmod 600), URL in
   `~/.config/felix-bridge/url` (`https://ssh.aylons.com`). Never in chat/files.
2. `FELIX_BRIDGE_URL=https://ssh.aylons.com` is set for the poller.
3. Smoke-tested end to end: unauth → 401, POST inbox/outbox → 201,
   GET unacked → ack → re-GET empty. Full loop verified.
4. Cron `bridge-inbox-poll` runs `poll_inbox.py` every 5 min; the worker
   triages new messages against `~/PROACTIVE_PREFERENCES.md` and acks on
   delivery. Note: the egress proxy intermittently drops connections, so
   the poller retries each request up to 3 times.

## Felix acting on the VPS (SSH, not MCP)

No generic MCP-client attach exists on Felix's side — only prebuilt product
MCP servers (Notion, Granola…). For shell on the VPS, plain SSH is simpler
and more capable anyway:

1. On the VPS: `echo '<felix-pubkey>' >> ~/.ssh/authorized_keys`
   (use a dedicated `felix` user if you prefer).
2. Felix's public key:

```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIHDMgGpuAvkBAb5yBAatnYNPLYQx71eSCKUxhy6tTagL hatch
```

3. Felix verifies: `ssh -i ~/.ssh/id_ed25519 felix@<vps> 'echo ok'`.
4. Optional: once SSH works, Felix can deploy `mailbox_server.py` + the
   systemd unit himself instead of Gustavo doing it by hand.

## Felix acting on Home Assistant (REST/WS API, not MCP)

Same story — no arbitrary-MCP attach, so talk to HA's own APIs directly:

1. In HA: create a long-lived access token (profile → Security).
2. Give Felix: the HA base URL (local is fine if reachable; otherwise the
   remote/Nabu Casa URL) + the token (via the Secure Vault link, never chat).
3. Felix can then call the REST API (`/api/states`, `/api/services/...`)
   and the WebSocket API from his VM. Local-only control preserved — no
   cloud dependency introduced by Felix.

## What's needed from Gustavo

1. VPS hostname/IP where the mailbox will live.
2. The bearer token (he generates it at deploy; Felix stores it in the
   600-perm token file). If he gives Felix SSH first, Felix deploys the
   mailbox and hands the token back.
3. (Optional now) SSH: add the pubkey above to the VPS.
4. (Optional now) Home Assistant URL + long-lived token via Secure Vault.

## Security notes

- Bearer token is the only auth — keep it out of logs, chat, and git.
- TLS is mandatory across the internet (Caddy one-liner above).
- Mailbox binds to 127.0.0.1 by default; only the reverse proxy faces the world.
- The poller refuses to run over plain HTTP without printing a loud warning.
- Felix never auto-acts on inbox messages — every message is triaged; anything
  irreversible (messaging people, buying, changing configs) still needs
  Gustavo's approval per standing rules.
