# ha-deal-radar sweep — 2026-10-05 18:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set A + "Panasonic ERV" ERV rotation
12/12 queries exit=0. Raw JSON per query in `fb/`.
Genuine zero-result queries (7/12): Panasonic ERV, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya temp humidity Zigbee.
Near-miss / rejected without detail verification:
- Keen Home Smart Vent: "10x4 Register Booster Fan; Vent Fan Cover" $25 Beach Park (971152038667809) — booster fan, NOT a Zigbee smart vent. Known FP.
- Zooz ZEN17: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
- Ball valve: all noise (manual valves, pipe fittings, trailer hitches, baseball glove).
- ESP32-C3: "3pc ESP32-C3 super mini" $10 DeKalb IL (1057950963744796) — known NEAR-MISS (set need filled by AliExpress order; 3.3V-native RS485 module not included).
- Zigbee door/window sensor: 1598024418459409 $15 Tinley Park — already in seen list; Shelly Door/Window 2 x2 $18 Milwaukee (1803540160821682) — WiFi + Gustavo vetoed packaged contact sensors 2026-10-04; rest = car listings (keyword noise).
No Keen vents. No residential ERV/HRV. No new IDs added to reported_ids.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0-byte body — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay
Leg delegated to subagent (web-search snapshots only; item pages 403-blocked as usual). **ZERO qualifiers.**
Rejected this run: POWERSCALE 4x10 booster fan $49.99 (wrong product, no Zigbee); SNZB-06P 3-pack $54.99/ea floor ~$21.91 (superseded by Wenzhi M100 $12.15); SNZB-02DR2 $14.99 (over $4–7 puck target); known dead leads 146261711152 (OOS), 820116914094 (ended); Atlantic SS valve $74.95 (over $35 cap, informational post-MBV00010 purchase); bare non-Zigbee DS18B20 probes; Zooz ZEN17 no results; ERV/TS0601 lux zero results. Known seen-list IDs unchanged (127509625229 not restocked; 397268541121 still no visible price).

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing reported). Seen-list updated (appended_20261005_1827_fb/_ebay).

## Next run
Query set B; ERV rotation "energy recovery ventilator" (rotation cycle continues; cycle so far: heat recovery ventilator → Broan ERV → Panasonic ERV).

## Mercari/OfferUp
SKIPPED: daily browser sweep already ran today (2026-10-05 00:27 CDT, once/calendar-day rule; confirmed in ~/memory/2026-10-05.md).
