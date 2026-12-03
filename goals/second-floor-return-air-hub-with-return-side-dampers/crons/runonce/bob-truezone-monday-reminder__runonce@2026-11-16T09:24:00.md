---
id: bob-truezone-monday-reminder
title: Bob Wernersbach / TrueZONE — Monday check-in before Tuesday meet
enabled: true
owner: goal:second-floor-return-air-hub-with-return-side-dampers
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-16T09:24:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"167d7928-7c6b-4ffd-a078-30f3214a0064"}'
  presentation_locale: en-US
---
Remind Gustavo about the Bob Wernersbach TrueZONE kit thread, one day before the proposed meet.

Context: Gustavo proposed Tue Nov 17, 2026 at 4:30 PM at the Munster police station for Bob's $200 Honeywell TrueZONE kit (HZ311 panel + ARD12 + ARD10 + 2× ARD8 dampers + C7735A sensor). Bob replied on Nov 11 at 2:34 PM: "Ok I will let you know" — acknowledged, not confirmed. Gustavo's position Nov 11 evening: the return-hub project itself is months out and Bob's non-confirmation doesn't concern him much, BUT the Tuesday trip is cheap and the kit is worth getting — he explicitly wants this Monday reminder and a ping is worthwhile.

Before delivering, check the current state of the thread: read ~/workspace/marketplace-messages/open-items.json and, if needed, the Messenger Marketplace thread with Bob Wernersbach (cid.g.4644300959226792) via the messenger_read connector.

Deliver to the main chat:
- If Bob has since confirmed: say so plainly, with the meet details (Tue Nov 17, 4:30 PM, Munster police station, $200 cash) and that the dampers go to his Argonne office afterward if bought.
- If Bob still hasn't confirmed: remind Gustavo the meet is tomorrow, Bob's last word was "Ok I will let you know" on Nov 11, and ask whether he wants to nudge Bob today. Offer a short logistics-only draft if he wants one; do not send anything yourself.
- If the deal died (Bob sold it, declined, or thread closed): say that briefly and close the loop.

Keep it short. Do not send any message to Bob.
