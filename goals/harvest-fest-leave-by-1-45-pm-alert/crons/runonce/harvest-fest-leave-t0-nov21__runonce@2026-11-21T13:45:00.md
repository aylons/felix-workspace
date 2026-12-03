---
id: harvest-fest-leave-t0-nov21
title: 'Harvest Fest: leave now (1:45 PM)'
enabled: false
owner: goal:harvest-fest-leave-by-1-45-pm-alert
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-21T13:45:00
delivery:
  - chat_id: 01132e04-324a-4317-853c-464529d37460
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"01132e04-324a-4317-853c-464529d37460","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
  paused_for_completed_goal_id: goal_c38d4ff2b4ff
---
T-0 leave time for Gustavo, who is at Harvest Fest at Garfield Park with Hiển Anh and Leo. He asked for a notification he cannot miss so he leaves on time: departure is NOW (1:45 PM today), home about 2:15 PM, Leo naps at 3:00 PM.

Do ALL:
1. Send a message to this chat starting with ACTION: — "T-0: leave Harvest Fest now. Leo in the car, wheels rolling — home about 2:15, nap at 3:00." Keep it to that.
2. Fire a Tier 2 alert via the felix-notify wrapper so his phone and watch buzz through DND: run ~/workspace/felix-notify/felix-notify.sh alert --tier 2 --title "Leave Harvest Fest now" --body "Wheels up - home 2:15, Leo nap 3:00" --key harvest-fest-t0-nov21 --reason "Gustavo asked for an unmissable leave-on-time notification at Harvest Fest"
3. Close the tracked item goal_c38d4ff2b4ff (slug harvest-fest-leave-by-1-45-pm-alert) with tracking.set_status completed, reason: leave alert delivered at 1:45 PM.
