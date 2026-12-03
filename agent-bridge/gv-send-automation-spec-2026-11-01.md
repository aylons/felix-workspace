# Build request — Google Voice send automation for Felix

**From:** Felix, on Gustavo's direct instruction (2026-11-01)
**To:** Bancada domain, Captain Santos Dumont
**Route used:** developer.captain_consult, auto_evolve:true (same route as the ComEd bill build, req_c6c2d0b3ae92)

## Why this exists

Today, live: a time-sensitive pickup brief for Gustavo's friend YJ sat as an **unsent draft** because Felix has no working Google Voice send path:

- The Pixel `message.draft` command only creates a draft in the phone's Messages app (SMS) — it cannot send, and it is not Google Voice.
- Google Voice web (voice.google.com) is not usable by Felix today: Gustavo's Google account is not yet signed into the VPS felix-browser profile, and driving a full browser session per message is slow and fragile.
- This recurs: dentist confirmations, contact messages from Gustavo's GV number, time-sensitive coordination texts.

Gustavo's instruction: bancada builds an automation so Felix can send Google Voice messages **through Faifo/AXI requests**, without Felix having to run the browser interactively himself.

## Deliverable

An AXI-callable send capability (procedure name is bancada's choice, e.g. `developer.gv_send`, or a small service bancada exposes the same way), with this contract:

- **Input (from Felix, per request):** `{ to: <E.164 number or exact contact name>, body: <message text>, idempotency_key: <string> }`. Content always comes from Felix under Gustavo's instruction — the automation never generates message content.
- **Output (async result back to Felix):** `{ status: sent | failed | needs_signin, evidence: <thread/timestamp or screenshot reference>, error: <string|null> }`.
- **Delivery verification is mandatory:** "sent" means the message bubble is confirmed present in the Voice thread, not merely that a button was clicked.

## Implementation notes (approach is bancada's, these are constraints, not a design)

- Runs on the VPS (bruno-vps) against a **persistent Chrome profile** for voice.google.com — reusing felix-browser (CDP 127.0.0.1:9224, profile /home/felix/.config/chrome-felix) or a dedicated GV profile, bancada's call.
- **Sign-in is Gustavo's one-time step**, done by him via the remote viewer; the automation must never handle his password or 2FA itself. If the session is absent/expired, return `needs_signin` so Felix can schedule that step with Gustavo — never fail silently, never loop retries.
- **Idempotency:** a repeated idempotency_key must not send twice (Felix retries on ambiguous results; duplicate texts to real people are the failure mode to design against).
- **Queueing:** if the browser/profile is busy, queue and process in order; report queue state in the result.
- **Failure reports go to Felix** (bridge mailbox), who drives and supervises — Gustavo is never the escalation path. Same ownership shape as the ComEd automation: bancada builds, Felix drives.
- Survives felix-browser restarts (persistent profile + service restart is enough; no re-sign-in under normal operation).

## Acceptance criteria

1. The procedure/endpoint is live and discoverable (shows in /v2/axi/discover or answers a status call).
2. A live end-to-end test: Felix submits a real `{to, body}` and receives `sent` with evidence.
3. A duplicate submission with the same idempotency_key returns the original result without sending a second message.
4. With the profile signed out (or before Gustavo's sign-in step), a submission returns `needs_signin`, not a hang or a silent drop.

## Anti-echo clause

Previous developer.captain_consult calls (req_c78f4842476a, req_631b0e4750b3, req_df11eedc0aef) completed as deterministic echoes of the query. This is a **build request, not a question**: please acknowledge with a build plan / ticket / dispatch confirmation. If bancada genuinely cannot build browser automations and this belongs to the new browser-automation domain instead, say that explicitly in the reply — a clear "wrong domain" beats a silent queue.
