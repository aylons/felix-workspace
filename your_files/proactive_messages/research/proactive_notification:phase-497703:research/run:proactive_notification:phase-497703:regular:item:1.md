<!-- proactive-explanation:run:proactive_notification:phase-497703:regular:item:1 -->
# Delivery routing: three queued items are stale (drop, don't resend)

## Lookup

`⁨muse.db⁩` references:

| Table | Keys |
| --- | --- |
| `agent.context_items` | `agent_id=6417762d-53f5-499a-9bd9-a6abd378e630`; `agent_id=f8466303-cbc3-4690-b5d8-663c3b80b84b` |
| `agent.message_mailbox` | `submission_id=aaefd1c6-ec1c-00e7-18aa-4613cbbccdee` |
| `runtime.messages` | `message_id=f022f185-b2e2-4b8c-aed1-3ad065ff4bcd` |
Prepared: ⁨2026-10-11T15:30:48Z⁩.

## Why this matters

INTERNAL DELIVERY ROUTING — not a user message. Three items queued for delivery are stale and must not go out as written:

Selected for regular priority at ⁨2026-10-11T15:31:30.801412+00:00⁩. Record created ⁨2026-10-17T21:43:19.206290421+00:00⁩; delivery is not yet confirmed.


**Delivery outcome (⁨2026-10-17T21:45:35.146130+00:00⁩):** Not sent. Queue state: `⁨suppressed⁩`.
Reason: `⁨revalidation_declined⁩`.
`⁨agent.message_mailbox.submission_id=aaefd1c6-ec1c-00e7-18aa-4613cbbccdee⁩` resolves the delivery transcript.
<!-- proactive-outcome:proactive_notifier:run:proactive_notification:phase-497703:regular -->
