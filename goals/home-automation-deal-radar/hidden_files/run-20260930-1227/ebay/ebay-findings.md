# eBay leg findings — run 2026-09-30 12:27 CDT

Discovery via `browser.search` web-search index, `site:ebay.com`. eBay item pages remain bot-walled (403) from this VM — single-probe-then-carry rule applied. No item-page fetches attempted this run.

## WATCH RE-CHECKS (5)

### 1. ebay:272602802091 — U.S. Solid MSV00010 brass 2-wire NC ball valve
- Item-ID search: **no matching results** (only unrelated excavator parts) — 19th consecutive unverifiable run.
- Verdict: WATCH — carried at $38.68 all-in / Best Offer (machining_is_art). Still $3.68 over the $35 cap.

### 2. ebay:397219654094 — "SKOPOS"/Akamatis LD2450+ESP32-C3 presence sensor
- Back in index (crawl 153 days old). Item specifics visible (5V USB, Wi-Fi, brand Akamatis, HLK-LD2450 + ESP32 C3 SuperMini), **no price in snapshot**.
- Verdict: WATCH — price still unverifiable. Noted: this is a WiFi unit anyway, not a Zigbee target.

### 3. ebay:204869049610 — coolo Tuya 24GHz mmWave Zigbee presence lead
- Item-ID search: **no matching results** (only anchor shackles) — absent 10th consecutive run.
- Verdict: LEAD kept — last seen $15.99–$18.04 BIN via PicClick mirror, model unconfirmed as ZY-M100-S, some variants motion-only. Not reportable.

### 4. ebay:146261711152 — unbranded Zigbee 4-pack energy-monitoring plugs
- **CONFIRMED STILL DEAD**: out of stock, seller away until Oct 24, 2026; $54.75 ($13.69/unit), Sri Lanka + import fees due prior to delivery. Over $10/unit cap regardless.
- Verdict: DEAD lead confirmed — no re-check needed until seller returns.

### 5. ebay:397024377278 — Akamatis presence sensor v2.1
- Item-ID search: **no matching results** (coin, LEGO only). Verdict: DELISTED confirmed.

## TARGET SWEEPS (7)

### 6. Keen Home Smart Vent 4"x10"/4"x12"
- 327088896428 — POWERSCALE B410 4x10 booster register fan, $49.99 or Best Offer + $7.52 ship (brand POWERSCALE, corded electric, 120 CFM) — **NOT Keen, NOT Zigbee**. REJECT (known FP).
- No buyable Keen Home Smart Vent listings in index (Keen defunct — only used lots would qualify; none present).

### 7. Tuya TS0601 / TS0222 Zigbee illuminance 0–100,000 lux
- Query returned **zero results** on site:ebay.com.
- No buyable TS0601/TS0222 lux listing in index.

### 8. Zigbee DS18B20 probe ≥1m
- 397463954620 — bare DS18B20 waterproof probe cable 1–3m (~$2.55 + ~$7.96 ship, Shenzhen), no Zigbee head. REJECT.
- 364903334227 — same category, bare probe cable. REJECT.
- No Zigbee-transmitter probe head in index.

### 9. SNZB-06P presence (superseded plan — only clear verified-Zigbee deals under ~$14/unit)
- 406125834553 — SONOFF SNZB-06P single, now **$16.99/ea (was $22.99, sale ends ~1d) + $5.00 ship = $21.99 all-in**; bulk "buy 4+ for $15.63/ea" = $67.52/4 = $16.88/unit all-in. Under the $22 cap but **over the ~$14/unit qualifier bar**, plan superseded by Wenzhi M100. NOT reportable.
- 296606508772 — 3-pack at $54.99 (~$18.33/unit, already reported 2026-09-26, superseded). No re-report.
- SNZB-05P water leak sensor $10.99 — not a target (leak detection shelved).
- No qualifying clear deal.

### 10. Zigbee power-monitoring plug 15A US with W/A/V/kWh
- 406595578407 — SONOFF S40ZBTPB Lite $12.99 (was $17.99), **on/off-only** (spec'd features: Timer only, no energy monitoring), over $10 cap. REJECT (known).
- 365724352049 — Sercomm lot of 5 Zigbee, item specifics: features "On/Off Switch, Power Indicator Light" only — **on/off-only**, no energy monitoring. REJECT.
- 326899069713 — Lot 5 SZ-ESW02 Zigbee $18.99 — **no energy monitoring indicated** in item specifics (buyer review mentions current-wattage only). REJECT (known).
- 389067998730 — Kasa KP125M 4-pack open box, **WiFi/Matter** (Smart Home Protocol: Wi-Fi), not Zigbee. REJECT.
- 318235478065 / 297937099277 — Fusion Energy 16-circuit panel monitor $152.24 — whole-panel CT monitor, not a plug. REJECT.
- 146261711152 — dead (see watch).
- Verdict: nothing qualifying.

### 11. 1/2" NPT motorized ball valve, brass/stainless, auto-return NC
- 292940254723 — Atlantic Valves BVS4CE-XR22-J, 1/2" NPT SS, NC, auto-return, 9–24V AC/DC, **$74.95** free ship (Centereach NY). Meets spec except price — over $35 cap. REJECT (known).
- 366603603568 — CDZHLTG **pneumatic air-actuated** 1/2", not motorized electric. REJECT.
- 396184645862 — Belimo 24V AC/DC **non-spring-return** actuator. REJECT (spec needs auto-return).
- Category noise: "2 1/2 in Diameter Ball Valves" listing page (wrong size), 389646935105 2" pneumatic ended listing. REJECT.
- Verdict: nothing qualifying.

### 12. ERV rotation — "heat recovery ventilator"
- 126838138649 — Ventika Solo 100 Plus single-room wall HRV, new, **230 V, Poland** — not US-compatible. REJECT.
- 297653300478 — RenewAire Breeze BR130, used, **$400 + $153.59 ship = $553.59 all-in** (known) — over ~$150 used cap. REJECT.
- Rest: Honda Civic inverter parts + eBay store — keyword noise.
- Verdict: nothing qualifying. Next ERV rotation query: "Broan ERV".

## Summary
- **QUALIFIERS: none.** Zero genuine new under-cap verified finds.
- Watch carry-forward: MSV00010 (272602802091) $38.68/Best Offer, 19th unverifiable run; SKOPOS (397219654094) price unverifiable (WiFi unit, not Zigbee target anyway); coolo lead (204869049610) absent 10th run — kept as lead; 146261711152 dead confirmed (no re-check until seller returns Oct 24); Akamatis (397024377278) delisted confirmed.
- Notable non-qualifiers logged: SNZB-06P single dropped to $16.99 + $5 ship ($21.99 all-in) — still over the ~$14/unit qualifier bar and plan superseded; POWERSCALE B410 booster ($49.99+$7.52) remains the known Keen-FP.
- No passive-radar steals.
