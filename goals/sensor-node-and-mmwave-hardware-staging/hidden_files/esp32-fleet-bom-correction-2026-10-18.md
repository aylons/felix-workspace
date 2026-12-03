# ESP32 fleet BOM correction — staged 2026-10-18 (Sunday cron run)

## Status
PENDING Gustavo's approval. Draft message for Gustavo is prepared (see run notes below).
NOT sent to lead_engineer. Bridge API routes still 404 (V2 upgrade in progress):
- GET /v1/inbox?unacked=1 → HTTP 404 (same since 2026-10-16)
- GET /v2/federation/roster → HTTP 404
- GET /v2/federation/capabilities → HTTP 404
- GET /v1/health → HTTP 200 (host/nginx up — upgrade work is server-side)
Forwarding to the bridge outbox is NOT possible until the API routes return.
Action when routes return: ask Gustavo's approval if not yet given, then POST the
correction to the bridge outbox (recipient: lead_engineer, architecture question
per the ~/AGENTS.md routing guide).

## Forward-ready payload (what goes to lead_engineer on approval)

---
Subject: ESP32 fleet BOM correction — provisioning target is 11 nodes, not 1

Your current BOM plans a SINGLE ESP32 (the Navien water-heater serial-bridge line).
Gustavo's decided build needs ELEVEN ESP32-class nodes. Please treat the 11-node
fleet below as the provisioning baseline for any ESPHome fleet provisioning,
IP planning, or enclosure/power staging — a 1-node plan will come out wrong.

### Tier 1 — ZigBee tier (ESP32-C6 AND ESP32-H2 as Zigbee routers via ESPHome native Zigbee component)
~$6.50/board in 5-packs for BOTH chips (C6: Aomoproing 5-pack $32.48 Newegg;
H2: Nextronics 5-pack $32.49 AliExpress, free US ship — parity found 2026-10-18).
Gustavo does node design himself. DECIDED 2026-10-18: HALF-AND-HALF — one 5-pack
of each chip, bench-tested head-to-head, losers returned; the 11th board (of the
winner) is bought after the test. Neither chip is the fallback; the test decides.

1–4. C6 + DS18B20 on hot stub — 2nd-floor bathroom, kitchen, laundry, basement bath
      (first node = time-to-hot baseline for the purge loop)
5.  C6 + relay — purge-loop controller (delegated autonomy; U.S. Solid 1/2" valve
      USS-MBV00010; watchdog fail-safe stays local on the node)
6–9. Four C6 routers, each with wired VEML7700 lux sensor (1 per node, fixed I2C
      address) AND backhauling the door/window jamb microswitch 2-wire runs.
      Bench-test C6 802.15.4 range at the farthest door before committing (ESPHome
      docs note some C6 boards associate only near the coordinator).
10. C6 + 3.3V-native RS485 module (MAX3485/SP3485 class — 5V MAX485 declined, its 5V
      RO would hit the C3's non-5V-tolerant RX pin) — Navien NPE-240S2 serial bridge
      (readings as sensor entities)
11. C6 + relay — Homegear 110" motorized projector screen (X096 433.92 MHz controller)

### Tier 2 — Wi-Fi/BLE tier (bandwidth jobs only; NOT spare provisioning targets)
19 ESP32-C3 boards (18 Temu, ETA Oct 27–30 + 1 arrived) — BLE arrival/departure
presence, Bluetooth proxy for the label printer, INMP441 voice-capture portals
(server-side wake word, Gustavo's DSP path). Wi-Fi reserved for bandwidth jobs
(voice/sound/video); the Deco mesh is already struggling, and 802.15.4's tiny
frames + 16 channels + true mesh suit small-frequent-transmission traffic.

Rationale: Deco mesh already struggling under contention; 2.4 GHz Wi-Fi degrades
with many small frequent transmitters — 802.15.4 fits the traffic pattern.
~11 C6 boards still to buy; the C3s are fully assigned, not spares.
---

## Draft message to Gustavo (pending main-agent presentation)

Morning, Gustavo. One thing worth your eyes before your agents touch provisioning:
their BOM plans a single ESP32 (the Navien bridge line), but your actual build needs
11 nodes. Any ESPHome fleet provisioning, IP planning, or enclosure/power staging
done from that BOM comes out wrong — this is the mismatch I flagged last week, and
it still needs correcting on their side.

The corrected fleet, all ZigBee — half ESP32-C6, half ESP32-H2 routers per your Sunday half-and-half call (parity found at $6.50/board; bench-test decides, losers returned):
1–4. Under-sink DS18B20 nodes (2nd-floor bath, kitchen, laundry, basement bath) —
time-to-hot baseline for the purge loop
5. Purge-loop controller (U.S. Solid valve, watchdog fail-safe local on the node)
6–9. Four lux + door/window jamb-switch routers (VEML7700 wired, one per node) —
bench-test C6 range at the farthest door before committing
10. Navien serial bridge (3.3V RS485 — the 5V MAX485 stayed declined)
11. Projector screen relay (X096 433 MHz)

Wi-Fi tier stays bandwidth-only: the 19 C3 boards do BLE presence, the label-printer
BT proxy, and INMP441 voice portals — none are spare provisioning targets.

Say the word and I'll forward this correction to lead_engineer via the bridge
outbox. I won't send it without your go. Heads-up: the bridge API routes are still
404 under his V2 upgrade (host itself is up), so the note is staged and I'll route
it the moment they're back.

Widget options:
- "Forward the ESP32 fleet correction to lead_engineer via the bridge outbox"
- "Not yet — sit on the ESP32 fleet correction"
