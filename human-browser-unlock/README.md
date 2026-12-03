# human-unlock-gate — phone-tap Bitwarden PIN unlock for the human browser

Built 2026-11-22 (Félix, at Gustavo's direction). Lets an agent driving the
clean human browser on bruno-home ask Gustavo for a Bitwarden unlock; Gustavo
sees a screenshot of the browser on his phone and releases the vault **PIN**
with one deterministic tap. The master password is never involved.

## Architecture

```
driver/agent ──POST /request-unlock──▶ gate (bruno-home, :8795, tailnet only)
                                          │ 1. screenshot of :114 (import)
                                          │ 2. Tier-2 alert via felix-notify
                                          │    (HA push to Pixel + watch,
                                          │     body carries the screenshot URL)
                                          ▼
Gustavo's phone ──sees screenshot──▶ taps "Unlock BW" Tasker shortcut
                                          │ POST /release {pin} + gate token
                                          ▼
gate ──xdotool on :114──▶ Bitwarden popup (Ctrl+Shift+U) ──OCR guard: a PIN
field must be visible──▶ PIN typed via xdotool stdin ──▶ Enter ──▶ unlocked
                                          │
vault relocks itself: Bitwarden vault timeout (set to 1 minute by Gustavo)
```

Components:
- **Gate service**: `human-unlock-gate.service` (systemd, User=felix) running
  `/home/felix/human-unlock/gate.py` (Python 3 stdlib only). Listens on
  **100.78.234.86:8795 only** (tailnet interface; never 0.0.0.0, never LAN).
- **Token**: 64-hex shared secret at
  `/home/felix/.config/human-unlock-gate/token` (mode 600). Held by the gate,
  by Gustavo's Tasker task, and read by drivers from the config file over
  SSH. Never printed in logs or docs.
- **Notification**: felix-notify (`POST 127.0.0.1:8791/alert`, tier 2 →
  HA mobile app push, channel "Felix Important", phone + watch). The
  felix-notify payload has no image field, so the screenshot is served by
  the gate itself at `GET /shot/<window_id>?k=<per-window key>` (128-bit
  random key per window, link travels only inside the push body; screenshots
  are pruned after 1 hour).
- **Browser side**: Firefox on Xvfb :114 (`human-browser.service`). The gate
  only sends X11 input to it. **The browser is never restarted as part of
  this flow** (Gustavo's rule: the session resets only when he is at his
  desk to redo the master-password login).

## Endpoints

All except `/health` and `/shot/...` require the gate token, as header
`X-Gate-Token: <token>` (or a `"token"` field in the JSON body).

- `GET /health` → `{"ok": true, ...}` (no state, no secrets)
- `GET /status` → `{"state": "idle|pending|unlocking",
  "last_result": ..., "last_result_at": ..., "window_id"/"expires_in_s"
  while pending}` — what a driver polls.
- `POST /request-unlock` `{"context": "why you need the unlock"}` →
  captures the screenshot, sends the push, opens a **60-second** window.
  If a window is already open it returns it (`already_pending: true`)
  instead of spamming a second push.
- `POST /release` `{"pin": "...", "dry_run": false}` → accepted **only**
  while a window is pending (otherwise `409 no_pending_window` /
  `window_expired`). On acceptance the gate drives the Bitwarden popup and
  types the PIN. `dry_run: true` types into the field and clears it
  **without submitting** — acceptance-test mode only; the phone task never
  sends it.
- `GET /shot/<window_id>?k=<key>` → the PNG for that window.

## Security rules (as built)

- The released secret is the **PIN, never the master password**. Worst case
  from any leak in this system is a PIN rotation, not a master-password
  change.
- The PIN is **never stored at rest** on the server: it exists only in the
  gate process's memory between `/release` and the typing call, and the
  request object is scrubbed in a `finally` block.
- The PIN **never appears in argv** (typed via `xdotool type --file -` on
  stdin), **never in logs** (the handler logs method + path only, query
  strings stripped; bodies are never logged), **never in any file**.
- Typing is guarded: before typing, the gate screenshots the popup region
  and OCRs it (tesseract); unless the word **PIN** is visible it aborts
  (`422 no_pin_field_visible`) and types nothing. This prevents the PIN
  being typed into a web page or the wrong dialog if Bitwarden is showing
  the login or master-password screen, or the vault is already unlocked.
- The gate **never submits a test/dummy PIN**. The only pre-production
  typing test used a labeled placeholder in `dry_run` mode (typed, then
  cleared, never submitted).
- The PIN is generated and long (up to 128 chars accepted, any characters
  Bitwarden allows); it travels from the phone over Tailscale (WireGuard)
  and is only useful inside a live 60 s window with the gate token.

## Relock behavior

Relock is the **Bitwarden vault timeout**, set by Gustavo in the extension
(Settings → Vault timeout = 1 minute). The gate does not lock the vault
itself and never restarts the browser to force a lock. (The cloned
extension's previous timeout value could not be read from its storage
metadata without opening vault data, so it is Gustavo's to set/confirm —
see PHONE-SETUP.md "One-time preparation".)

## Failure modes

- **No push arrives** → felix-notify down or HA unreachable:
  `/request-unlock` returns `502 notify_failed` and does **not** open a
  window (a window Gustavo never hears about would be useless).
- **Window expires** (no tap in 60 s) → state returns to idle with
  `last_result: "expired"`; a late `/release` gets `409`.
- **Popup shows login / master-password screen** (e.g. extension logged
  out) → OCR guard aborts with `422`; nothing is typed. Gustavo must sign
  in himself via VNC — by design, no one else ever handles the master
  password.
- **Vault already unlocked** → popup shows the vault, no PIN field → same
  `422`; the driver can simply proceed.
- **Gate service dies** → systemd restarts it (`Restart=on-failure`); all
  state is in-memory, so a restart just clears any pending window.
- **Screenshot fails** → `500 screenshot_failed`, no window opened.

## Operating notes

- Manage: `sudo systemctl {status,restart} human-unlock-gate` on bruno-home.
  Restarting the gate is always safe; it does not touch the browser.
- Logs: `journalctl -u human-unlock-gate` — request lines and state
  transitions only; no secrets by construction.
- Phone side: see `PHONE-SETUP.md` in this folder.
- Source copies kept on this VM in `~/workspace/human-browser-unlock/`
  (`gate.py`, `human-unlock-gate.service`, `gate_test.py`); the deployed
  copies live in `/home/felix/human-unlock/` on bruno-home.
