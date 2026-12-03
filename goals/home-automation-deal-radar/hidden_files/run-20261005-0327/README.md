# ha-deal-radar sweep — 2026-10-05 03:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set B + "energy recovery ventilator" ERV rotation
12/12 queries exit=0, no errors. Raw JSON per query in `fb/`.
Genuine zero-result queries (7/12): Flair Smart Vent, Zigbee light sensor 100000 lux, human presence 24GHz, human presence 5.8GHz, Tuya mmWave Zigbee, Tuya Zigbee waterproof probe, S31 Lite zb, MAX485.
Keyword noise only (rejected without detail verification — clearly not target products):
- energy recovery ventilator (2 hits): "24 X 16 Energy Smart Glass Block Ventilator" $40 Chicago (1333082025569272, glass-block window vent), "Drum ventilator" $100 Chicago (1394849172328793, shop drum fan). Not ERVs.
- ThirdReality (15 hits): MTG "Reality Fracture" cards + VR headsets (PICO 4, Odyssey, Gear VR, Tamagotchi "virtual reality pet") — no smart plugs.
- U.S. Solid (15 hits): "U.S. military / solid wood" noise (militaria, solid-wood furniture, costumes) — no valves.
- ZEN17 (1 hit): Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — known noise.
No Keen vents. No residential ERV. No new IDs added to seen list (pure noise).

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 200 line but 0-byte body on re-fetch — bot wall confirmed. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay
(pending subagent leg)

## eBay
Leg done (subagent, 8 site-scoped web-search queries + live "smart vents" search snapshot; item pages 403-blocked as usual): **ZERO qualifiers**.
- Keen vents: 3 live listings, none qualifies — best unit price *"KEEN Home Smart Vent 4x12 (1)"* $75 BIN + $56.64 delivery = ~$131.64 all-in (flipping4jesus, US), over $85 hard max; 4x12+trim kit $89.99 OBO + $49.95; SV01 6x12 wrong size $99.70 + $73.42. Flair excluded (915 MHz).
- TS0601 lux: zero listings. Zigbee DS18B20 probes: bare non-Zigbee cables only. Puck: SONOFF official listing (295591711626) no price in index (~$10+ typical, not a qualifier). mmWave: SNZB-06P $17.99 Whippany NJ noted, superseded by Wenzhi M100 plan — not reported. Plugs: ThirdReality hits were switches (no monitoring); S31 Lite WiFi excluded; S31 Lite zb $17.99+$2 over $10 cap. ESP32-C3+RS485 combo $17.53+$9.99 Guangzhou over $5-8. Valve (watch-only): Atlantic Valves SS auto-return $74.95 over $35 cap. ERV: Broan-NuTone ERVS100S $765.28 retail, HVACMART $1,075-2,357; China mini-ERV ended.
Watch: MSV00010 (272602802091) unverifiable again — carried $38.68/BO; coolo mmWave (204869049610) still live $16.99 BIN, 0 sold, lead only; plug 4-pack (146261711152) CONFIRMED STILL DEAD $54.75; Akamatis (397024377278) stays delisted; T6 alt (187754544771) live, no price; priuschat (127509625229) still OOS $36.99, no restock; China mini-ERV (375557167096) confirmed ended Sep 18.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body. No deal-log entries (nothing reported). No seen-list additions (pure noise on FB; eBay non-qualifiers already known).

## Next run
Query set A; ERV rotation "RenewAire".

## Mercari/OfferUp
SKIPPED: daily sweep already ran today (2026-10-05, once/calendar-day rule).

## Next run
Query set A; ERV rotation "RenewAire".
