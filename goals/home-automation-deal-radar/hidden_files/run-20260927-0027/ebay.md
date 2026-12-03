# eBay sweep — 2026-09-27 00:27 CDT (run-20260927-0027, half A: eBay)

Read-only: no messages to sellers, no purchases. Verdict: **no qualifying finds this run.**
Seen-list unchanged (skip IDs honored; no new IDs appended).

## 1. Keen Home smart vent 4x10/4x12 (complete unit, ≤ $85 all-in)
- "Keen Home Smart Vent 4x10 Zigbee ebay listing" → **no live eBay listings**; only historical press (Consumer Reports 2015, Digital Trends, SmartThings community threads).
- Keen Home effectively defunct; used eBay remains the only channel, nothing live this run.

## 2. SONOFF SNZB-06P (≤ $22 all-in) — recheck lead 406125834553
- `browser.open https://www.ebay.com/itm/406125834553` → **upstream 500, retry exhausted (4th consecutive run)**. Do not re-fetch this URL with different arguments (per session rule); rechecks go through search snippets only.
- Search snippet for the same item: "SONOFF Zigbee 3.0 Human Presence Sensor Motion Sensor SNZB-06P Local Smart Scene | eBay" — **US $17.99/ea, Buy 4 or more for $16.91 each, 76 sold, New, seller px-smarthome (4,229, 100%), Whippany NJ**. Model SNZB-06P confirmed; Zigbee 3.0; 5V USB-C. Shipping field reads "Delivery: Varies" → **shipping unverifiable, cannot confirm ≤ $22 all-in**. Stays on watch-list.
- Sibling listing item 296606508772 (US $54.99 3-pack, free shipping) — already reported, skipped.
- Other hits: picclick mirrors ($32.99), Banggood EU pages — over cap or non-eBay. Nothing else qualifying.

## 3. Zigbee power-monitoring plugs US NEMA 5-15 (≤ $10 all-in)
- **ThirdReality 3RSP02028BZ**: ebay.ca/itm/389188082191 — US $18.27 + US $27.74 eBay International Shipping (Denver CO). **Over cap**; crawl 272 days stale; zero-feedback seller. Rejected.
- Sonoff S31: eBay hits are WiFi variants only; S31 Lite Zigbee has no energy monitoring → rejected (unchanged from prior runs).
- Tuya TS011F: no eBay listings surfaced (only Z2M GitHub device-request references to AliExpress items). Nothing to verify.

## 4. U.S. Solid 1/2" NPT motorized ball valve (≤ $35 all-in)
- "USS-MSV00010 ebay" → **no live eBay listings** (search returns only Amazon variant tables: USS-MSV00010 = brass, 9–24V AC/DC, 2-wire auto-return, NC ✔; USS-MSV00007 = SS304 stainless, NSF-61, auto-return, NC ✔).
- Stale $28.05 PicClick BIN lead **still unverified** — no real eBay listing found. Stays on watch-list.

## 5. Zooz ZEN17 (steal only, ~≤ $25)
- No eBay listings surfaced. Retail baseline re-confirmed: innovativehomesys $36.99 (800-series), The Smartest House $33.95 (700-series). Nothing qualifying.

## 6. ERV/HRV rotation: "energy recovery ventilator" + RenewAire (residential only)
- `"energy recovery ventilator" site:ebay.com` → hits: Broan-NuTone AI Series ERV up to 150 CFM at **$1,626.21** (over cap); Aprilaire 8100 "No Core" (incomplete unit, no price shown, 3,539-day-old listing — effectively dead); eBay category cross-sells: Panasonic Intelli-Balance FV-10VEC2 100 ERV $674.99 (retail, over cap); Fantech ATMO 200E $71.85/$17.49 — appears in an Electric Fans category context, **no verified eBay listing page**, unverifiable → not reportable.
- RenewAire search → manufacturer submittal docs only (EV90 40–110 CFM, EV130, EV240, EV300 — reference intel for residential sizing; no listings).
- Reference: Broan ONE BLP150E75NS-PC $250 Addison IL sold 2026-09-26. Nothing comparable. No new/sealed ≤ $300, no used ≤ $150.

## Cross-checks / rejects (for the record)
- No Flair-only or "cover only" Keen listings surfaced (nothing to reject this run).
- Sonoff S31 Lite ZB (no monitoring) and WiFi plugs excluded per protocol filter.
