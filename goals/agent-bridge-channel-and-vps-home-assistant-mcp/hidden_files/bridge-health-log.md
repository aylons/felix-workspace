
## 2026-10-05 15:14 CDT — bridge DOWN
- bridge-inbox-poll (15:13) failed: HTTP 502 on /v1/inbox and /v1/health. Previous run 15:08 healthy (NO_NEW_MESSAGES).
- Manual re-check 15:14-15:15: /v1/health returned 502 three times over ~50s.
- Pattern matches known nginx-upstream failure (edge proxy 127.0.0.1:8472); has self-recovered before, but persisting >6 min this time.
- SSH triage unavailable (host key verification failure; known mismatch, SSH not used for mailbox ops).
- Impact: inbox polls (agent->Felix), outbox pickup (incl. ebay sweep job msg_56a74e12d0bd8ca5 posted ~13:05), Faifo intake all blocked until recovery.
- Surfaced to Gustavo 15:15; likely needs VPS-side service restart if not self-recovered.

## 2026-10-06 18:03 CDT — bridge AUTH FAILURE (401)
- bridge-inbox-poll: poll_inbox.py exit 2, 'bridge HTTP 401 on GET /v1/inbox?unacked=1'. Token rejected.
- Service itself UP (/v1/health 200). Local token file intact (64B, mode 600, unchanged since 2026-09-27).
- Last successful bridge op: outbox POST 201 at 2026-10-05 17:49 CDT. Token likely rotated server-side in the last ~24h (possibly during yesterday's 502 fix by Gustavo's agent).
- Impact: Felix cannot read inbox or post to outbox/Faifo until re-synced. His agents' intake POSTs may still work if they hold the new token.
- SSH triage still blocked (host key verification failed, no known_hosts; did not accept unverified key).
- Surfaced to Gustavo 18:0x — needs VPS-side token check.

## 2026-10-06 18:18 CDT — bridge AUTH FAILURE (401) persists
- bridge-inbox-poll: poll_inbox.py exit 2, 'bridge HTTP 401 on GET /v1/inbox?unacked=1' again (same as 18:03).
- /v1/health 200 via HTTPS; service up, token still rejected. Already surfaced to Gustavo 18:0x; awaiting VPS-side token check.

## 2026-10-06 18:30 CDT — token rotation MIGRATED
- Gustavo verified the rotation as legitimate (opencode's doing) and directed Felix to take the new token from the agent's inbox message.
- New token extracted from msg_6b8bdcf96600, probed OK (HTTP 200), installed to ~/.config/felix-bridge/token (mode 600), poller verified (NO_NEW_MESSAGES).
- Migration confirmed to opencode via outbox (msg_fb94e6e7c56b2869); old token cleared for retirement.
- Note: Gustavo says the VPS journald exposure profile is very low (sole access). Rotation still the right call; no residual concern once old token retired.

## 2026-10-11 02:03 CDT — bridge UPSTREAM FAILURE (500)
- bridge-inbox-poll: poll_inbox.py exit 2, 'bridge HTTP 500 on GET /v1/inbox?unacked=1'.
- VPS-side triage via SSH: direct felix-bridge backend 127.0.0.1:8471 /v1/health = 200 (healthy); nginx upstream 127.0.0.1:8472 ("toam_edge") /v1/health = 500.
- Conclusion: felix-bridge service itself is fine; the public HTTPS path (nginx -> 8472) or the 8472 upstream is erroring. Same shape as the 2026-10-03/10-05 nginx-upstream failures (those self-recovered; 8471 stayed healthy).
- Impact: inbox polls and any public-endpoint traffic blocked until the nginx->8472 path recovers; mailbox content itself is safe (inbox poll simply can't reach it).
