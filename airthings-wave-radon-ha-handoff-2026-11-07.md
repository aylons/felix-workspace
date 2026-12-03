# Airthings Wave Radon — Home Assistant integration handoff
Date: 2026-11-07 · Owner on site: Gustavo · Device bought 2026-11-05 for $60, sealed box

## Device
- Airthings Wave Radon (BLE only, no Wi-Fi). Sensors: radon (1-day + long-term avg), temperature, humidity, battery.
- No CO2 / VOC / pressure on this model — do not expect those entities.
- Serial: 10 digits on back under magnetic backplate (HA BLE integration uses last 6). Gustavo to supply photo/value after unboxing.
- Power: 2x AA alkaline (non-rechargeable). Battery life 12–18 months.

## Gustavo's part (physical, ~5 min, must be done first)
1. Airthings app (Android): create/log in, Bluetooth ON, Location permission ON (Android requires it for BLE).
2. Pull battery tab, add device in app, stay within 2–5 m.
3. Run firmware update if prompted — HA docs require up-to-date firmware before adding to HA.
4. If app offers SmartLink / hub linking: choose "I prefer to connect with Bluetooth". No Airthings hub in this house. SmartLink mode turns Bluetooth off except briefly on wave, and HA cannot read it.
5. Placement (already decided 2026-11-05): main basement room only — NOT laundry, bathroom, sump corner, or by stairs. Chest/breathing height on shelf/wall, >=1 m from windows/doors/vents. Then do not move it.

## Integration route — CHOSEN: local, no cloud
Use Home Assistant core **Airthings BLE** integration (NOT the cloud "Airthings" integration — that one needs an Airthings hub/app sync + API ID/secret and is the wrong path here).

Prerequisites to verify on the HA side:
- Bluetooth integration enabled and working in HA.
- Device within BLE range of the HA host's Bluetooth adapter OR of an ESPHome Bluetooth proxy **that supports active connections** (passive proxy is not enough — Airthings must be polled).
- Basement is the likely problem: if the HA host is not in/near the basement, stage one ESP32 in the basement as an ESPHome bluetooth_proxy with active: true. Available hardware: ESP32-S3 2-pack delivered 2026-11-06; ESP32-C3 fleet already designated for BLE proxy tier. Pick ONE board, name it for the basement.
- Choose ONE polling path only: (a) HA Airthings BLE via BT proxy [preferred], or (b) ESPHome airthings_wave_plus direct on the ESP32. Do not run both against the same Wave — competing active BLE connections cause dropouts.

Steps (whoever holds HA admin / token):
1. HA: Settings > Devices & services — device should auto-discover once Bluetooth/proxy sees it. Otherwise Add Integration > Airthings BLE, select device by model + serial.
2. Confirm entities appear: radon 1-day, radon long-term, temperature (°C), humidity, battery.
3. Name/area: device "Airthings Wave Radon", area Basement.
4. Verify over 1 hour: entities update (not stuck at unknown/unavailable), RSSI/proxy source sane, radon entity may stay `unknown` at first startup until first valid average — that is expected, not a failure.

## Known blockers (2026-11-07)
- RESOLVED later 2026-11-07: Gustavo issued a long-lived HA token (stored only at ~/.config/felix-ha/token); Felix verified HA API live (HA 2026.10.4, "Home", America/Chicago). No VPS-agent handoff needed for the HA-side steps.
- Gustavo paired the Wave to his phone in the Airthings app (2026-11-07).
- Live check 2026-11-07 ~11:40 CT: HA has exactly ONE Bluetooth adapter — the Raspberry Pi host's onboard bcm43438-bt (E4:5F:01:C1:99:A7), loaded — and NO ESPHome config entries / Bluetooth proxies registered. Initiating an Airthings BLE config flow returned abort `no_devices_found`: the pantry Pi Bluetooth does not currently see the Wave where it sits.
- Retry series 2026-11-07 19:06–19:08 (Gustavo waving/syncing): 5x `no_devices_found`, then abort reason flipped to `unknown`.
- DIAGNOSIS 2026-11-07 ~19:12 from HA core logs (`/api/hassio/core/logs`): the flow DID discover the Wave — BLE MAC 84:72:93:A9:77:00 — auto-connected, and disconnected mid-GATT-read while reading the model-number characteristic: `airthings_ble.parser.DisconnectedError: Disconnected from 84:72:93:A9:77:00`, logged by the config flow as "Unknown error occurred" (= the `unknown` abort). Conclusion: advertisements reach the pantry Pi; the ACTIVE connection is unstable/preempted. Suspects in order: (1) phone app holding the single BLE connection while syncing/open, (2) marginal signal through floor/walls.
- Clean test DONE 2026-11-07 20:47–20:48: Gustavo closed the Airthings app, Felix retried 3x — all abort `unknown`, HA log at 20:48:17 shows the identical DisconnectedError from 84:72:93:A9:77:00. Phone contention RULED OUT. Verdict: active-connection/signal margin from the pantry Pi (its bcm43438 onboard BT is weak and shared with Wi-Fi).
- Agreed next path: (optional sanity step) bring the Wave within a few feet of the pantry Pi once and add the integration there — proves device+integration healthy, integration persists afterward; then (main step) flash an ESP32-S3/C3 as an ESPHome Bluetooth proxy with active connections, place it in the basement near the Wave, adopt it in HA — HA's Bluetooth manager will route the Airthings connection via the best source automatically, no re-pairing needed.

## Basement proxy staging checklist (prepared 2026-11-07, ready when Gustavo picks the board)
- Board choice: ESP32-S3 from the 2026-11-06 Temu 2-pack preferred (more headroom for active BLE + Wi-Fi coexistence); an ESP32-C3 works as fallback. ONE board only.
- Flash route (no ESPHome add-on needed): ESPHome Projects ready-made "Bluetooth Proxy" firmware, Generic ESP32-S3 build, via Chrome WebSerial installer (desktop Chrome + USB-C cable); provision Wi-Fi via Improv when prompted. Ensure the build/profile used supports ACTIVE connections (the standard Bluetooth Proxy firmware does).
- Placement: basement main room, within ~2–3 m of the Wave's final spot, USB power brick, not inside a metal enclosure/cabinet.
- Adoption: HA should auto-discover the new ESPHome node (Settings > Devices & services > Discovered) — Felix can complete/verify via API once it appears: proxy shows as a Bluetooth source, then re-run the Airthings BLE flow.
- Acceptance: Airthings entry created; radon/temp/humidity/battery entities populate and update twice over ~15 min; device connection routes via the basement proxy (not the pantry Pi); then the Wave stays unmoved for its 30-day radon ramp.
- Fallback agreed by Gustavo 2026-11-07: if the pantry path cannot see it, stage a BLE proxy in the basement (ESP32-S3 from the 2026-11-06 delivery, or a C3) with active connections, then re-run Airthings BLE discovery.

## Acceptance / reporting back
Report: integration used (Airthings BLE), proxy board + location if staged, entity IDs created, first temperature/humidity values, radon state (value or expected-unknown), and update check after ~1 h.
Do NOT build mitigation automations yet.

## RESULT — INTEGRATED 2026-11-07 23:46 CT
- Sanity step done: Gustavo brought the Wave to the pantry. First attempt at close range still aborted `unknown` once (23:45:31), second attempt (23:45:57) presented the device form: "Airthings Wave Radon (2950138701)", address 84:72:93:A9:77:00 — submitting the address created the entry at 23:46:14. Entry ID 01M6WV2VQK8GDXPTRSECDT3AFT, state loaded. Device: Airthings AS, Wave Radon, HW REV A; area set to Basement via device registry.
- Entities verified live ~23:47: sensor.airthings_wave2_138701_battery 100%, humidity 55.0%, temperature 18.79 °C, radon_1_day_average 17 Bq/m³ (level good), radon_longterm_average 17 Bq/m³ (level good), illuminance 2%, plus radon level entities. Values are preliminary — device just started, and the 30-day ramp applies in the final basement placement.
- Conclusion: device + integration healthy; all basement failures were connection margin from the pantry Pi. Only remaining work: the basement ESP32 Bluetooth proxy so polling survives in the final spot.

## Calibration + thresholds (context, not tasks for now)
- Temp/humidity accurate immediately; radon needs ~30 days in one spot — long-term average is not actionable until the 30-day ramp finishes (Airthings manual).
- Gustavo's stance: no sub-slab fan system. Later automation concept only: sealing + spot exhaust ventilation run to shave peaks, judged on the long-term average, not peaks.
- Reference levels: EPA action 4.0 pCi/L = 148 Bq/m³; HA may show Bq/m³. Note the unit on the entity before any threshold work.
