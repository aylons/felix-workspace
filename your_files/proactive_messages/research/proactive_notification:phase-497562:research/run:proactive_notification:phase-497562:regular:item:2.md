<!-- proactive-explanation:run:proactive_notification:phase-497562:regular:item:2 -->
# Proposal: delegate the HA radar's eBay leg to the Scout (ready-to-post spec)

## Lookup

`⁨muse.db⁩` references:

| Table | Keys |
| --- | --- |
| `agent.context_items` | `agent_id=0b5db1e4-5d9f-474c-8f2d-5e645feed029`; `agent_id=51ed508e-81e9-41f9-ada2-8f8b5bfbfa26` |
| `agent.message_mailbox` | `submission_id=fc6bc266-4ecd-35d7-0ed4-483cd09459f5` |
| `goals.updates` | `update_id=goal_update_8df3508b3392` |
| `runtime.messages` | `message_id=assistant-msg-4ef0c2b4-4dad-45d8-ade6-13aeeaf66adb` |
Prepared: ⁨2026-10-05T18:38:52Z⁩.

## Why this matters

Why it matters now: Gustavo's standing instruction (2026-10-05, source:44) is that eBay searches run on his side — Felix posts the source job to the bridge outbox directly, no asking first. The SFF cron's eBay leg was just moved this way. The Home Automation deal radar still runs its eBay leg as 13 site-scoped web-search snapshot queries per run (see run-20261005-1227/README.md), which is the same degraded mechanism — it found the Metra lead but couldn't price it. Delegating the HA radar's eBay leg to the Scout's live eBay API is the direct application of his pattern, and it fixes the pricing blind spot permanently.

Selected for regular priority at ⁨2026-10-05T18:45:09.252029+00:00⁩. Record created ⁨2026-10-06T00:20:15.214905808+00:00⁩; delivery is not yet confirmed.


**Delivery outcome (⁨2026-10-08T20:50:27.643274+00:00⁩):** Message sent; this item's inclusion is unknown. Queue state: `⁨delivered⁩`.
Reason: `⁨delivered⁩`.
`⁨agent.message_mailbox.submission_id=fc6bc266-4ecd-35d7-0ed4-483cd09459f5⁩` resolves the delivery transcript.
<!-- proactive-outcome:proactive_notifier:run:proactive_notification:phase-497562:regular -->
