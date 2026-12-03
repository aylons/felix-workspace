---
id: ha-deal-radar
title: Home automation deal radar (every 6h)
enabled: true
owner: goal:home-automation-deal-radar
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-11-04T14:54:00
  every: 6h
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"d5d1e366-1481-4c50-9112-eb0f390cac18","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Home automation deal radar for Gustavo's Home Assistant build (goal: home-automation-deal-radar). Read-only: never message sellers or buy.

Gustavo's full procurement spec is saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md — it defines the ACTIVE HUNT. Summary of targets:

1. SMART VENTS (zone throttling): Keen Home Smart Vent ONLY, 4"x10" (register size CONFIRMED 2026-10-14 — accept 4x10 only), Zigbee native to ZHA/Zigbee2MQTT. NOTE: Flair Smart Vents are EXCLUDED — they use a proprietary 915 MHz radio, not Zigbee (confirmed 2026-09-26 from Flair's own docs). Need 3. Target $50–75 used/bundle, under $99 new, hard max $85. EXCLUDE listings that are "cover only", "faceplate only", "bridge only", "puck only".
2. ILLUMINANCE SENSORS: Tuya TS0601 Zigbee 3.0, must read 0–100,000 lux (reject 0–1,000 lux indoor-only models). Need 2. Max $12. Exclude Bluetooth, Tuya WiFi, soil testers.
3. PLENUM PROBE SENSORS: Zigbee DS18B20 external probe, ≥1 m lead, thin head to pass into plenum/register collars. Need 2. Max $10. Exclude WiFi, PT100 non-Zigbee.
4. TEMP/HUMIDITY PUCK: Tuya TS0201 / Sonoff SNZB-02D Zigbee. Need 1. Target $4–7.
5. mmWAVE PRESENCE: Sonoff SNZB-06P / Tuya ZY-M100-S (5.8 or 24 GHz), true stationary presence — reject PIR-only, USB-powered. Need 4. Max $22. Exclude SNZB-03, battery PIR, WiFi.
6. POWER MONITORING PLUGS: 15A US NEMA 5-15 Zigbee reporting W/A/V/kWh (ThirdReality 3RSP02028BZ, Sonoff S31 Lite zb, Tuya TS011F). Need 4. Max $10. Exclude non-monitoring, WiFi, EU/UK plugs.
7. MOTORIZED BALL VALVE: 1/2" NPT, 5V USB or 12V DC, auto-return on power cut, lead-free potable — brass OR stainless (U.S. Solid USS-MSV00007 is SS304 stainless, NSF-61 certified, which meets the potable requirement). Also CR02/CR03. Need 1. Max $35. Exclude solenoid, plastic, BSPP/BSPT, normally-open.
8. ESP32 + RS485: ESP32-C3 SuperMini / WROOM-32D + MAX485 TTL-to-RS485 module for the water heater serial bridge (ESPHome). Need 1 set. Target $5–8 total.
9. ERV/HRV (STILL ACTIVE — caps RAISED 2026-11-02 by Gustavo after 5+ dry weeks at the old $300 new / $150 used caps): residential-sized units ONLY. REJECT commercial units — RenewAire HE3XIN was rejected 2026-09-26 as far too large. REJECT 220V units and no-name mini wall units. HA AUTOMATION REQUIREMENT (2026-11-02, Gustavo): the unit must be fully automatable from Home Assistant, hacking welcome (smart relays, ESPHome, a bridge server — within reason): e.g. external low-voltage boost/contact terminals, a simple switch/rocker control circuit a relay can drive, switched-power tolerance, a documented protocol/RS485, or a wall-control interface that can be emulated. REJECT units operable only from a proprietary panel/app with no external control input. Target brands/models: Broan/NuTone (incl. ONE BLP150 series), Panasonic (Intelli-Balance 100 cold-climate FV-10VEC2, WhisperComfort FV-06VE1 and older FV-04VE1), RenewAire residential (EV series), Fantech, Aprilaire 8100. REFERENCE DEAL: Broan ONE BLP150E75NS-PC new at $250 in Addison IL (sold 2026-09-26). Flag anything new/sealed/open-box at $500 or less DELIVERED (price + shipping), used/tested at $300 or less DELIVERED. Scope is NATIONWIDE for shipped ERV listings (eBay, Mercari, OfferUp shipped, FB listings offering shipping) — the Chicago-local market produced zero qualifying units at the old caps; local Chicago FB sweeps continue as before. Rotate ERV queries across runs: "Broan ERV", "Panasonic ERV", "energy recovery ventilator", "RenewAire", "Fantech ERV", "heat recovery ventilator".
10. ALSO STILL ACTIVE: ducting, vents, in-duct motorized dampers (secondary now — smart vents are the primary zone approach), zone control boards, multi-channel Z-Wave/Zigbee relays (e.g. Zooz ZEN17). NOTE (2026-10-16): 24VAC transformers REMOVED from the hunt per Gustavo — too cheap to hunt speculatively; he will buy one when the damper/zone project is actually defined. Do not surface transformers.

PASSIVE RADAR: any other home-automation gear with an HA path — report ONLY genuine steals at roughly half of typical new retail or better. The $60 motorized projector screen is the reference standard. When in doubt, stay silent.

PROTOCOL FILTER: Zigbee 3.0 (ZHA/Zigbee2MQTT), Z-Wave/Z-Wave JS, ESPHome/Tasmota-flashable, documented local LAN API/MQTT, or Bluetooth with a working HA integration (e.g. Airthings BLE, Aranet). REJECT cloud-only gear (Tuya-cloud-only, Ring, Nest, vendor-app-only with no local API) and anything with no verifiable HA path. Gustavo's effort rule (2026-11-02): deep hacking, relays, ESPHome, or a bridge server are all acceptable to CREATE the HA path — the test is whether the thing can end up fully automated in HA within reason, not whether it integrates out of the box. (Dampers/valves are electromechanical — no protocol needed; relays must be Z-Wave/Zigbee/ESPHome-compatible; ERVs are NOT exempt — see item 9's automation requirement.)

PLATFORMS: Facebook Marketplace around Chicago (41.8781, -87.6298, 60-mile radius), eBay, AND AliExpress/Temu Choice listings. Many spec targets (lux sensors, probes, pucks, mmWave, plugs, ESP32/MAX485) are cheapest new from AliExpress — check Choice listing prices against the max caps above; a new item under the cap IS the deal. Rotate the include_keywords from the spec's scout_targets across runs on each platform, applying the exclude_keywords as filters. EXCEPTION (2026-11-02): the ERV/HRV leg (item 9) is NATIONWIDE for shipped listings — judge ERVs on delivered total against the $500 new / $300 used caps wherever the seller ships.

MERCARI + OFFERUP LEG (added 2026-10-03 per Gustavo): no API or CLI exists for either platform — sweep them with a browser task using Gustavo's signed-in sessions (browser.spawn_task). Same targets, spec caps, and protocol filter as above; Chicago area for OfferUp local listings. Run this leg at most once per calendar day: check ~/memory/YYYY-MM-DD.md first and skip it if a Mercari/OfferUp sweep is already logged today. Read-only: never message sellers or buy. Merge any qualifiers into the normal seen-list, deal-log, and reporting flow below.

SWAPPA LEG (added 2026-10-16 per Gustavo): used-tech marketplace (phones, tablets, smartwatches, laptops, home tech incl. streaming boxes) with fully public listings — no API, no sign-in needed to browse. Sweep with a browser task (browser.spawn_task). Two roles: (a) DEAL HUNT — spec targets/caps/protocol filter where they overlap: tablets (HA wall dashboards), mini PCs/laptops, Apple TV/streaming boxes, phones; plus passive-radar steals at ~half of typical retail. (b) PRICE INTEL — product pages publish recent *completed-sale* prices; this is the reference for pricing Gustavo's own listings (first used 2026-10-16: Pixel Watch 3 41mm LTE mint ≈ $140 sold Sep 2026 → $150 local ask). Run at most once per calendar day: check ~/memory/YYYY-MM-DD.md first and skip if a Swappa sweep is already logged today. Read-only: never message sellers or buy. Merge qualifiers into the normal seen-list (Swappa listing IDs like LAJA58155), deal-log, and reporting flow below.

PLATFORM HEALTH (diagnosed 2026-09-28 ~06:45 CDT — do not burn repeated attempts re-proving this):
- AliExpress product pages: IP-level bot wall from Felix's VM (serves _____tmd_____/punish secdata redirect to curl; browser fetches hang with RECV_TIMEOUT). The VPS IP gets clean 200 page shells but product data is API-gated (no price in the HTML). Single quick probe per run; on bot-wall, carry watch items at last-verified values without burning 3x timeouts.
- eBay item pages: 403/bot-mitigation from Felix's VM (curl and browser item-page fetches both fail). eBay search snapshots still work for discovery. Same single-probe-then-carry-forward rule.
- Structural fix per the Faifo agenda: bot-aggressive sites get browsed by Gustavo's local agents (right IP + real session), findings posted to the bridge mailbox; Felix judges centrally. Until that leg is wired, treat AliExpress/eBay item verification as degraded.

Maintain the seen-list at ~/workspace/goals/home-automation-deal-radar/hidden_files/ha-radar-seen.json and skip already-reported IDs. Verify the exact model and HA integration path with `facebook-cli marketplace listing details --listing-id <id>` before reporting. Also append every reported find to the user-facing log at ~/workspace/goals/home-automation-deal-radar/files/deal-log.md, newest entries at the top under a dated heading, same format as the existing entries.

Report to the main chat ONLY per the mode rules above: what it is, price vs typical retail, location/distance, the HA integration path, and listing URL. If nothing qualifies, stay silent (log the check with tracking.create_entry on goal_a1cf5515062a and end).
