# Run 2026-09-27 18:27 CDT — sweep summary (full: FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 rotated queries

Raw JSON per query in `fb/`. Rotated this run: RenewAire, Fantech ERV, energy recovery ventilator, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, ThirdReality smart plug, Zigbee temperature probe, Z-Wave multi relay, motorized ball valve NPT, in-duct motorized damper.

Zero qualifying candidates. Results:
- RenewAire (1): shoe listing — keyword noise.
- Fantech ERV (0), in-duct damper (0), Tuya lux (0), SNZB-06P (0): no results.
- energy recovery ventilator (2): glass-block window ventilator $40; Panasonic WhisperChoice bath fan $180 — not ERVs.
- Keen Home Smart Vent (1): Howeall WiFi register booster $76 Milwaukee — known FP (WiFi, not Keen).
- ThirdReality smart plug (9): all WiFi plugs (Kasa, Geekbes, Geeni, Amazon) or Bath & Body Works wallflowers — FAIL vs Zigbee/energy-monitoring spec. One new generic "Smart plugs" $10 Antioch IL (id 1945369140182193): details checked, "Brand new smart plugs. 5☆ seller" — no brand/model/protocol, no monitoring claim → rejected (same pattern as Mundelein 4-pack).
- Zigbee temperature probe (2): meat probes for grills/microwaves — noise.
- Z-Wave multi relay (1): Zooz ZEN16 800LR $40 Cudahy WI — known FP (over new retail $35.95).
- motorized ball valve NPT (1): manual brass valves $4 Palos Park — not motorized.

## eBay — delegated subagent, completed ~18:31 CDT (all-in = price + shipping; no tax for Gustavo)

**NEW QUALIFYING:** none. Raw findings in `ebay/ebay-findings.md`.
- Keen vents: POWERSCALE 4x10 booster fan $56.06 (item 327088896428) — not Keen, no Zigbee → FAIL. Keen 4x10 new $99.87 still over $85 hard max.
- ERV/HRV: RenewAire BR130 used $553.59 all-in (over $150 used cap); no Fantech listings.
- SNZB-06P: item 406125834553 still over cap ($22.99; $22.09 w/ coupon); no new under-cap listings.
- Zigbee plugs: Sercomm 5-pack $32.99 — no energy monitoring → FAIL; nothing else verifiable under $10.
- Ball valve: MSV00010 watch-list re-check (item 272602802091) BLOCKED this run (item page upstream 500) — stays on watch list.
- ESP32+RS485: no qualifying combo. ZEN17: no results. Passive radar: nothing.
- Seen list untouched.

## AliExpress — subagent web-search leg + live-browser read-only re-check, completed ~18:35 CDT

Read-only re-check of all 9 item pages (no sign-in, no cart, no purchase; no CAPTCHA encountered). All prices USD, cheapest shipping = "Free over $10.00".

| Item | Price | Ship to US | Stock | Verdict |
|---|---|---|---|---|
| 3256807897091013 (Tuya lux) | $7.79 | free >$10 | 959 | RANGE-NOT-STATED (no 0–100k lux); "1Pcs(need gateway)" → GATEWAY-REQUIRED |
| 3256812346952783 (Tuya lux) | $10.29 ($8.76 ≥10pc) | free >$10 | 998 | RANGE-NOT-STATED; "Need to be used with zigbee gateway" → GATEWAY-REQUIRED |
| 3256812555746790 (Zigbee probe) | $4.06/$8.84 by variant | free >$10 | 39 | GATEWAY-REQUIRED + "NOT SUPOORT ZHA" — protocol-rejected |
| 3256812609607586 (Zigbee probe) | $9.54 | free >$10 | 6 left | PRICE-UNCHANGED, LOW-STOCK; "Requires Tuya Zigbee Gateway. NOT support ZHA or Zigbee2MQTT" |
| 3256808071939310 (MAX485) | $1.22 | free >$10 | 5 left | PRICE-UNCHANGED, LOW-STOCK; 5V-supply (not 3.3V-native); over $1.50 gate |
| 3256806645317623 (3.3V SP3485) | $1.88 ($1.79 ≥3, $1.69 ≥5) | free >$10 | 7 left | PRICE-UNCHANGED, LOW-STOCK |
| 3256809666554523 (Tuya Zigbee US plug) | $9.41 ($9.14 ≥10pc) | free >$10 | 8 left (was 9) | STOCK-DROP-9→8, PRICE-UNCHANGED; WiFi variant $8.39 |
| 3256807754944428 (ESP32-C3 SuperMini) | $3.70 (C3 variant confirmed) | free >$10 | 148 | VARIANT-CONFIRMED, PRICE-UNCHANGED; page defaults to $1.61 cable variant |
| 3256812499653542 (SNZB-06P) | $14.90 single (4-pack variant $55.09 = ~$13.77/pc) | Express $48.91 only shown | 998 | BULK-TIER-VISIBLE (4-pack variant) + 3% off 2+ pcs + $1/30 promo. NOTE: browser saw only Express $48.91 shipping — earlier 09:27 run verified singles ship standard $1.99; display may depend on selected variant. Already-reported item; not re-reported. |

Fresh web searches (no sign-in): no buyable 0–100k lux TS0222 listing (only the dead 1005008235484533 via a Z2M device-request); no qualifying new Zigbee DS18B20 probe (bare 1-Wire probes / Alibaba MOQ / one eBay Shenzhen probe +$7.96 ship).

**AliExpress verdict: no genuine price drops, no new qualifiers. Seen list untouched.**
