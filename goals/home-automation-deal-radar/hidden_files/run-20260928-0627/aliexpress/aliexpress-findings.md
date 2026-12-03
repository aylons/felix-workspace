# AliExpress sweep — run 2026-09-28 06:27 CDT (goal goal_a1cf5515062a)

## Live-fetch status
- ALL aliexpress.us item-page fetches via browser.open FAILED with upstream RECV_TIMEOUT (same failure as the 2026-09-27 21:27 and 2026-09-28 03:27 runs — three runs in a row).
- Per sweep directive: recovery = continue_without_tool, no retry loop. All watch items carried at their last-verified values. **Nothing was live-verified this run; nothing reportable as a buyable find.**

## Watch items (carried over, unverifiable)
- **3.3V SP3485 RS485 module, item 3256806645317623** — $1.88, 7 left (last verified 2026-09-27 18:27). Matches Gustavo's 3.3V-native preference for the ESP32-C3 water-heater bridge; he explicitly declined 5V MAX485 modules. Watch only.
- **TS0222 lux candidate A 1005008235484533** (`_TZ3000_hy6ncvmw`, title claims "0-100000 LUX") — DELISTED (404) as of the 2026-09-28 00:27 run; treat as gone unless a fresh fetch shows it live. This run's web search re-confirmed the device-support request for this fingerprint (com.tuya.zigbee issue #1320 — range + HA-adjacent path evidence stands, but there is no buyable live listing).
- **TS0222 candidate B 1005007877339487** (`_TZ3000_do6txrcw`) — Z2M pairing precedent exists; range unconfirmed, price unverified.
- **Gleco Zigbee DS18B20 probe 3256812555746790 ($7.22) / 3256812609607586 ($9.54, 6 left)** — protocol-rejected (descriptions say "NOT SUPPORT ZHA"/gateway-required); re-check only if descriptions change.
- **Tuya Zigbee illuminance candidates 3256807897091013 ($7.79, "Z2MQTT Nonsupport! HomeAssistant (HA) Nonsupport!" — rejected) and 3256812346952783 ($10.29, range unstated)** — unchanged.
- **Tuya Zigbee US power-monitoring plug 3256807569576186** — $9.41 (under $10 cap; one of few remaining Zigbee variants). Watch.
- **TS0201 temp/humidity puck** — imall stale caches $7.19–$7.82; target $4–7. No buyable lead under target.
- **ESP32-C3 SuperMini baseline** — $3.70. AliExpress ESP32-C3 order already in Processing (2026-09-26); the Temu-cart 6-packs duplicate-purchase question is still open.

## Fresh sweep (web search, no live listings)
- Searched: TS0222 0–100k lux Zigbee; Zigbee DS18B20 probes; Tuya Zigbee US power-monitoring plugs; SP3485 3.3V + ESP32-C3 sets.
- Result: no NEW live AliExpress listings with verifiable prices surfaced. No candidate meets the "buyable qualifying find" bar (live-verifiable price + shipping + confirmed range/protocol path).
- Note: the SP3485 breakout search surfaced electropeak.com ($1.25) and accio bulk results — non-AliExpress channels, informational only, not sweep targets.

## Verdict
**No new qualifying finds. All items remain watch-only with carried-over values. Nothing was live-verifiable this run.**
