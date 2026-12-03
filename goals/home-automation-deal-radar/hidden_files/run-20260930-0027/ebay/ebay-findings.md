# eBay leg findings — run 2026-09-30 00:27 CDT

Discovery via `browser.search` web-search index, `site:ebay.com`. eBay item pages remain bot-walled (403) from this VM — single-probe-then-carry rule applied.

## WATCH RE-CHECKS (5)

### 1. ebay:272602802091 — U.S. Solid MSV00010 brass 2-wire NC ball valve
- Item-ID search: **no results** (16th consecutive unverifiable run).
- Verdict: WATCH — carried at $38.68 all-in / Best Offer (machining_is_art). Still $3.68 over the $35 cap.

### 2. ebay:397219654094 — "SKOPOS" LD2450 + ESP32-C3 presence sensor
- Back in index (crawl 153 days old). Item specifics visible (5V USB, HA listed), **no price in snapshot**.
- Verdict: WATCH — price still unverifiable. (Item specifics brand reads "Akamatis".)

### 3. ebay:204869049610 — coolo Tuya 24GHz mmWave Zigbee presence sensor
- Item-ID search: **no results** — absent 7th consecutive run.
- Verdict: LEAD kept — last seen $15.99–$18.04 BIN via PicClick mirror, model unconfirmed as ZY-M100-S, some variants motion-only. Not reportable.

### 4. ebay:146261711152 — unbranded Zigbee 4-pack energy-monitoring plugs
- **CONFIRMED STILL DEAD**: out of stock, seller away until Oct 24, 2026; $54.75 ($13.69/unit), Sri Lanka + import fees due at delivery. Over $10/unit cap regardless.
- Verdict: DEAD lead confirmed — no re-check needed until seller returns.

### 5. ebay:397024377278 — Akamatis presence sensor v2.1
- Item-ID search: **no results**. Verdict: DELISTED confirmed.

## TARGET SWEEPS (7)

### 6. Keen Home Smart Vent 4"x10"/4"x12"
- 327088896428 — POWERSCALE B410 4x10 booster fan (corded, thermostat fan — NOT Keen, NOT Zigbee). REJECT.
- Sercomm 5-pack 365724352049 — $32.99/5 = $6.60/unit but on/off-only, no energy monitoring (cross-hit from plug sweep). REJECT for vent query.
- No buyable Keen Home Smart Vent listings in index.

### 7. Tuya TS0601 / TS0222 Zigbee illuminance 0–100,000 lux
- Search returned only an eBay category page ("Tuya Temperature Sensor") — all hits are temp/humidity pucks, none verified as 0–100k lux illuminance sensors. Prices $7.00–$47.99, none under $12 all-in with verified Zigbee.
- No buyable TS0601/TS0222 lux listing in index. (For puck cross-reference: cheapest $7.00 + $4.99 ship = $11.99 all-in, over the $4–7 puck target and protocol ambiguous.)

### 8. Zigbee DS18B20 probe ≥1m
- 397463954620 — bare DS18B20 waterproof probe cable 1–3m ($2.55 probe + ~$7.96 ship), no Zigbee head. REJECT.
- 364903334227 — same category, bare probe. REJECT.
- No Zigbee-transmitter probe head in index.

### 9. SNZB-06P presence (superseded plan — only clear under-$14/unit verified-Zigbee deals)
- 406125834553 — retired single at $22.99 (known). REJECT (over $22 cap, superseded).
- 296606508772 — 3-pack at $54.99 ($18.33/unit, already reported 2026-09-26, superseded by Wenzhi M100). No re-report.
- No qualifying clear deal.

### 10. Zigbee power-monitoring plug 15A US with W/A/V/kWh
- 406595578407 — SONOFF S40ZBTPB Lite $12.99, **on/off-only** (spec'd Timer features, no energy monitoring). REJECT (over $10 cap anyway).
- 365724352049 — Sercomm lot of 5, $32.99 ($6.60/unit), **on/off-only**. REJECT.
- 389067998730 — Kasa KP125M open box, **WiFi/Matter** not Zigbee. REJECT per protocol exclusion of WiFi plugs here.
- 294976047636 — SONOFF S31 **WiFi** with energy monitoring $11.99 — WiFi, not Zigbee. REJECT.
- 326899069713 — Lot 5 SZ-ESW02 $18.99 ($3.80/unit), **no energy monitoring indicated**. REJECT.
- 146261711152 — dead (see watch). 147221262185 — Emporia 16-circuit energy monitor (whole-panel CT monitor, not a plug). REJECT.
- Verdict: nothing qualifying.

### 11. 1/2" NPT motorized ball valve, brass/stainless, auto-return NC
- 292940254723 — Atlantic Valves BVS4CE-XR22-J SS, NC, auto-return, 9–24V AC/DC, **$74.95** free ship. Meets spec except price — over $35 cap. REJECT (known).
- 366603603568 — pneumatic air-actuated (CDZHLTG), not motorized electric. REJECT.
- 396184645862 — Belimo actuator, **non-spring-return**. REJECT (spec needs auto-return).
- 387605978245 — ISLY-IVA DN10 **3/8"** brass motorized $38.99 free ship (CR02/CR301 options) — wrong size AND over $35 cap. REJECT.
- Verdict: nothing qualifying.

### 12. ERV rotation — "heat recovery ventilator"
- 126838138649 — Ventika Solo 100 Plus single-room wall HRV, new, **230 V, Poland** — not US-compatible. REJECT.
- 297653300478 — RenewAire Breeze BR130, used, **$400 + $153.59 ship = $553.59 all-in** (known) — over ~$150 used cap. REJECT.
- Rest: Honda Civic inverter parts + eBay store — keyword noise.
- Verdict: nothing qualifying. Next ERV rotation query: "Broan ERV" (per body rotation list: Broan ERV, Panasonic ERV, energy recovery ventilator, RenewAire, Fantech ERV, heat recovery ventilator — "heat recovery ventilator" used this run).

## Summary
- **QUALIFIERS: none.**
- Watch carry-forward: MSV00010 (272602802091) $38.68/Best Offer, 16th unverifiable run; SKOPOS (397219654094) price unverifiable; coolo lead (204869049610) absent 7th run; 146261711152 dead confirmed; Akamatis (397024377278) delisted confirmed.
- No passive-radar steals.
