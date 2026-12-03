# Run 2026-10-04 09:27 CDT — sweep summary (FB + AliExpress + eBay; Mercari/OfferUp skipped — daily sweep ran 00:27)

## Verdict: ZERO qualifiers on all legs. Stayed silent per body.

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set A; ERV rotation: "RenewAire")

All 12 queries exit=0, no errors. Raw JSON per query in `fb/` (q_*.json).

Genuine zero-result queries (9/12, empty data[]): RenewAire, Keen Home Smart
Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring
plug 15A US, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee, Zooz ZEN17.

Hits, all rejected without detail verification (cross-checked against seen list):
- Valve query: NIBCO bronze 1-1/2" manual $95 Des Plaines (1993700634670903,
  known FP), WATTS Leak Defense 1-1/2" $1,200 Villa Park (852795307826940,
  known FP), Dodge Ram truck (keyword noise). No 1/2" NPT auto-return NC
  motorized valve.
- ESP32-C3: 3pc $10 DeKalb (1057950963744796, already rejected — ~retail, no
  MAX485).
- Door/window: Shelly Door/Window 2 $18 Milwaukee (1803540160821682, already
  rejected — WiFi) + 3 car listings (keyword noise).

No Keen vents listed. No residential RenewAire ERV. No detail-verification
candidates. No new IDs — everything already in the seen list.

## AliExpress — single probe

curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at
$9.41 all-in) → HTTP 302, 0 bytes, 3.3s — cookie/bot wall. Per protocol: single
probe, watch carried at last-verified values (plug $9.41, SP3485 $1.88,
ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54). No further attempts.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

12 queries (5 watch re-checks + 7 target sweeps + RenewAire ERV rotation).
**ZERO qualifiers.**

- Watch: MSV00010 (272602802091) 38th consecutive unverifiable run — carried
  $38.68/Best Offer, now informational-only (Gustavo bought the stainless valve
  direct from ussolid.com at $41.35 landed); coolo mmWave lead 204869049610
  kept as lead (PicClick $15.99–$18.04 BIN, motion-only variants admitted,
  model unconfirmed); plug 4-pack 146261711152 CONFIRMED DEAD (OutOfStock);
  Akamatis 397024377278 still DELISTED; T6 Pro Z-Wave 127509625229 no restock
  (new alternate 187754544771 TH6320ZW2007 surfaced, no price in snapshot — on
  watch).
- Sweeps: Keen vents — none; TS0601 lux — zero buyable hits; Zigbee probes —
  bare cables only; SNZB-02D puck — cheapest $12.99–$15.99, over $4–7 target;
  ThirdReality 3RSP02028BZ 4-pack $56.99 = $14.25/unit (Katy TX), over $10/unit
  cap; eletechsup ESP32-C3 $17.53+$9.99=$27.52 all-in, over $8 cap (relay
  module); ZEN17 — retail only ($33.95–$38.00), no deal.
- ERV rotation (RenewAire): nothing qualifying — used BR130 $400+$153.59 ship
  (Rochester NY, over ~$150 used cap); ended China 220V mini-ERV; rest retail
  (EV90P $2,196, EV130 $1,473).
- Passive radar: nothing at half-retail or better.

## Mercari/OfferUp

SKIPPED — daily sweep already ran 2026-10-04 00:27 CDT (5 OfferUp qualifiers
reported to main chat). Once-per-calendar-day rule.

## Next run

Query set B; ERV rotation "Fantech ERV".
