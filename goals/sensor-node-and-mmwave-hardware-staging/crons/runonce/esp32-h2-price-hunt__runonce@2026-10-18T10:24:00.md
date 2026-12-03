---
id: esp32-h2-price-hunt
title: Hunt cheapest ESP32-H2 SuperMini boards (vs C6)
enabled: true
owner: goal:sensor-node-and-mmwave-hardware-staging
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-18T10:24:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
# Hunt: cheapest ESP32-H2 SuperMini boards (Gustavo authorized 2026-10-17 night)

## Context
Gustavo decided his sensor/actuator fleet goes ZigBee via ESP32-C6 routers (~$6.50/board in 5-packs; Aomoproing 5-pack $32.48 on Newegg). The H2 would be the cleaner ZigBee-only chip, but the only H2 boards found so far cost ~$19.50 each (2-pack $38.99) — too expensive. He asked for a price hunt: if H2 shows up near C6 parity (~$6–8/board), it reopens the chip choice; otherwise C6 stands. He explicitly named AliExpress, Alibaba, Banggood, "and maybe other sources I don't know" — so cover those plus LCSC, Temu, and the Espressif/Ai-Thinker official stores.

## The hunt
Using browser tasks (one per venue as needed), find purchasable listings for ESP32-H2 SuperMini (or H2 Mini) development boards, ideally 5-packs, and report for each: exact product title, quantity, price in USD, shipping cost to the US, and product page URL. Venues: AliExpress, Alibaba, Banggood, LCSC (lcsc.com), Temu. Price discovery ONLY — do not purchase, add to cart, or sign in beyond existing saved sessions. If a venue bot-blocks you, note it and move on; do not try to bypass.

## Constraints
- Gustavo's relevant search terms: "ESP32-H2 SuperMini", "ESP32-H2 Mini development board".
- Known anchors: C6 5-pack $32.48 (~$6.50/board) on Newegg; H2 2-pack $38.99 (~$19.50/board). The question is whether any H2 listing gets near ~$7/board.
- If the browser is still down (it was failing with "site-safety configuration is unavailable" on 2026-10-17 night), try once per venue and report the outage rather than hammering it.

## Deliver
Report back in the main chat: the cheapest 2–3 H2 options with delivered totals, the verdict (near C6 parity or not), and a recommendation. If nothing beats ~$10/board, say plainly that C6 stands. Log the outcome to ~/memory/2026-10-18.md. One-shot job: fires once and is done.
