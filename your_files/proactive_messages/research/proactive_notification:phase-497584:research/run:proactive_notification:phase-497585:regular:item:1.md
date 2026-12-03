<!-- proactive-explanation:run:proactive_notification:phase-497585:regular:item:1 -->
# Your on-order ESP32-C3s can sense motion through walls — ESPectre + ESPHome

## Lookup

`⁨muse.db⁩` references:

| Table | Keys |
| --- | --- |
| `agent.context_items` | `agent_id=64694ad1-7cd1-42bc-a2b2-d28baaf920d4`; `agent_id=b2f97259-5900-438e-a114-fbc91680f1f0` |
| `agent.message_mailbox` | `submission_id=227fd0e6-9ae5-0072-cd81-15e2735059a7` |
| `feed.units` | `unit_id=50c2ea0a-58ab-4b85-a17c-08a3e995bf2b` |
Prepared: ⁨2026-10-06T16:49:08Z⁩.

## Why this matters

Why this matters now: a feed item published today (10:28 local) flagged a bare-ESP32 through-wall motion sensor reading Wi-Fi channel-state data (source:1). I verified the technique and found the project that fits his stack: ESPectre (francescopace/espectre, 9.4k stars, GPLv3) — "turn an ESP32 into a private, local Wi-Fi motion sensor," with an ESPHome firmware path (native HA entities) plus Native (MQTT) and Matter paths. A community build log (bagg3rs/naboo) documents whole-house coverage on 5× ESP32-C3 boards with an ESPHome external component exposing binary motion + movement score (0–100) + threshold to HA. The recipe: ESP-IDF framework (not Arduino) in ESPHome, CONFIG_ESP_WIFI_CSI_ENABLED=y, external_components from github://francescopace/espectre. Or flash from a browser at espectre.dev.

Selected for regular priority at ⁨2026-10-06T17:44:12.474244+00:00⁩. Record created ⁨2026-10-06T17:44:13.011405049+00:00⁩; delivery is not yet confirmed.


**Delivery outcome (⁨2026-10-07T12:24:40.417494+00:00⁩):** Not sent. Queue state: `⁨suppressed⁩`.
Reason: `⁨producer_gate_closed⁩`.
`⁨agent.message_mailbox.submission_id=227fd0e6-9ae5-0072-cd81-15e2735059a7⁩` resolves the delivery transcript.
<!-- proactive-outcome:proactive_notifier:run:proactive_notification:phase-497585:regular -->
