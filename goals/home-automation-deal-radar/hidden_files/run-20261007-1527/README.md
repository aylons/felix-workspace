# ha-deal-radar sweep — 2026-10-07 15:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set B + ERV rotation "energy recovery ventilator"
13/13 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-1527/`.
Only 2 new IDs; both verified + rejected (details verified for the transformer):
- 1803540160821682 — Shelly Door/Window 2 Sensors $18 Milwaukee — reject (WiFi device; packaged sensors vetoed 2026-10-05; re-surfaced from the 06:27 eval)
- 2086127748654228 — "Transformer" $10 Morton Grove — reject (Miami-Carey TR 75a 115VAC step-down, not 24VAC HVAC; listing details verified)
Rest: all previously-seen noise/FPs (VEVOR register booster, manual/butterfly valves, HVAC service spam on the transformer leg) or zero-result legs (lux, probes, esp32, puck, snzb06p, plugs, mmwave).
**ZERO qualifiers.** 2 new IDs added to seen list as `appended_20261007_1527`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
15 queries. **ZERO qualifiers.**
Near-misses/context: SNZB-06P single $17.99+$5 / 3-pack $54.99 ($18.33/ea) — under old $22 cap but superseded by Wenzhi M100 ($12.15 on AliExpress beats it ~$5/unit); S31 Lite zb $17.99+$2 is switch-only, no power monitoring (spec reject); S40ZBTPB Lite $12.99 likely no monitoring; SNZB-02D shows $59.99 bundle JSON-LD (no single-unit deal); eletechsup C3 SuperMini RS485 relay module $17.53 — wrong module, over $5-8 target. Keen vents / TS0601 lux / Zigbee probes / ZEN17 — zero buyable hits. ERV rotation "energy recovery ventilator": junk matches only (Trane/Mitsubishi VRF, exhaust fans, ended China wall unit).
Watch: MSV00010 272602802091 absent from index again — carried $38.68/Best Offer, informational; plug 4-pack 146261711152 STILL OutOfStock — confirmed dead; coolo 204869049610 absent — lead kept; Atlantic SS auto-return 292940254723 surfaced $74.95 free ship, in stock, 53 sold — over $35 cap, informational; T6 Pro 127509625229 still indexed, presence-only (stale crawls, no current price).
Added to seen list as `appended_20261007_1527_ebay`.

## AliExpress
Single probe (item 3256807569576186) → HTTP 302 redirect — bot wall confirmed; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54). Note: Gustavo bought most of the staged cart + extra probes on 2026-10-07 (chat extraction 13:08 CDT) — some watch items are now purchased, procurement-spec staging changes ahead for future runs.

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay). Raw FB JSON: `hidden_files/fb-20261007-1527/`.

## Next run
Keyword set C; ERV rotation "RenewAire" (cycle: energy recovery ventilator → RenewAire → Fantech ERV → heat recovery ventilator → Broan ERV → Panasonic ERV).
