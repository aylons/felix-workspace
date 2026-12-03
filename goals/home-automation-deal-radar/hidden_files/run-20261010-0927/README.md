# Run 2026-10-10 09:27 CDT — ha-deal-radar sweep summary

**Result: ZERO qualifiers. Nothing reported to Gustavo; deal log untouched.**

## FB Marketplace (41.8781,-87.6298, 60 mi) — set A + "Panasonic ERV" rotation
13 queries, all exit=0. Raw JSON per query in `../fb-20261010-0927/`. Sweep script: `fb-sweep-20261010-0927.sh` (hidden_files).

Genuine zero-result legs (empty `data[]`): Panasonic ERV, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, Tuya mmWave 24GHz, Zigbee DS18B20 probe,
Tuya temp/humidity Zigbee.

All hits rejected without detail verification:
- esp32 query: 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796, already rejected).
- zen17 query: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359, keyword noise).
- door query: Tinley Park $15 sensors (1598024418459409, seen/vetoed); 6 car-noise listings (all already in seen list).
- plugs query: BMW X5 $38,372 Mundelein (1253275046993106, keyword noise, already seen).
- xfmr query: 5x HVAC-service spam (Cicero/Gary/Carol Stream/Berwyn) — 4 already seen, 1 NEW ID 951220417854643 added to seen list (not a transformer).
- valve query: NIBCO 1-1/2" manual bronze $95 Des Plaines (1993700634670903, non-motorized); GHM pneumatic solenoid $10 Oak Lawn (2312809432815095, solenoid excluded); check-valve box $15 Aurora (1457132876271953, not motorized); WATTS Leak Defense $1,200 Villa Park (852795307826940, known FP).
- 1 new ID total (951220417854643, noise).

## eBay — web-search index; zero item-page fetches per bot-block rule
14 queries. No qualifiers.
- Keen: no genuine listings (ZEN-01 plates, TRVs, bath fans).
- TS0601 lux: no lux sensors (Hue outdoor used $40+ship Aurora CO; SNZB-06P 3-pack known).
- SNZB-06P/ZY-M100: same known 406125834553 single ($17.99/$16.91+$5 — singles path RETIRED) and 296606508772 3-pack ($54.99, reported); no ZY-M100; Aqara FP2 open-box $58 over cap (not a spec target).
- Plugs: 146261711152 still OutOfStock ("Last one" variant unbuyable); Sercomm on/off-only; S40 Lite 15A non-monitoring; no ThirdReality.
- Probes: bare DS18B20 cables only (364903334227 $2.22 known; 397463954620 EUR2.24+$7.84).
- Puck: SNZB-02D official $59.99 multi-pack only; SNZB-02DR2 — nothing in $4-7.
- ZEN17: genuinely empty (truck panels, RF relays, relay tester).
- ESP32/MAX485: eletechsup 376537132138 $17.53+$9.99 InStock — over $5-8 cap.
- Broan-ERV rotation: bath/exhaust fans, motor parts; unbranded mini-ERV 375557167096 ENDED Sep 18 (known).
- Watch: MSV00010 (272602802091) not surfaced in index (~54th consecutive unverifiable run) — carried $38.68/Best Offer informational; coolo 204869049610 absent — lead carried, not reportable; Atlantic SS 292940254723 live $74.95 free ship (over $35 cap, informational).
- Next eBay rotation: energy recovery ventilator.

## AliExpress — single probe
curl item 3256807569576186 → 302 0-byte bot wall (same as 10-07/10-08/10-09/10-10). Watch carried at last-verified values: plug $9.41; SP3485 $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## Mercari/OfferUp leg
Skipped — swept today 00:27 CDT (once-per-day rule).

Next FB run: set B; ERV rotation "energy recovery ventilator".
