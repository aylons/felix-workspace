---
id: esp32-fleet-bom-correction-sunday-note
title: 'Sunday note: ESP32 fleet BOM correction (1 node in agent BOM vs 11 needed)'
enabled: true
owner: goal:sensor-node-and-mmwave-hardware-staging
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-18T09:24:00
timeout_secs: 1800
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
# ESP32 fleet BOM correction — deliver the forwarding-ready note to Gustavo on Sunday morning

## Background
Gustavo's agent layer (his own agents' BOM) plans a SINGLE ESP32 (the Navien water-heater serial bridge line). His actual decided architecture needs ELEVEN ESP32-class nodes. The risk is not buying wrong — it is his agents doing ESPHome fleet provisioning, IP planning, or enclosure/power staging from the wrong BOM (provisioning for 1 node instead of 11). This was flagged as an open friction in his alignment synthesis; a proactive note was prepared for him to approve and forward to lead_engineer via the bridge outbox (architecture questions route to lead_engineer per his ~/AGENTS.md routing guide; never scout for this). It was deliberately held for Sunday morning when he has energy.

## Transport decision (Gustavo, 2026-10-17 night) — reflect this in the forwarded note
Two tiers. ZigBee tier: ALL sensor/actuator nodes on ESP32-C6 as Zigbee routers via ESPHome's native Zigbee component (~$6.50/board in 5-packs; Aomoproing 5-pack $32.48 on Newegg). Wi-Fi/BLE tier: the 19 C3 boards (18 Temu ETA Oct 27–30 + 1 arrived) — BLE arrival/departure presence, Bluetooth proxy for the label printer, INMP441 voice-capture portals (server-side wake word, his DSP path). Wi-Fi is reserved for bandwidth jobs only (voice/sound/video). Rationale: his Deco mesh is already struggling, and 802.15.4's tiny frames + 16 channels + true mesh fit small-frequent-transmission traffic far better than 2.4 GHz Wi-Fi under contention. H2 would be the cleaner Zigbee-only chip but costs ~$19.50/board — C6 stands unless a price hunt finds H2 near parity (hunt queued). He does the node design himself. ~11 C6 boards still to buy; the C3s are fully assigned, not spares.

## The 11-node ZigBee fleet (verified from his goal workspaces 2026-10-17)
1. C6 ZigBee + DS18B20 on hot stub — 2nd-floor bathroom (first node; time-to-hot baseline for the purge loop)
2. C6 ZigBee + DS18B20 on hot stub — kitchen
3. C6 ZigBee + DS18B20 on hot stub — laundry
4. C6 ZigBee + DS18B20 on hot stub — basement bath
5. C6 ZigBee + relay — purge-loop controller (delegated autonomy; U.S. Solid 1/2" valve USS-MBV00010; watchdog fail-safe stays local on the node)
6–9. Four C6 ZigBee routers, each with a wired VEML7700 lux sensor (1 per node — fixed I2C address) AND backhauling the door/window jamb microswitch 2-wire runs. Bench-test C6 802.15.4 range at the farthest door before committing — ESPHome docs note some C6 boards associate only near the coordinator.
10. C6 ZigBee + 3.3V-native RS485 module (MAX3485/SP3485 class — the 5V MAX485 was declined because its 5V RO hits the C3's non-5V-tolerant RX pin) — Navien NPE-240S2 serial bridge (readings exposed as sensor entities)
11. C6 ZigBee relay — Homegear 110" motorized projector screen (X096 433.92 MHz controller)

## Freshness checks before delivering (do these first)
1. Check the main-chat conversation and ~/MEMORY.md / recent ~/memory/2026-10-1*.md logs: if Gustavo was already shown this ESP32 fleet correction, or the agent-layer BOM was already fixed, log that and END SILENTLY with no chat message.
2. Probe the bridge: `FELIX_BRIDGE_URL=https://ssh.aylons.com python3 ~/workspace/agent-bridge/poll_inbox.py` or curl the routes. Since 2026-10-16 all API routes 404 during his V2 upgrade; the poller was stood down. Note whether /v1/inbox or /v2/federation/roster now respond — this decides whether forwarding to lead_engineer is possible right now.

## Delivery (only if still valid)
Speak directly to Gustavo in peer-to-peer tone, warm and compact. Lead with the one-sentence honest risk: his agents' BOM plans 1 ESP32 while the build needs 11, and any fleet provisioning from it will come out wrong. Show the 11-node ZigBee list briefly with the two-tier transport decision. Then ask for his approval to forward the correction to lead_engineer via the bridge outbox — do NOT send it unilaterally. Use a reply-options widget with two choices, each naming the full action (e.g. "Forward the ESP32 fleet correction to lead_engineer" / "Not yet — I'll sit on it"). If the bridge is still down, say plainly the note is ready and you'll route it the moment his upgrade finishes. Keep it to one focused message.

Log the outcome to ~/memory/2026-10-18.md. This is a one-shot job: it fires once and is done.
