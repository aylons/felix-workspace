---
id: stay-puft-charge-check-nov11
title: Stay Puft charge check — did 16% climb or collapse?
enabled: true
owner: goal:dreame-robot-launch-hold
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-11T10:40:00
delivery:
  - chat_id: a263eb1a-91f0-4ee0-8059-b8796b244800
metadata:
  originating_chat_context_json: '{"chat_id":"a263eb1a-91f0-4ee0-8059-b8796b244800","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Check Stay Puft (Dreame L40) charging in Home Assistant via https://home.aylons.com with the token in ~/.config/felix-ha/token (never quote the token). Read sensor.stay_puft_battery_level, sensor.stay_puft_charging_status, sensor.stay_puft_error, vacuum.stay_puft, sensor.dreame_l40_stay_puft_power, and the history since 2026-11-11T15:50Z for battery/charging/error.

Baseline at 09:50 CST Nov 11: battery 16%, charging, error low_battery_turn_off, dock power 35W, after an overnight repeat of the Nov 8-9 fault (16% at 22:58 Nov 10, collapse 15%→1% in ~80s at 23:20, then fake 100%/charging_completed overnight).

Report to Gustavo in this chat: did the % climb steadily from 16% (good sign, keep charging, no clean run), stay flat, go unavailable/offline, or collapse/jump to a fake 100% again (internal battery/BMS/charging-board fault confirmed — advise stopping dock attempts and opening/repair route)? Also verify automation.stay_puft_daily_clean and automation.clean_when_nobody_home_afternoon are still OFF and say so. Do not start any clean, do not change any automation, do not command the vacuum.
