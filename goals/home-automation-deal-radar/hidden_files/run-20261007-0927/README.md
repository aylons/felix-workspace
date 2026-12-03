# ha-deal-radar sweep — 2026-10-07 09:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set C + ERV rotation "Broan ERV"
15/15 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-0927/`. Sweep script: `run-20261007-0927/fb_sweep.sh`.
Genuine zero-result legs (11/15): Broan ERV, Keen Home Smart Vent (both queries), Tuya Zigbee illuminance, Tuya mmWave Zigbee, SNZB-06P, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya TS0201 puck, ESP32-C3 SuperMini, ZEN17 relay recheck.
Hits, all rejected (known FPs/noise, no detail verification needed):
- door: Tinley Park $15 sensors (1598024418459409 — already seen+vetoed), Shelly DW2 $18 Milwaukee (1803540160821682 — already rejected), 3 car listings (all in seen list).
- valve: 1.5in manual bronze $95 Des Plaines (3214333295427373) + 3in Apollo $500 Elk Grove (2160366424510445) — both known non-motorized FPs.
- xfmr: $10 Morton Grove transformer (2086127748654228 — already checked), 18VAC phone-transformer box $40 New Lenox (2169932460401188 — new noise ID, not 24VAC HVAC), Sola HD CVS ferroresonant conditioner $50 Milwaukee (2500525810438964 — new noise ID, not a zone transformer), Linkind smart path lights $100 Wheaton (28516235331341523 — new noise ID).
- zen17: Le Creuset Zen Kettle $80 Arlington Heights (4389579254688359 — known keyword noise).
**ZERO qualifiers.** 3 new noise IDs added to seen list as `appended_20261007_0927_fb`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
Zero qualifiers; entry appended to seen list as `appended_20261007_0927_ebay` (JSON validated). Watch: MSV00010 272602802091 ~42nd consecutive unverifiable run, carried $38.68/Best Offer (informational); Keen vent 127785618853 only shoe listings; plug 4-pack 146261711152 CONFIRMED STILL DEAD (+ a Vietnam twin also dead); coolo lead 204869049610 absent — kept as lead; Atlantic SS valve 292940254723 live $74.95 free ship, over cap — informational. Sweeps: no genuine Keen vents, zero Zigbee lux, bare probe cables only, SNZB-06P superseded by Wenzhi M100, plugs only known non-qualifiers, no valve under cap, ZEN17 genuinely empty. ERV rotation "Broan ERV": hoods/fans/filters only, nothing qualifying. No passive steals.
**Rotation note:** subagent's task said "Broan ERV" but the 2026-10-06 eBay leg had already run Broan and logged "next eBay rotation: Panasonic ERV" — next eBay run should use **Panasonic ERV**.

## AliExpress
Single probe (item 3256807569576186) → HTTP 200 but empty/unusable shell (no price data, no tmd/punish/secdata markers this time) — bot wall behavior; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay).

## Next run
Keyword set A; FB ERV rotation "Panasonic ERV" (cycle: Broan ERV → Panasonic ERV → energy recovery ventilator → RenewAire → Fantech ERV → heat recovery ventilator). eBay rotation: **Panasonic ERV**.
