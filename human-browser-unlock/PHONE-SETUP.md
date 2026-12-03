# Phone setup — "Unlock BW" Tasker task (Pixel 11 Pro)

Purpose: one deterministic tap on your phone releases the Bitwarden **PIN**
(never the master password) to the unlock gate on bruno-home, but only while
a 60-second unlock window is open. The PIN is a long generated string that
lives in your Bitwarden vault as an item; you paste it into this task once.

## Facts you need while building the task

- Gate base URL (tailnet only): `http://100.78.234.86:8795`
- Release endpoint: `POST http://100.78.234.86:8795/release`
- Header: `X-Gate-Token: <GATE TOKEN>` — the token is stored on bruno-home at
  `/home/felix/.config/human-unlock-gate/token` (mode 600). Félix can read it
  to you over a secure channel when you build the task; it is never sent in
  chat logs or docs. Treat it like a password.
- Body (JSON): `{"pin": "<THE PIN>"}` — in the task this is
  `{"pin": "%BW_PIN"}` (see below).
- Transport is plain HTTP **inside Tailscale** (WireGuard-encrypted). The
  token + the 60 s pending-window rule mean a captured request is worthless
  outside a live window.

## One-time preparation (in the VPS human browser, at your desk)

1. VNC into the human browser, sign in to Bitwarden with the **master
   password** (your hands only).
2. In Bitwarden: generate the unlock PIN with the password generator
   (long — e.g. 32+ characters, letters+digits+symbols) and save it as a
   vault item (e.g. "Human browser unlock PIN").
3. Set that value as the extension's unlock PIN
   (Bitwarden → Settings → Unlock with PIN).
4. Set **Vault timeout = 1 minute** (Bitwarden → Settings). This is the
   relock: after any unlock, the vault locks itself again within a minute.
   Do not use "On browser restart" — the human browser is never restarted
   as part of this flow.

## Build the Tasker task

Task name: `Unlock BW`

1. **Variable Set**
   - Name: `%BW_PIN`
   - To: *(paste the generated PIN here, once, from the Bitwarden app)*
   - (This keeps the PIN in exactly one place in the task. The task itself
     is protected by your phone's lock; also enable Tasker's own lock code
     under Tasker → Preferences → General → Lock Code if you want a second
     layer.)
2. **HTTP Request**
   - Method: `POST`
   - URL: `http://100.78.234.86:8795/release`
   - Headers:
     ```
     X-Gate-Token: <GATE TOKEN>
     Content-Type: application/json
     ```
   - Body: `{"pin": "%BW_PIN"}`
   - Timeout: `20` seconds
   - Output Variables: enable, and set **Structure Output (JSON, etc.)** on
     if your Tasker version offers it; store the HTTP response code in
     `%BW_CODE` (HTTP Request exposes it as `%http_response_code` — assign
     it to `%BW_CODE` with a Variable Set right after, or just use
     `%http_response_code` directly in step 3).
   - Continue Task After Error: **ON** (so step 3 can report failures).
3. **Flash** (result feedback)
   - Text: `Unlock: %http_response_code` — you should see `Unlock: 200`
     after a successful release. Common failures: `409` = no window open
     (ask Félix/the driver to request an unlock first), `401` = token
     mismatch, `422` = the PIN field wasn't on screen (vault may already be
     unlocked, or Bitwarden is showing the login/master-password screen).

## Trigger (the one tap)

- Add a **Tasker Task Shortcut** to your home screen:
  long-press home screen → Widgets → Tasker → **Task Shortcut** → choose
  `Unlock BW`. One tap on that icon = the whole release.
- Optional second trigger: a Tasker Profile on the HA notification — not
  required for v1. The felix-notify alert already lands on your phone and
  watch with the screenshot link; you read it, then tap the shortcut.

## How a live unlock goes

1. The driver (Félix/agent) hits a login in the human browser and calls the
   gate's `/request-unlock`.
2. You get a Tier-2 push (phone + watch): "Bitwarden unlock requested",
   with a screenshot link so you can see exactly what the browser shows.
3. You tap **Unlock BW** on the home screen within 60 seconds.
4. The gate types the PIN into Bitwarden on bruno-home, the vault unlocks,
   and it relocks itself within 1 minute (vault timeout). The PIN is never
   stored on the server — it exists there only in the gate's memory for
   the seconds it takes to type.

## Notes / limits

- An importable Tasker XML is deliberately **not** included: Tasker's
  HTTP Request action argument layout varies by version, and a bad import
  could silently mis-send the PIN. The steps above take ~3 minutes and are
  exact.
- If you ever suspect the PIN leaked: rotate only the PIN in Bitwarden and
  update `%BW_PIN` in this task. The master password is never involved.
- If the gate token leaks: tell Félix — rotating it is a one-line change on
  bruno-home plus updating the header in this task.
