# Run 2026-10-10 06:27 CDT — ha-deal-radar sweep summary

**Result: ZERO qualifiers. Nothing reported to Gustavo; deal log untouched.**

## FB Marketplace (41.8781,-87.6298, 60 mi) — set B + "RenewAire ERV" rotation
13 queries, all exit=0. Raw JSON per query in `../fb-20261010-0627/`. Sweep script: `fb-sweep-20261010-0627.sh` (hidden_files).

Genuine zero-result legs (empty `data[]`): RenewAire ERV, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, Tuya mmWave 24GHz, Zigbee power monitoring
plug 15A US, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

All hits rejected without detail verification:
- esp32 query: 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796, already rejected).
- zen17 query: Le Creuset Zen kettle $80 Arlington Heights (4389579254688359, keyword noise).
- door query: Tinley Park $15 sensors (1598024418459409, seen/vetoed); 5 car-noise
  listings (all already in seen list).
- xfmr query: RELAY 24VAC TOTALINE $15 Des Plaines (857014640834641 — new ID, noise,
  added to seen list; not a transformer, not Z-Wave/Zigbee).
- valve query: NIBCO 1-1/2" manual bronze $95 Des Plaines (1993700634670903, non-motorized);
  GHM pneumatic solenoid $10 Oak Lawn (2312809432815095, solenoid excluded);
  WATTS Leak Defense $1,200 Villa Park (852795307826940, known FP).

## eBay — web-search index; zero item-page fetches per bot-block rule
14 queries. No qualifiers. Raw evidence condensed in this run's memory entry.
- Keen: no genuine listings (ZEN-01 plates, TRVs, bath fans).
- TS0601 lux: no lux sensors (Hue outdoor used $40+ship; SNZB-06P 3-pack known).
- SNZB-06P/ZY-M100: same known 406125834553 single ($17.99/$16.91+$5 — singles path RETIRED)
  and 296606508772 3-pack ($54.99); no ZY-M100.
- Plugs: 146261711152 confirmed OutOfStock again; Sercomm 365724352049 on/off-only;
  S40 Lite 15A non-monitoring.
- Probes: bare DS18B20 cables only (364903334227 $2.22 known; 397463954620).
- Puck: SNZB-02D official $59.99 multi-pack only; SNZB-02DR2 $14.09+ship — nothing in $4-7.
- ZEN17: genuinely empty (truck panels, RF relays, RF modules).
- ESP32/MAX485: eletechsup 376537132138 $17.53 InStock — over $5-8 cap.
- Heat-recovery-ventilator rotation: unbranded mini-ERV 375557167096 ENDED Sep 18 (known);
  bath fans, a VEVOR register booster fan, Trane/Mitsubishi VRF noise — no units.
- Watch: MSV00010 (272602802091) still not surfaced in index (~53rd consecutive unverifiable
  run) — carried $38.68/Best Offer informational (Gustavo bought USS-MBV00010 direct);
  coolo 204869049610 absent — lead carried, not reportable.
- Next eBay rotation: Broan ERV.

## AliExpress — single probe
curl item 3256807569576186 (Tuya plug) → HTTP 302, 0-byte bot wall (same as 10-07).
Watch carried at last-verified values: plug $9.41; SP3485 $1.88; ESP32-C3 $3.70;
puck $5.41; MAX485 $1.22; probe $9.54.

## Mercari/OfferUp leg
Skipped — swept today 00:27 CDT (once-per-day rule).

Next FB run: set A; ERV rotation "Panasonic ERV".
