# eBay sweep — 2026-09-27 03:27 CDT (run-20260927-0327, half A: eBay)

Read-only: no messages to sellers, no purchases. Verdict: **no qualifying finds this run.**
Seen-list unchanged (skip IDs honored; no new IDs appended).

## 1. Keen Home smart vent 4x10/4x12 (complete unit, ≤ $85 all-in)
- "Keen Home Smart Vent 4x10 Zigbee ebay" → **no live eBay listings**; only historical press (Consumer Reports 2015, Digital Trends, SmartThings threads), the Z2M SV01 device page, and a SlashGear 2023 piece confirming Keen Home is effectively defunct (ConnectM acquisition 2019, site out of stock since ~2021, BBB complaints 2022). Used eBay/Mercari is the only channel — nothing live this run.

## 2. SONOFF SNZB-06P (≤ $22 all-in) — recheck lead 406125834553
- `browser.open https://www.ebay.com/itm/406125834553` → **upstream 500, retry exhausted (5th consecutive run)**. Do not re-fetch this URL (per session rule); rechecks go through search snippets only.
- Search snippet for the same item: "SONOFF Zigbee 3.0 Human Presence Sensor Motion Sensor SNZB-06P Local Smart Scene | eBay" — **US $17.99/ea, Buy 4 or more for $16.91 each, 76 sold, New, seller px-smarthome (4,229, 100%), Whippany NJ**. Model SNZB-06P confirmed; Zigbee 3.0; 5V USB-C. Shipping field reads "Delivery: Varies" → **shipping unverifiable, cannot confirm ≤ $22 all-in**. Stays on watch-list.
- Sibling listing item 296606508772 (3-pack US $54.99/ea... 1-pack/3-pack selector; bulk "Buy 4 or more for 50.59 each", Free 2-4 day delivery, 97 sold) — already reported (in seen-list). Skipped.
- New intel: smarthomescene.com review (crawled 4h ago) states SNZB-06P street price ~$17.90 and confirms successor SNZB-06P24 (24 GHz, 7 zones, proper lux sensor) at **$24.90** — over the $22 cap and a different device; out of scope.
- Nothing else qualifying.

## 3. Zigbee power-monitoring plugs US NEMA 5-15 (≤ $10 all-in)
- Sercomm "Lot of 5 Zigbee Smart Plugs" ebay item 365724352049: US $32.99 ($6.60/unit) BUT features are "On/Off Switch, Power Indicator Light" — **no energy monitoring** → rejected. (Shipping line shows $20.89 eBay International Shipping on a Louisville KY listing — crawl anomaly anyway.)
- Tuya Smart Plug eBay search shop page: all listings are single-plug BIN ($7.61–$61.92) or WiFi; no Zigbee 15A power-monitoring variant at ≤ $10 verifiable.
- ThirdReality 3RSP02028BZ: **no live eBay listings surfaced** this run (only GitHub/OTA release notes and HA/Habitat forum threads — informational, confirms ZHA/Z2M OTA support but no price).

## 4. U.S. Solid 1/2" NPT motorized ball valve (≤ $35 all-in)
- "USS-MSV00010 ebay" → **no live eBay listings**; results are Amazon variant tables only. Reference table re-confirmed for the record:
  - USS-MSV00010 = brass, NPT, 9–24V AC/DC, 2-wire auto-return, Normally Closed ✔ (qualifies)
  - USS-MSV00007 = SS304 stainless, NSF-61, 2-wire auto-return, NC ✔ (qualifies)
  - USS-MSV00035 = brass, 9–24V, 2-wire auto-return, NC ✔ (qualifies)
  - USS-MSV00074 = brass but **Normally Open** ✘ (excluded)
  - USS-MSV00091 = UPVC plastic ✘ (excluded)
  - USS-MSV00011 = 3-wire, no auto-return ✘ (excluded)
- Stale $28.05 PicClick BIN lead still unverified — no real eBay listing. Stays on watch-list.

## 5. Zooz ZEN17 (steal only, ~≤ $25)
- No eBay listings surfaced. Retail baseline re-confirmed: innovativehomesys $36.99 (800-series, was $45.75), The Smartest House $33.95 (700-series; 800LR $36.95). Nothing qualifying.

## 6. ERV/HRV rotation: "Broan ERV" (residential only)
- `site:ebay.com` "Broan ERV" → hits: Broan ERV100SP open box $1,000 (over cap); BROAN L150 157CFM $249.99 — that's a **bathroom ventilation fan**, not an ERV; Broan VT7W wall control switch $129.99 (accessory, not a unit). No item IDs extracted (category pages), none qualifying.
- Reference: Broan ONE BLP150E75NS-PC $250 Addison IL sold 2026-09-26. Nothing new/sealed ≤ $300, no used ≤ $150.

## 7. ESP32-C3 SuperMini + MAX485 set (≤ $8 total)
- No live eBay listing for the set. Results were informational: the andrewdemsds/hisense-w41h1 ESP32 build guide (ESP32-C3 SuperMini + 3.3V MAX3485/SP3485 transceiver, matching the watch-list wiring note — **avoid 5V MAX485 with ESP32-C3**), a Tindie all-in-one ESP32-C3+RS485 board (out of stock), and AliExpress-component mirrors via accio (ESP32-C3 SuperMini ~$1.25–$1.33 at MOQ 5). Nothing purchasable as a ≤ $8 set on eBay this run.

## Cross-checks / rejects
- No Flair-only or "cover only"/"faceplate only"/"bridge only" Keen listings surfaced (nothing to reject this run).
- Sonoff S31 hits remain WiFi variants; S31 Lite ZB has no energy monitoring → rejected (unchanged).
- All prices above are bid/BIN + shipping all-in per Gustavo's no-tax rule.
