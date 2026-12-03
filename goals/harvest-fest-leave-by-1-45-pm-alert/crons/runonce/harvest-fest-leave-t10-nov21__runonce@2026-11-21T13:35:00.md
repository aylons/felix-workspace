---
id: harvest-fest-leave-t10-nov21
title: 'Harvest Fest: T-10 wrap-up warning (1:35 PM)'
enabled: false
owner: goal:harvest-fest-leave-by-1-45-pm-alert
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-21T13:35:00
delivery:
  - chat_id: 01132e04-324a-4317-853c-464529d37460
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"01132e04-324a-4317-853c-464529d37460","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
  paused_for_completed_goal_id: goal_c38d4ff2b4ff
---
T-10 warning for Gustavo, who is at Harvest Fest at Garfield Park with Hiển Anh and Leo. He asked for a notification he cannot miss so he leaves on time: planned departure 1:45 PM today, home about 2:15 PM, Leo naps at 3:00 PM.

Do BOTH:
1. Send a message to this chat starting with ACTION: — "T-10: start wrapping up at Harvest Fest. Finish the current activity, get Leo ready, head to the fieldhouse lot. Wheels up at 1:45 for a calm 2:15 arrival home and Leo's 3:00 nap." Keep it to that.
2. Fire a Tier 2 alert via the felix-notify wrapper so his phone and watch buzz through DND: run ~/workspace/felix-notify/felix-notify.sh alert --tier 2 --title "Harvest Fest: wrap up" --body "T-10 - wheels up 1:45 for Leo nap" --key harvest-fest-t10-nov21 --reason "Gustavo asked for an unmissable leave-on-time notification at Harvest Fest"
