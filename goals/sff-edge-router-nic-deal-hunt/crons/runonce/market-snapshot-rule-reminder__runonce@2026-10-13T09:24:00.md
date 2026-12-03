---
id: market-snapshot-rule-reminder
title: 'Reminder: market-snapshot rule for deal searches'
enabled: true
owner: goal:sff-edge-router-nic-deal-hunt
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-13T09:24:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"392638be-c75d-4afc-aa1c-b2ed856c88d5"}'
  presentation_locale: en-US
---
Remind Gustavo of his 2026-10-12 deal-search setup rule: every deal watch/search he configures should include a periodic market-landscape snapshot (cheapest ~5 listings regardless of price gate) alongside the qualifier reports — because the Scout only reports gate-passers, and a wrong threshold (like the stale $28 i226 dual-port gate) silently hides the whole market. Keep it to one short nudge in chat.
