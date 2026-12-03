# eBay leg — run 2026-09-30 15:27 CDT

13 browser.search (web index) queries: 5 watch re-checks + 8 target sweeps.
Item pages remain 403-blocked from Felix's VM — no item-page fetches attempted; snapshot prices only.

## Watch re-checks

### 1. MSV00010 (item 272602802091) — U.S. Solid 1/2" brass NC 2-wire auto-return
- Item-ID search returned only unrelated items (no match).
- **20th consecutive unverifiable run.** Carried at $38.68/Best Offer (over $35 cap).

### 2. SKOPOS LD2450+ESP32-C3 mmWave WiFi presence (item 397219654094)
- Back in index (155-day crawl), price still unverifiable from snapshot.
- Snapshot confirms: WiFi unit (LD2450 + ESP32 C3), "This listing sold on Tue, Feb 17", out of stock. Not a Zigbee target anyway.

### 3. Lead 204869049610 — coolo Tuya 24GHz mmWave Zigbee presence
- **BACK in index after 10 absent runs** (PicClick mirror: https://picclick.com/24GHz-Tuya-ZigBee-Gateway-Hub-APP-Remote-Controller-204869049610.html).
- Variants at $15.99–$18.04 BIN, 2 available, 0 sold. Listing admits some variants are motion-detection-only; model unconfirmed as ZY-M100-S; shipping cost unverified.
- **Kept as lead, not reportable.**

### 4. Lead 146261711152 — unbranded Zigbee 4-pack 15A energy-monitoring plugs
- **CONFIRMED STILL DEAD**: $54.75 = $13.69/unit (over $10 cap), out of stock, seller away until Oct 24, Sri Lanka + import fees, no returns.
- Also surfaced again on the general plug query this run — same dead state.

### 5. Akamatis Human Presence Sensor v2.1 (item 397024377278)
- Item-ID search returned no matching item. **Still DELISTED.**

## Target sweeps

### 6. Keen Home Smart Vent 4x10/4x12
- No buyable eBay listings. Hits: forum posts, Consumer Reports/SlashGear articles, sold-out ecrunch, simplysmart123 product page.
- Only FP: POWERSCALE B410 4x10 booster $49.99 + $7.52 ship (not Keen, not Zigbee). Nothing qualifying.

### 7. Tuya TS0601/TS0222 Zigbee illuminance (0–100,000 lux)
- Zero buyable eBay hits. Results were GitHub ZHA/Zigbee2MQTT driver docs only. Nothing qualifying.

### 8. SNZB-06P mmWave presence
- Single: **$17.99 (was $22.99) + $5.00 ship = $22.99 all-in**; coupon price $16.91 + $5 ship = **$21.91 all-in** — under the $22 spec cap but **over the ~$14/unit qualifier bar**, and the SNZB-06P plan is **superseded by the Wenzhi M100 tiered hunt**. Not reportable.
- 3-pack 296606508772 at $54.99 (~$18.33/unit): already reported 2026-09-26, superseded — not re-reported.

### 9. Zigbee DS18B20 external probe (≥1 m lead)
- Bare DS18B20 cables only (397463954620, 364903334227) — no Zigbee radio head. Excluded per spec.

### 10. ThirdReality 3RSP02028BZ / Zigbee 15A energy-monitoring plugs
- No buyable under $10/unit: ThirdReality Gen2 4-pack $56.99 ($14.25/unit, Katy TX) and $81.95 (ebay.ca stale); single $18.27 + $27.74 intl shipping (ebay.ca stale, last one); dead lead 146261711152.
- SONOFF S40ZBTPB Lite $12.99 — **on/off-only, no energy monitoring** — excluded.
- Nothing qualifying.

### 11. U.S. Solid USS-MSV00007/MSV00010/MSV00035 1/2" NPT NC auto-return ball valve
- Atlantic Valves 1/2" SS auto-return NC (ebay 292940254723): **$74.95, over $35 cap**.
- Observation (not eBay): ussolid.com family price tables show **1/2" brass 1-pack $31.99, 304SS 1-pack $35.99** direct — potentially under cap, but the exact model-to-price mapping (MSV00010 vs MBV-family pages) is unverified from the snapshot. The eBay watch item stays carried at $38.68 (unverifiable, over cap).
- Nothing reportable on eBay.

### 12. ERV rotation — "Broan ERV"
- Zero qualifying ERV deals. Hits: Broan 682 bathroom fan $40; Broan 509 through-wall fan $119.88 (out of stock); Broan 24" range hood 227388444658 (not an ERV); ended unbranded China mini-ERV $379.99 + $189.99 ship (220-240V, ended Sep 18 — over cap, ended); Ferguson retail Broan AI 210 CFM (no price); ERV90HCS/ERV90HC spec & manual pages.
- Next run rotates to **Panasonic ERV**.

## Verdict
**No qualifiers on eBay this run.** No passive steals.
