# Run 2026-09-28 03:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set B)

Raw JSON per query in `fb/`.

Zero qualifying candidates:
- Broan ERV (0), Panasonic ERV (0), mmWave Zigbee (0), Zigbee DS18B20 probe (0): no results.
- heat recovery ventilator (3): FitRx heating pad $20 Bridgman MI; Honeywell 360 surround heater $20 Milwaukee; Heat Healer infrared sauna blanket $400 Wanatah IN — noise.
- Flair Smart Vent (2): Howeall WiFi register booster $76 Milwaukee — known FP (WiFi, not Keen); Friedrich WallMaster 8k BTU AC $350 Evanston — noise.
- Zigbee light sensor (16): motion/solar/LED lights, car O2 sensor, photocell — all noise, nothing Zigbee illuminance.
- Zigbee power monitoring plug (5): all computer monitors — noise.
- Zooz ZEN17 (4): ZEN16 $40 Cudahy WI — known (above $35.95 new retail); ZEN WALL ART $5 Wauconda — known FP; others noise.
- motorized ball valve NPT (2): BRASS BALL WATER VALVES $4 Palos Park IL — MANUAL valves, not motorized (noise); motorized bicycle sprocket kit $36 Salem WI — noise.
- ESP32-C3 (1): 3pc ESP32-C3 SuperMini $10 DeKalb IL — known near-miss (no MAX485, over $5–8 set target, 57 mi).
- Tuya temp humidity (13): wood clock, thermohygrometer pen, egg incubator, air purifiers, weather station lighthouse — all noise.

Verdict: no new qualifiers on FB; no new listing IDs worth detail-verification. Known FPs unchanged.

## eBay — delegated subagent, completed ~03:40 CDT (all-in = price + shipping; no tax)

**NEW QUALIFYING FINDS: none.** Raw findings in `ebay/ebay-findings.md`.
- Keen vent 4x10/4x12: nothing live, only generic booster-fan vents.
- TS0222/TS0601 0–100k lux: zero eBay results.
- Zigbee DS18B20 probe: only bare probes, no Zigbee head — rejected.
- TS0201/SNZB-02D puck: SNZB-02D ~$13+, SNZB-02P $12.99 — all over $4–7 target.
- SNZB-06P item 406125834553: $17.99 + $5.00 = $22.99 all-in (bulk $16.99/ea, coupon lands $22.09) — still over $22 cap; watch retired.
- Monitoring plugs: Sercomm 5-pack $32.99 ($6.60/unit) on/off-only, no monitoring — rejected; unbranded monitoring 4-pack $54.59 from Vietnam = $13.65/unit — over cap.
- Ball valve: MSV00010 watch (272602802091) price re-verification BLOCKED again (item-page fetch upstream timeout; item-ID search returned only an unrelated excavator part) — stays on watch at last-confirmed $38.68 / Best Offer live. Atlantic Valves SS NC $74.95 — over cap.
- ESP32-C3 + RS485 combo (eletechsup 376537132138): found, price still unverified — stays on watch.
- ERV: only RenewAire BR130 used $400 + $153.59 shipping — massively over cap.
- Dampers/zone/transformers/ZEN17: no ZEN17; transformers at retail; no damper/zone-board candidates.
- Akamatis 397024377278: item-ID search returned zero results — possibly delisted; SKOPOS 397219654094: specs confirmed (LD2450 + ESP32-C3, valid ESPHome path) but no price in crawls — both stay on watch.
- Caveat: all eBay prices from search-crawl snapshots (last-crawl timestamps in findings file); item-page fetches failing with upstream timeouts.

## AliExpress — delegated subagent, completed ~03:44 CDT

**NEW QUALIFYING FINDS: none.** Raw findings in `aliexpress/aliexpress-findings.md`.
- All 3 live AliExpress page fetches FAILED with upstream RECV_TIMEOUT (1005008235484533, 1005007877339487, 3256806645317623) — same fetch-tier failure as the 21:27 run. Recovery directive: continue_without_tool.
- Consequence: all watch items carry over last-verified values from the 2026-09-27 21:27 live re-check; nothing re-verified live; no watch-item price changes confirmed.
- TS0222 lux A (1005008235484533): "0-100000 LUX" title re-confirmed via Koenkk Z2M device-request issue #1320, but live fetch failed; 00:27-run seen note says DELISTED — treat as likely gone; retry fetch next run to settle.
- TS0222 lux B (1005007877339487): Z2M pairing precedent re-confirmed (external definition, likely built-in now); price + range still unverified — NOT reportable.
- DS18B20 probes (Gleco $7.22 / $9.54): no live re-check; Gleco "TUYA 2MQTT" title claim and both "NOT SUPPORT ZHA" disclaimers remain unverified changes.
- 3.3V SP3485 module 3256806645317623 ($1.88, 7 left): still cheapest verifiable 3.3V single-unit option; no cheaper buyable alternative (accia R411A01 MOQ 5; Electropeak $1.25 loses all-in on shipping).
- ESP32-C3 ($3.70 baseline), Tuya lux candidates, Tuya Zigbee plug ($9.41), TS0201 puck reference listings: no fresh signals; nothing reaching the qualifying bar.

## Run verdict

**No new qualifiers this run.** Seen list untouched. Watch list carried forward: MSV00010 (272602802091, $38.68/Best Offer), eletechsup combo (376537132138), SKOPOS (397219654094, price unverified), Akamatis (397024377278, possibly delisted), TS0222 A/B (1005008235484533 likely delisted / 1005007877339487 unverified), Gleco probes, SP3485 module ($1.88), Tuya plug ($9.41).
