# ha-deal-radar sweep — 2026-10-07 03:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set A + ERV rotation "Fantech ERV"
14/14 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-0327/`.
Genuine zero-result legs (6/14): Fantech ERV, Tuya Zigbee illuminance, SNZB-06P, human presence sensor Zigbee, Zigbee temperature probe DS18B20, Tuya temp/humidity Zigbee.
Verified + rejected:
- 4-pack GNCC smart outlet plugs $20 Milwaukee (4558161521120519) — Smart Life app, WiFi, no energy monitoring; excluded per protocol filter.
Known FPs / noise, no verification needed:
- 1.5" manual bronze ball valve $95 Des Plaines (1993700634670903) — wrong size/type; butterfly valve $50 Countryside + 3" Apollo $500 — not motorized.
- VEVOR 10x4 register booster $25 Beach Park (971152038667809) — no Zigbee, not a smart vent; 6" soffit vent covers $15 Valparaiso (already reported).
- 3pc ESP32-C3 $10 DeKalb (1057950963744796) — already rejected ($3.33/board not half retail).
- Shelly Door/Window 2 $18 Milwaukee (1803540160821682) — already rejected (WiFi, packaged sensors vetoed); Tinley Park $15 sensors (1598024418459409) — already seen+vetoed.
- Le Creuset Zen Kettle $80 Arlington Heights (4389579254688359) — keyword noise.
- Ring Stick Up Cam $60 Gurnee — cloud-only, excluded. Cars/servers/TVs/bikes — keyword noise.
**ZERO qualifiers.** New IDs added to seen list as `appended_20261007_0327_fb`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
14 queries. **ZERO qualifiers.**
Watch carried: T6 Pro 127509625229 indexed-presence only (back-in-stock unverifiable, stale ~250–287d crawl); Akamatis 397268541121 + SKOPOS 397219654094 presence via seller feedback, prices unverifiable (SKOPOS is WiFi anyway); coolo 204869049610 not surfaced — kept as lead; MSV00010 272602802091 not surfaced — carried (informational; Gustavo bought USS-MBV00010 direct); 146261711152 CONFIRMED STILL DEAD ($54.75=$13.69/unit, OOS, Sri Lanka).
Near-misses: SNZB-06P single $17.99+$5=$22.99 delivered ($21.91 w/ coupon, under $22 spec cap but over the ~$14/unit bar, plan superseded by Wenzhi M100 — not reportable); 3-pack 296606508772 variant pricing ambiguous/unverifiable; Atlantic SS valve 292940254723 $74.95 free ship (correct type, over $35 cap); SNZB-02DR2 $14.99+$4.99 over $4–7 cap. Keen vents / TS0601 lux / Zigbee probes / ZEN17 — zero buyable hits. Fantech ERV rotation: dryer/bath/booster fans + ended 220–240V China mini-ERV $379.99+$189.99 (rejected) — nothing new/sealed ≤$300 or used ≤$150. Added to seen list as `appended_20261007_0327_ebay`.

## AliExpress
Single probe (item 3256807569576186) → 50-redirect loop to login.aliexpress.com cookie gate (12.8s). Bot wall confirmed; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay). Raw FB JSON: `hidden_files/fb-20261007-0327/`.

## Next run
Keyword set B; ERV rotation "heat recovery ventilator" (cycle: ... → energy recovery ventilator → RenewAire → Fantech ERV → heat recovery ventilator).
