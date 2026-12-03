---
id: prime-membership-discount-watch
title: Prime membership discount watch (weekly)
enabled: true
owner: goal:prime-membership-discount-watch
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 09:24:00
  dow: [Mon]
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"392638be-c75d-4afc-aa1c-b2ed856c88d5"}'
  presentation_locale: en-US
---
Gustavo's Amazon Prime membership expired (2026-10-13) and he asked to be nudged if a Prime discount appears. Once a week, search the web for current Amazon Prime membership promotions, discounts, or limited-time offers (annual or monthly plans).

Baseline pricing (Oct 2026): $139/year annual, $14.99/month monthly. A 30-day free trial is usually offered on rejoin.

Report to the user ONLY if you find a genuine limited-time discount or promo: e.g. a reduced annual/monthly price, a promo code, a Prime Day / Black Friday / holiday membership deal, or an extended free trial. Do NOT report the standard $139/$14.99 pricing as news, and do NOT report Prime Access ($6.99/mo income-based) or the student plan as news — those are standing programs, not deals. If nothing new, stay silent.
