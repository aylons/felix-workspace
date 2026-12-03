# Run 2026-10-04 03:27 CDT — sweep summary (FB + AliExpress + eBay; Mercari/OfferUp skipped — daily sweep ran 00:27)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set A; ERV rotation: "Broan ERV")

All 12 queries exit=0, no errors. Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`): Broan ERV, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug
15A US, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee, Zooz ZEN17.

Noise hits, all rejected without detail verification:
- 1/2" motorized ball valve NPT (16 hits): plumbing/gate/hitch noise —
  1-1/2" bronze ball valve $95 Des Plaines (wrong size, manual), gate valves
  $125 Elk Grove Village (manual), lot of plumbing $105 Joliet (known noise),
  Apollo 3" manual $500 Elk Grove Village (known FP), angle stop $6, trailer
  hitch balls/adapters, ProPress fittings, grill/rotisserie, Dodge Ram 3500,
  baseball glove, tennis racket. No motorized 1/2" auto-return unit.
- ESP32-C3 (1 hit): 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796,
  already rejected — no MAX485, ~retail/board).
- Zigbee door/window sensor (5 hits): Shelly Door/Window 2 $18 Milwaukee
  (1803540160821682, already rejected — WiFi) + 4 car listings (keyword noise).

No Keen vents. No Broan residential ERV. No detail-verification candidates.

## AliExpress — single probe

- curl aliexpress.us item 3256809666554523 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302 redirect, 0 bytes — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70;
  puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

13 queries (9 watch re-checks + target sweeps + "Broan ERV" rotation).
**No new qualifiers.** Watch:
- MSV00010 (272602802091): unverifiable again (only Amazon/USSolid mirrors in index) — carried $38.68 BO, over $35 cap.
- coolo mmWave (204869049610): still live per PicClick — $18.04 / $16.99 / $15.99 BIN variants, 0 sold. Variant caveat CONFIRMED: "Models differ: some provide motion detection only, while others support static presence detection" — NOT confirmed ZY-M100-S; buyer must pick the static-presence variant. Lead only, not a qualifier.
- Plug 4-pack 146261771152: still dead. Near-identical relist 146261711152 at $54.75 ($13.69/unit, Sri Lanka, OutOfStock) — over $10 cap regardless. Reject.
- T6 Pro Z-Wave (127509625229): still indexed, no price in any snapshot, seller still active (994 sold) — no restock evidence; carry.
- Akamatis 397024377278: zero results — still delisted.
- SNZB-06P single 406125834553: $17.99 + $5 ship = $22.99 all-in (Whippany NJ, 87 avail/86 sold) — over $22 cap on shipped price. Marginal reject.
- SNZB-06P 3-pack 296606508772: $54.99 ($18.33/unit) free ship — under cap, live, but already known/superseded by Wenzhi M100. Not re-reported.
- TS0601/TS0222 lux: nothing (only docs + a 0–2000 lux Tuya page — fails 100,000-lux requirement).
- ThirdReality 820116914094 (known FP): confirmed still the battery Zigbee wireless switch, and the listing was ENDED Sep 16. FP dead.

New price-fit candidate, REJECTED on spec:
- HSH-Flo 1/2" NPT DC12V brass motorized ball valve (item 196464110589, PicClick mirror): $33.01 BIN, new, SuZhou CN, CR-02/CR-04 wiring — CR-04 = auto-return to closed on power-off. Price + size + auto-return all fit, BUT **lead-free/potable rating not stated** (spec requires lead-free; U.S. Solid NSF-61 SS304 is the reference). Ships from China. Snapshot-only, not live-verified. Logged as near-miss lead; not reported.

Rejected near-misses: POWERSCALE B410 booster $49.99 (known FP); S31 Lite zb 2-pack $13.99 (no monitoring); Sercomm 5-pack $32.99 (no monitoring evidence); SNZB-02D $12.99 (over target); Atlantic Valves BVS4CE 1/2" SS auto-return $74.95 (over cap); EHCOTECH 1/2" (normally open); ESP32-C3+RS485 relay board $17.53+$9.99 ship (over cap); Broan-NuTone ERVS100S $765.28 (over new cap).

## Mercari/OfferUp

SKIPPED — daily sweep already ran 2026-10-04 00:27 CDT (6 new OfferUp qualifiers reported to main chat). Once-per-calendar-day rule.

## Run verdict

**No new qualifiers.** FB set A: 9/12 queries zero-result, rest noise/known-FPs. AliExpress: bot wall (HTTP 302), watch carried. eBay: no new qualifiers; only near-miss is the HSH-Flo valve (lead-free unstated → not reportable). Mercari/OfferUp leg skipped per daily rule.
Staying silent per stay-silent rule; goal entry logged.
Next run: query set B, ERV rotation "Panasonic ERV".
