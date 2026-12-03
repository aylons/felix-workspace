# ha-deal-radar sweep — 2026-10-07 12:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set A + ERV rotation "Panasonic ERV"
14/14 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-1227/`. Sweep script: `run-20261007-1227/fb_sweep.sh`.
Genuine zero-result legs (7/14): Panasonic ERV, Tuya Zigbee illuminance, SNZB-06P, human presence sensor Zigbee, Zigbee DS18B20 probe, Zigbee power monitoring plug 15A US, Tuya temp/humidity Zigbee.
Hits, all rejected (known FPs/noise, no detail verification needed):
- keen: VEVOR register booster $25 Beach Park (971152038667809 — known FP).
- plugs/ThirdReality: server, AC, Ring cam, TV, power station, bike, Volvo (keyword noise).
- valve: gate/manual valves (known FPs 1993700634670903, 2160366424510445, 3214333295427373).
- CR02: check valves $20 Aurora (1457132876271953 — new noise ID), cars.
- ESP32-C3: 3pc $10 DeKalb (1057950963744796 — already rejected); RAM 1113483964433162 (new noise ID).
- ZEN17: Le Creuset Zen Kettle $80 (known noise).
- door: Tinley Park $15 sensors (1598024418459409 — seen+vetoed), Shelly DW2 $18 Milwaukee (1803540160821682 — rejected), cars.
**ZERO qualifiers.** 8 new noise IDs added to seen list as `appended_20261007_1227_fb`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
Zero qualifiers; entry appended to seen list as `appended_20261007_1227_ebay` (JSON validated). Watch: MSV00010 272602802091 ~44th consecutive unverifiable run, carried $38.68/Best Offer (informational); Atlantic SS valve 292940254723 live $74.95 free ship, 53 sold, over cap (informational); eletechsup 376537132138 $17.53+$9.99=$27.52 all-in, over cap; coolo mmWave lead 204869049610 absent again (gateway noise only) — kept as lead; plug 4-pack 146261711152 CONFIRMED STILL DEAD (OutOfStock $54.75). Sweeps: POWERSCALE booster FP only, no Zigbee lux, bare probe cables, SNZB-06P $21.91 all-in (superseded plan, not reportable), on/off-only plugs, ZEN17 genuinely empty. ERV rotation "Panasonic ERV": bath fans only, China single-room HRV $379.99+$189.99 ended — nothing qualifying. No passive steals.
**Rotation note:** next eBay ERV rotation: "energy recovery ventilator".

## AliExpress
Single probe (item 3256807569576186) → HTTP 200 but 2.4KB shell with `tmd`/`punish`/`secdata` bot-wall markers — per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay).

## Next run
Keyword set B; FB ERV rotation "energy recovery ventilator" (cycle: Panasonic ERV → energy recovery ventilator → RenewAire → Fantech ERV → heat recovery ventilator → Broan ERV). eBay rotation: "energy recovery ventilator".
