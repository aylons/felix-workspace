# Run 2026-10-10 12:27 CDT — ha-deal-radar sweep summary

**Result: ZERO qualifiers. Nothing reported to Gustavo; deal log untouched.**

## FB Marketplace (41.8781,-87.6298, 60 mi) — set B + "energy recovery ventilator" rotation
13 queries, all exit=0. Raw JSON per query in `../fb-20261010-1227/`. Sweep script: `fb-sweep-20261010-1227.sh` (hidden_files).

Genuine zero-result legs (empty `data[]`): probes, puck, SNZB-06P, keen,
mmwave, plugs, lux.

All hits rejected without detail verification:
- erv query: drum ventilator $100 Chicago (1394849172328793, seen); car ventilator $10 DeKalb (1043455802065476, seen).
- esp32 query: 2pc soldered ESP32-C3 $10 DeKalb (1057950963744796, already rejected).
- zen17 query: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359, keyword noise, seen).
- door query: Tinley Park $15 sensors (1598024418459409, seen/vetoed); 6 car listings (all seen).
- xfmr query: 7x HVAC-service spam (Oak Park/Cicero/Evanston/Buffalo Grove/Carol Stream/Berwyn/Portage IN) — 6 already seen; 1 NEW ID 974492872364114 (Portage IN $9, spam, rejected) added to seen list as `appended_20261010_1227`.
- valve query: NIBCO 1-1/2" manual bronze $95 Des Plaines (1993700634670903, non-motorized); check-valve box $15 Aurora (1457132876271953, not motorized); GHM pneumatic solenoid $10 Oak Lawn (2312809432815095, excluded); WATTS Leak Defense $1,200 Villa Park (852795307826940, known FP).
- 1 new ID total (974492872364114, noise). Seen list now: 183 keys.

## eBay — web-search index; zero item-page fetches per bot-block rule
14 queries (subagent leg; raw notes at /tmp/ebay-20261010-1227.md). No qualifiers.
- Keen: none surfaced; plug 4-pack 146261711152 still OutOfStock (dead, known).
- TS0601 lux: nothing surfaced under $12.
- SNZB-06P: single 406125834553 $17.99 ($16.91 w/coupon) + $5 ship = $22.99 delivered — over the $22 cap; 3-pack 296606508772 ($54.99 ≈ $18.33/unit) already reported 2026-10-03.
- ZY-M100: no matches.
- 3RSP02028BZ: zero relevant hits; no plugs under $10.
- Probes: bare non-Zigbee DS18B20 cables only ($2.22–2.51 + ship); nothing Zigbee under $10.
- Puck: SNZB-02D bundle $59.99; SNZB-02DR2 $14.99+ship — nothing in $4-7.
- ZEN17: genuinely empty on index again.
- ESP32/RS485: eletechsup 376537132138 $17.53+$9.99 — over $5-8 cap.
- "energy recovery ventilator" rotation: index noise only; 375557167096 mini-ERV still ended; Ventika 230V Poland rejected.
- Watch: MSV00010 (272602802091) not surfaced — carried $38.68/Best Offer informational; coolo 204869049610 not surfaced — carried; Atlantic SS 292940254723 confirmed live $74.95 free ship (over $35 cap, informational).
- Next eBay rotation: Fantech ERV.

## AliExpress — single probe
curl item 3256807569576186 → 302 0-byte redirect (bot wall, same as 10-07/10-08/10-09/10-10). Watch carried at last-verified values: plug $9.41; SP3485 $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## Mercari/OfferUp leg
Skipped — swept today 00:27 CDT (once-per-day rule).

Next FB run: set A; ERV rotation "RenewAire".
