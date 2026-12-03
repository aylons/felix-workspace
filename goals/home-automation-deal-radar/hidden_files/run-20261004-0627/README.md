# Run 2026-10-04 06:27 CDT — sweep summary (FB + AliExpress + eBay; Mercari/OfferUp skipped — daily sweep ran 00:27)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "Panasonic ERV")

All 12 queries exit=0, no errors. Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, 9/12): Panasonic ERV, Flair Smart
Vent, Zigbee light sensor 100000 lux, human presence 24GHz, human presence 5.8GHz,
Tuya mmWave Zigbee, Tuya Zigbee waterproof probe, S31 Lite zb, MAX485.

Keyword-noise hits only, all rejected without detail verification:
- ThirdReality (16 hits): MTG "Reality Fracture" cards + VR headsets (PICO 4,
  Quest 3, Samsung Odyssey/Gear) — no smart plugs.
- U.S. Solid (15 hits): "U.S. military / solid wood" noise (toolbox, flag,
  uniforms, coins) — no ball valves.
- ZEN17 (2 hits): Le Creuset Zen kettles $80 Arlington Heights / $50 Mokena.

No Keen vents. No Panasonic/residential ERV. No detail-verification candidates.

## AliExpress — single probe

curl aliexpress.us item 3256809666554523 (Tuya Zigbee US plug, watch-carried at
$9.41 all-in) → HTTP 200 with an EMPTY body — cookie/bot wall (second variant
of the wall this week: 200-shell instead of 301/302). Per protocol: single
probe, watch carried at last-verified values (plug $9.41, SP3485 $1.88,
ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54). No further attempts.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

12 queries (5 watch re-checks + 7 target sweeps + Panasonic ERV rotation).
**1 qualifier REPORTED**; rest no-qualifiers.

- REPORTED: ussolid.com direct retail **$33.49** for the 1/2" stainless steel
  2-wire auto-return normally-closed motorized ball valve (og:price:amount,
  ~5h-old crawl; page slug confirms auto-return + NC; SS304 NSF-61 = potable).
  Under the $35 hard cap and under their own $35.99 direct price-table price,
  undercuts the carried $38.68 eBay watch. Caveats: snapshot price, not
  live-verified; shipping to Chicago unverified (add before judging the cap).
  ID added to reported_ids: ussolid-direct:valve-12ss-autoreturn-NC.
- Watch: MSV00010 (272602802091) 37th consecutive unverifiable run — carried
  $38.68/Best Offer (moot if direct path holds); Akamatis 397024377278 stays
  DELISTED; coolo mmWave lead 204869049610 kept as lead (motion-only variants
  admitted, model unconfirmed as ZY-M100-S); plug 4-pack 146261711152
  CONFIRMED DEAD (JSON-LD OutOfStock, $54.75=$13.69/unit); T6 Pro Z-Wave
  127509625229 no restock (two possibly-live related listings, no prices in
  snapshots).
- Sweeps: Keen vents — none under $85 (ecrunch 6x10 $88.95 sold out, wrong size);
  ThirdReality 3RSP02028BZ — none under $10/unit (snapklik 4-pack $59.98 =
  $14.99/unit); valve — Atlantic 292940254723 $74.95 over cap; SNZB-06P single
  406125834553 $17.99+$5 ship = $22.99 all-in (fails ~$14/unit Wenzhi bar, plan
  superseded), 3-pack 296606508772 $54.99 = $18.33/unit fails; Zigbee DS18B20
  probes — bare cables/WiFi only; ESP32-C3 eletechsup 376537132138 $17.53+$9.99
  = $27.52 all-in over $8 cap (relay module, not plain MAX485).
- ERV rotation (Panasonic ERV): only the dead China 220V unbranded mini-ERV
  375557167096 ($379.99, ended Sep 18) — nothing qualifying. Retail comp
  FV-10VEC2R $1,036.99 far over cap.
- Passive radar: nothing near the steal threshold.

## Mercari/OfferUp

SKIPPED — daily sweep already ran 2026-10-04 00:27 CDT (6 OfferUp qualifiers
reported to main chat). Once-per-calendar-day rule.

## Run verdict

**1 qualifier reported to main chat:** U.S. Solid direct $33.49 1/2" SS
auto-return NC valve (in-spec for the purge loop; shipping + live price need
re-verification). FB: nothing. AliExpress: bot wall, watch carried. eBay:
watch intel carried, lead held, no other qualifiers.
Next run: query set A, ERV rotation "RenewAire".
