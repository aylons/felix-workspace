# ha-deal-radar sweep — 2026-10-07 06:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set B + ERV rotation "heat recovery ventilator"
13/13 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-0627/`.
Genuine zero-result legs (6/13): Zigbee DS18B20 probe, ESP32-C3 SuperMini, Tuya temp/humidity puck, SNZB-06P, Zigbee power monitoring plug 15A US, Tuya mmWave Zigbee 24GHz.
Verified + rejected (clear noise, no details verification needed):
- "heat recovery ventilator": Drum ventilator $100 Chicago (1394849172328793), EnviroKlenz air purifier $325 Rolling Meadows, "ventilador para carro" $10 DeKalb, Honeywell heater $20 Milwaukee — none are HRV/ERV.
- 1/2 motorized ball valve: manual 1.5" bronze $95 Des Plaines (1993700634670903, known), GHM solenoid $10 Oak Lawn (excluded type), Watts Leak Defense 1-1/2" $1,200 Villa Park (wrong size/price).
- Keen Smart Vent: VEVOR 10x4 register booster $25 Beach Park (971152038667809, known noise — no Zigbee).
- Zooz ZEN17: Le Creuset kettle $80 Arlington Heights (keyword noise).
- Door/window: Shelly Door/Window 2 $18 Milwaukee (1803540160821682 — WiFi + packaged sensors vetoed), car listings noise; Tinley Park $15 sensors already seen+vetoed.
- 24VAC transformer: 11x HVAC service spam listings (keyword noise).
**ZERO qualifiers.** 19 new IDs added to seen list as `appended_20261007_0627`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
14 queries. **ZERO qualifiers.**
Watch carried: T6 Pro 127509625229 presence-only (stale); Akamatis 397268541121 + SKOPOS 397219654094 presence-only, prices unverifiable; coolo 204869049610 not surfaced — kept as lead; MSV00010 272602802091 not surfaced — carried (informational); 146261711152 STILL dead (OutOfStock JSON-LD, $13.69/unit over cap).
Near-misses: SNZB-06P single 406125834553 $22.99 delivered ($21.91 coupon) and 3-pack 296606508772 $54.99 ($18.33/unit) — under $22 cap but over the ~$14 AliExpress bar, plan superseded by Wenzhi M100; S31 Lite zb 297548401609 $17.99+$2 over $10 cap AND switch-only (no monitoring); Atlantic SS auto-return valve 292940254723 $74.95 free ship — exact spec fit, 2.1× the $35 cap. Keen vents / TS0601 lux / Zigbee probes / ZEN17 / ThirdReality / ESP32+MAX485 — zero buyable hits. ERV rotation "heat recovery ventilator": bathroom fans only, zero HRV/ERV units.
Context note (not a deal): Keen Home sells the 4x10 Smart Vent new direct for **$82.89** — under the $85 hard max / $99 new target; Z2M thread confirms local pairing (SV01/SV02). Standing procurement fallback if eBay stays dry.
Added to seen list as `appended_20261007_0627_ebay`.

## AliExpress
Single probe (item 3256807569576186) → clean HTTP 200 but 2.4KB shell with tmd/punish/secdata markers — bot wall confirmed; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay). Raw FB JSON: `hidden_files/fb-20261007-0627/`.

## Next run
Keyword set C; ERV rotation "Broan ERV" (cycle: heat recovery ventilator → Broan ERV → Panasonic ERV → energy recovery ventilator → RenewAire → Fantech ERV).
