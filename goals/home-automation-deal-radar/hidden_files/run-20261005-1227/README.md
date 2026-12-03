# ha-deal-radar sweep — 2026-10-05 12:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set A + "heat recovery ventilator" ERV rotation
12/12 queries exit=0. Raw JSON per query in `fb/`.
Genuine zero-result queries (6/12): Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya temp humidity Zigbee.
Near-miss / rejected without detail verification:
- heat recovery ventilator: drum ventilator $100 Chicago (1394849172328793, not an ERV), sauna blanket $400 (noise), Honeywell 360 surround heater $20 (noise).
- Keen Home Smart Vent: "10x4 Register Booster Fan; Vent Fan Cover" $25 Beach Park (971152038667809) — booster fan, NOT a Zigbee smart vent. Rejected.
- Zooz ZEN17: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
- Ball valve: 3" Apollo 80 manual ball valve $500 Elk Grove (2160366424510445, wrong size/manual); "Lot of plumbing materials" $105 Joliet (1774084917133119, not a motorized valve). Rejected.
- ESP32-C3: "3pc ESP32-C3 super mini" $10 DeKalb IL (1057950963744796) — NEAR-MISS, not reportable: Gustavo already has an ESP32-C3 SuperMini on order (AliExpress $4.09, Processing); 3-pack = $3.33/unit is decent but the set need is filled, DeKalb is ~60 mi at the radius edge, and the missing half (3.3V-native MAX3485/SP3485 module) still isn't in this bundle. Not a steal.
- Zigbee door/window sensor: 1598024418459409 $15 Tinley Park — already in seen list (skip); Shelly Door/Window 2 x2 $18 Milwaukee (1803540160821682) — WiFi (not Zigbee), and Gustavo vetoed packaged contact sensors 2026-10-04 (mechanical DIY direction). Rest = car listings (keyword noise).
No Keen vents. No residential ERV/HRV. No new IDs added to seen list.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0-byte body — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay
Leg delegated to subagent (web-search snapshots only; item pages 403-blocked as usual). **ZERO qualifiers.** 13 site-scoped web-search queries via snapshots (no item-page fetches attempted; 403-block as usual).
Watch unchanged: SNZB-02D 295591711626 multi-pack $59.99 over $4-7 target; SNZB-06P 296606508772 ~$50/ea (superseded by Wenzhi M100 staging); Sercomm 5-pack 365724352049 on/off-only (no W/A/V/kWh); S40ZBTPB Lite $12.99-$14.99 on/off-only; dead lead 146261711152 (OOS, Sri Lanka); Atlantic SS valve $74.95 over $35 cap (informational — Gustavo bought USS-MBV00010 direct); ESP32+relay 376537132138 $17.53 over $8; Ventika 230V EU unit (wrong region/voltage); ThirdReality 820116914094 is a switch 4-pack, not the monitoring plug; Keen vents / TS0601 lux / TS0201 puck / ZY-M100-S / ZEN17 / Zigbee DS18B20 probes — zero qualifying listings.
NEW LEAD (not reported): Akamatis Metra v1 + Tekna AHT-20 (397268541121) — HLK-LD2410C + ESP32-C3 SuperMini Plus + AHT-20, hand-made US, ESPHome-class local HA path; no price visible in snapshot — kept as lead for a future price check.
No new IDs added to seen list.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing reported). Seen-list updated (appended_20261005_1227_fb/_ebay/_aliexpress).

## Next run
Query set B; ERV rotation "Broan ERV" (rotation cycle restarts).

## Mercari/OfferUp
SKIPPED: daily sweep already ran today (2026-10-05 00:27 CDT, once/calendar-day rule; confirmed in ~/memory/2026-10-05.md).
