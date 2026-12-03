# ha-deal-radar sweep — 2026-10-05 06:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set A + "RenewAire" ERV rotation
12/12 queries exit=0, no errors. Raw JSON per query in `fb/`.
Genuine zero-result queries (8/12): RenewAire, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya temp humidity Zigbee.
Hits, all rejected without qualifying:
- Ball valve query (15 hits): all noise — manual bronze/gate valves (Des Plaines $95 1-1/2" bronze, Elk Grove gate valves), trailer "ball" hitches, pipe fittings, angle stops, baseball glove, Subaru WRX, bike rack. No motorized valve at all.
- ESP32-C3 (1 hit): 3pc ESP32-C3 SuperMini $10 DeKalb (1057950963744796) — already checked/rejected 2026-09-29; not re-verified.
- Door/window sensor query (9 hits): cars (8) + Shelly DW2 $18 Milwaukee (1803540160821682, already rejected — WiFi) + "Smart Door/Window Sensors" $15 Tinley Park (1598024418459409, NEW ID, 9 boxes, brand/protocol unstated). REJECTED: Gustavo vetoed packaged Zigbee contact sensors 2026-10-04 (direction now mechanical jamb switches); protocol unverifiable anyway. Added to seen list as checked-and-rejected.
- ZEN17 (1 hit): Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
No Keen vents. No residential ERV. No detail-verification candidates remaining.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302, 0-byte body — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay (subagent, site-scoped web-search snapshots, read-only; item pages 403-blocked as usual)
**ZERO qualifiers.** Keen vents: zero true hits (expired lightsaber + generic "$35–$230" search page, no model/size confirmation). TS0601 lux: zero results. Zigbee probes: bare non-Zigbee cables only ($2.22–$2.52 China). Puck: WiFi sensors/TRVs/ended, nothing Zigbee at $4–7. mmWave: FP2 open-box $58+ (over budget, not a target), Meross WiFi, Nest — no true hits. Plugs: 4-pack 146261711152 still OOS (dead); Sercomm 365724352049 on/off-only; S40ZBTPB Lite $12.99 on/off-only; SZ-ESW02 no monitoring — nothing under $10 with verified W/A/V/kWh. Valve: Atlantic SS $74.95 over cap; 220VAC 3-way $31.45 wrong voltage/3-way. ESP32-C3+MAX485: no plain set under $5–8. ERV rotation "RenewAire": zero site results; China mini-ERV 375557167096 still ended Sep 18.
Watch: MSV00010 (272602802091) **no longer in search results** (ended/delisted — informational; Gustavo already bought USS-MBV00010 direct $41.35); coolo mmWave 204869049610 no live listing — stays lead, not reportable; Akamatis 397024377278 still delisted; SKOPOS 397219654094 unchanged (WiFi LD2450, not Zigbee). Thermostat-adjacent: 187754544771 (T6 Pro Z-Wave used $45.99 OBO, Miami Beach) OOS, 188 sold historically; priuschat 127509625229 no restock evidence (stale snapshots). No passive steals.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing reported). Seen-list updated (appended_20261005_0627* keys; new checked-and-rejected FB ID 1598024418459409).

## Next run
Query set B; ERV rotation "Fantech ERV".

## Mercari/OfferUp
SKIPPED: daily sweep already ran today (2026-10-05, once/calendar-day rule).
