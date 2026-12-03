<!-- proactive-explanation:run:proactive_notification:phase-498600-o3579:high:item:1 -->
# Uptown↔Argonne tunnel is down — Regis's diagnosis and two-step fix, and it blocks Wednesday's dry-run prep

## Lookup

`⁨muse.db⁩` references:

| Table | Keys |
| --- | --- |
| `agent.context_items` | `agent_id=50c87526-b70c-4158-b01a-39333f3196cc`; `agent_id=d809442b-1be1-456a-ab3f-b142513f1432` |
| `agent.message_mailbox` | `submission_id=e56805c3-49fa-4335-be56-c3215563b9fc` |
Prepared: ⁨2026-11-18T01:09:31Z⁩.

## Why this matters

Why it matters now: at 18:58 CT tonight (Nov 17) Regis reported he cannot reach Uptown — his side is up (the serve on diagpc14 is running), but Uptown's tunnel to diagpc14 is down, most likely Uptown's connection to Argonne after a suspend/move: VPN not up, or the tunnel services didn't come back (source:170). This is not abstract infra: Regis told Gustavo the talk images will only be visible in Emacs once Uptown is back (source:175), and Regis's night batch includes the merge of all stage pieces plus a stage runbook for Wednesday's dry run, with his leads idle while Uptown sleeps (source:173). Wednesday's dry run plan has live Regis in it, so the tunnel needs to be back before Wednesday afternoon at the latest — tonight is the cheap time to fix it.

Selected for high priority at ⁨2026-11-18T01:12:00.841767+00:00⁩. Record created ⁨2026-11-18T13:05:11.581438271+00:00⁩; delivery is not yet confirmed.


**Delivery outcome (⁨2026-11-18T13:06:25.298970+00:00⁩):** Sent. Queue state: `⁨delivered⁩`.
Reason: `⁨delivered⁩`.
`⁨agent.message_mailbox.submission_id=e56805c3-49fa-4335-be56-c3215563b9fc⁩` resolves the delivery transcript.
<!-- proactive-outcome:proactive_notifier:run:proactive_notification:phase-498600-o3579:high -->
