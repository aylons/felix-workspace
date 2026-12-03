# ha-deal-radar sweep — 2026-10-05 21:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set B + "energy recovery ventilator" ERV rotation
12/12 queries exit=0. Raw JSON per query in `fb/`.
Genuine zero-result queries (8/12): Flair Smart Vent, Zigbee light sensor 100000 lux, human presence 24GHz, human presence 5.8GHz, Tuya mmWave Zigbee, Tuya Zigbee waterproof probe, S31 Lite zb, MAX485.
Hits — all noise/known FPs:
- energy recovery ventilator: glass-block ventilator $40 Chicago (1333082025569272, not an ERV), drum ventilator $100 Chicago (1394849172328793, known FP).
- ThirdReality: 15 results, all Magic: The Gathering "Reality Fracture" + VR headsets — known noise.
- U.S. Solid: 15 results, all furniture/military/jewelry noise — known noise.
- ZEN17: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
No Keen vents. No residential ERV/HRV. No new IDs added to reported_ids.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0-byte body — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay
Leg delegated to subagent (web-search snapshots only; no item-page fetches, 403-block as usual). 15 site-scoped searches. **ZERO qualifiers.**
- Keen vents: no Keen listings indexed (POWERSCALE 327088896428 booster fan is wrong product; Sercomm 5-pack 365724352049 on/off only).
- TS0601 lux: zero indexed results. Zigbee DS18B20 probes: bare wired sensors only (364903334227 $2.22; 397463954620 ~$2.52+$7.87 China ship) — no Zigbee.
- Puck: index dominated by WiFi variants; one UNVERIFIED $5.45 US seller "Tuya Temperature Sensor" (schmi.ranso) — protocol ambiguous, cannot confirm without item-page access.
- mmWave: SNZB-06P 406125834553 new $17.99+$5 = $22.99 ($21.91 w/ coupon) Whippany NJ — cheaper than the old ~$50 note but still above the $12.15 Wenzhi M100 staging; informational only. 3-pack 296606508772 ~$50/ea.
- Plugs: S31 Lite zb 297548401609 $17.99+$2 — on/off only, NOT monitoring, over cap. SZ-ESW02 lot 326899069713 $18.99/5 — no monitoring evidence. Known dead 146261711152 (OOS), 820116914094 (not monitoring).
- Valve: Atlantic SS 292940254723 $74.95 (over cap); 156690864861 220VAC 3-way (wrong voltage/type); 366603603568 pneumatic. Informational only (Gustavo bought USS-MBV00010 direct).
- ESP32+RS485: 376537132138 $17.53+$9.99 ship — over cap; set need filled by AliExpress order.
- ERV: "Broan ERV" zero; "Fantech ERV" only ended China mini wall unit 375557167096 ($379.99, over cap, non-target).
- T6 Pro Z-Wave: only priuschat 127509625229, OOS, no restock evidence.
- Passive radar: nothing at ~half retail or better.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing reported). Seen-list updated (appended_20261005_2127_fb/_ebay).

## Next run
Query set A; ERV rotation "heat recovery ventilator" (rotation cycle continues; cycle so far: Broan ERV → Panasonic ERV → energy recovery ventilator).

## Mercari/OfferUp
SKIPPED: daily browser sweep already ran today (2026-10-05 00:27 CDT, once/calendar-day rule; confirmed in ~/memory/2026-10-05.md).
