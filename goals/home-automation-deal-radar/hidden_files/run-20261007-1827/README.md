# ha-deal-radar sweep — 2026-10-07 18:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — keyword set C + ERV rotation "RenewAire"
15/15 queries exit=0, no leg errors. Raw JSON in `~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-1827/`. Sweep script: `run-20261007-1827/fb_sweep.sh`.
Genuine zero-result legs (8/15): keen-recheck, lux, mmwave, snzb06p, plugs, probes, puck, zen17-recheck.
Hits, all rejected (known FPs/noise, no detail verification needed):
- erv: $40 bella PRO air fryer (4315667448683329 — keyword noise, new ID, added to seen).
- keen: $25 10x4 Register Booster Fan/Vent Fan Cover (971152038667809 — VEVOR booster, known FP).
- esp32: 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796 — already rejected).
- valve: $50 Butterfly valve (3214333295427373 — title/price CHANGED from "$95 1.5in manual bronze" as seen 2026-10-07 09:27; still a non-motorized valve, reject) + $500 3in Apollo ball valve Elk Grove (2160366424510445 — known non-motorized FP).
- xfmr: $10 Transformer Morton Grove (2086127748654228 — already checked) + 18VAC phone-transformer box $40 New Lenox (2169932460401188) + Sola ferroresonant conditioner $50 Milwaukee (2500525810438964) + Linkind path lights $100 Wheaton (28516235331341523).
- zen17: Le Creuset Zen Kettle $80 Arlington Heights (4389579254688359 — known keyword noise).
- door: $15 Smart Door/Window Sensors Tinley Park (1598024418459409 — seen+vetoed) + Shelly DW2 $18 Milwaukee (1803540160821682 — rejected) + cars (2163677581699432, 1710442193383347, 2125909024706097 seen; 1099190219163594 2018 Audi Q5 — new noise ID, added to seen).
**ZERO qualifiers.** 2 new noise IDs added to seen list as `appended_20261007_1827_fb`.

## eBay (subagent, site-scoped web-search snapshots; no item-page fetches — 403 bot-wall rule)
17/17 queries, zero qualifiers. Watch: MSV00010 272602802091 no hit — carried $38.68/Best Offer (informational); coolo 204869049610 no hit — lead kept, NOT reportable; **plug 4-pack 146261711152 CONFIRMED DEAD** (JSON-LD OutOfStock, $54.75=$13.69/unit Sri Lanka) — drop to DEAD-CONFIRMED, stop re-checking; Akamatis 397268541121 still delisted; SKOPOS 397219654094 no active listing; Atlantic SS valve 292940254723 active $74.95 free ship (53 sold) — over $35 cap, informational; T6 Pro 127509625229 listing exists, price absent from snapshots — unverifiable; Keen watch 127785618853 noise only. Sweeps: Keen vents zero genuine; TS0601 lux zero relevant; probes bare cables only; SNZB-06P 3-pack ~$18.33/unit — none under ~$14/unit bar (superseded by Wenzhi M100); plugs only excluded on/off-only models; valve — Atlantic over cap, 220VAC 3-way + pneumatic rejected; no C3+MAX485 set under $8; ZEN17 zero listings. Unverifiable lead (NOT reportable): ussolid.com product-page aggregate shows "$20.00 Used" for a U.S. Solid 1/2" motorized valve — no item ID, no condition/auto-return confirmation. ERV rotation "RenewAire": zero RenewAire listings; one unbranded $379.99 wall ERV OutOfStock (over $300 new cap). No passive steals. Added to seen list as `appended_20261007_1827_ebay`.

## AliExpress
Single probe (item 3256807569576186) → HTTP 302 0-byte redirect — bot wall confirmed; per protocol single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54). NOTE: Gustavo bought most of the staged cart + extra probes on 2026-10-07 (~13:08 CDT) — some watch items are now purchased; procurement-spec staging changes ahead for future runs.

## Mercari / OfferUp
SKIPPED — swept 2026-10-07 00:27 CDT (OfferUp completed; Mercari Cloudflare-blocked). Once-per-day rule; next attempt 2026-10-08.

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body rules. No deal-log entries (nothing newly reported). Seen-list updated (fb + ebay). Raw FB JSON: `hidden_files/fb-20261007-1827/`.

## Next run
Keyword set A; FB ERV rotation "Panasonic ERV" (cycle: RenewAire → Fantech ERV → heat recovery ventilator → Broan ERV → Panasonic ERV → energy recovery ventilator).
