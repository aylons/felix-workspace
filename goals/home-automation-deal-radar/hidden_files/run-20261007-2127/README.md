# Run 2026-10-07 21:27 CDT — ha-deal-radar sweep summary

**Result: ZERO qualifiers. Nothing reported to Gustavo; deal log untouched.**

## FB Marketplace (41.8781,-87.6298, 60 mi) — set A + "Panasonic ERV" rotation
12 queries, all exit=0. Raw JSON per query in `../fb-20261007-2127/`. Sweep script: `fb_sweep.sh` (this dir).

Genuine zero-result legs (empty `data[]`): Panasonic ERV, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug
15A US, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

All hits rejected without detail verification:
- Zen17 query: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359) — keyword noise.
- Valve query: NIBCO 1-1/2" manual bronze $95 Des Plaines (1993700634670903, non-motorized);
  GHM pneumatic solenoid $10 Oak Lawn (2312809432815095, solenoid excluded);
  WATTS Leak Defense $1,200 Villa Park (852795307826940, known FP).
- ESP32 query: 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796, already rejected).
- Door query: Tinley Park $15 sensors (1598024418459409, seen/vetoed);
  Shelly DW2 $18 Milwaukee (1803540160821682, already rejected — WiFi);
  car keyword noise incl. new noise IDs 1351175183519727 (BMW X2 Schererville),
  1614112416844053 (Ford Expedition Lannon).

## eBay — delegated subagent (web-search index; zero item-page fetches per bot-block rule)
Raw evidence: `ebay-sweep.log`. 14 queries. No qualifiers.
Watch: MSV00010 (272602802091) ~43rd consecutive unverifiable run — carried
$38.68/Best Offer (informational; Gustavo bought USS-MBV00010 direct);
coolo 204869049610 absent — lead carried (not reportable);
Atlantic SS valve 292940254723 live $74.95 free ship, over $35 cap (informational).
Near-miss: SNZB-06P single 406125834553 at $17.99 / $21.91 all-in w/coupon —
plan superseded by Wenzhi M100 ($12.15/unit); SNZB-06P singles path RETIRED,
stop re-checking. Sweeps: Keen — none genuine; TS0601 lux — zero results;
probes — bare cables; SNZB-02D — multipack only; 3RSP02028BZ — zero results;
ZEN17 — zero results; eletechsup ESP32-C3 relay $27.52 all-in over cap;
Panasonic ERV rotation — bath fans only, no units.

## AliExpress — single probe
curl item 3256807569576186 (Tuya plug) → HTTP 302, 0-byte bot wall.
Watch carried at last-verified values: plug $9.41; SP3485 $1.88; ESP32-C3 $3.70;
puck $5.41; MAX485 $1.22; probe $9.54.

## Mercari/OfferUp leg
Skipped — swept 00:27 CDT today (once-per-day rule).

Next run: keyword set B; ERV rotation "Fantech ERV".
