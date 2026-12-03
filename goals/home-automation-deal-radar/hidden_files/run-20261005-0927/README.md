# ha-deal-radar sweep — 2026-10-05 09:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set B + "Fantech ERV" ERV rotation
12/12 queries exit=0. Raw JSON per query in `fb/`.
Genuine zero-result queries (9/12): Fantech ERV, Flair Smart Vent, Zigbee light sensor 100000 lux, human presence 24GHz, human presence 5.8GHz, Tuya mmWave Zigbee, Tuya Zigbee waterproof probe, S31 Lite zb, MAX485.
Keyword noise only (rejected without detail verification — clearly not target products):
- ThirdReality (15 hits): MTG "Reality Fracture" cards + VR headsets (PICO 4, Odyssey, Gear VR, Tamagotchi "virtual reality pet") — no smart plugs.
- U.S. Solid (15 hits): "U.S. military / solid wood" noise (militaria, solid-wood furniture, postage stamp booklets, jewelry) — no valves.
- ZEN17 (1 hit): Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
No Keen vents. No residential ERV. No new IDs added to seen list (pure noise).

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0-byte body — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay (subagent, 14 site-scoped web-search queries + 5 watch re-checks; item pages 403-blocked as usual)
**ZERO qualifiers.** Keen vents: no genuine listings (POWERSCALE booster $49.99 known FP). TS0601 lux: zero. Zigbee DS18B20 probes: bare cables only. Puck: SNZB-02D cheapest $15/unit (2-pack $29.99), SNZB-02P $12.99 — all over $4-7 cap. mmWave: SNZB-06P $17.99+$5=$22.91 all-in (over ~$12 steal bar; plan superseded by Wenzhi M100); ZY-M100-S zero results. Plugs: nothing under $10 with verified W/A/V/kWh. Valve: Atlantic SS $74.95 over cap. ESP32+MAX485: $17.53 relay module, over $8. ERV rotation "Fantech ERV": only ended China 220V mini-ERV. Passive: no steals (Insteon lot rejected — dead platform).
Watch: plug 4-pack 146261711152 CONFIRMED STILL DEAD ($54.75, OOS, Sri Lanka); Akamatis still delisted; coolo 204869049610 no live listing (lead-only); priuschat T6 127509625229 no restock evidence (stale crawls); MSV00010 (272602802091) ended/delisted — informational, Gustavo bought USS-MBV00010 direct $41.35.
No new IDs added to seen list by this leg.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing reported). Seen-list updated (appended_20261005_0927, appended_20261005_0927_ebay).

## Next run
Query set A; ERV rotation "heat recovery ventilator".

## Mercari/OfferUp
SKIPPED: daily sweep already ran today (2026-10-05, once/calendar-day rule; confirmed in ~/memory/2026-10-05.md 00:27 run).
