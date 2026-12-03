# eBay sweep — 2026-09-26 21:27 CDT (run-20260926-2127, half B: eBay)

Read-only: no messages to sellers, no purchases. Verdict: **no qualifying finds this run.**
Seen-list already-reported IDs were skipped; no new IDs were reported, so ha-radar-seen.json is unchanged.

## 1. ERV rotation (eBay)
- `"Broan ERV energy recovery ventilator" site:ebay.com` → no results.
- `"Panasonic ERV energy recovery ventilator" site:ebay.com` → no results.
- `"Broan ERV ebay"` → only bathroom fans/range hoods. One ERV-class hit:
  - https://www.ebay.com/itm/375557167096 — "Erv Energy Heat Recovery Ventilation Unit HRV Wall Mounted Recuperator Mini Fan", **$379.99 + $199.99 shipping (China)** ≈ $580 all-in. New condition but no name brand, China seller, over the ~$300 new cap → rejected.
- `"Panasonic ERV energy recovery ventilator ebay"` → same eBay hit as above; remaining hits are retail shops (studio41, plumbing-deals ~$1,063 for FV-10VEC2, newagecanada), not eBay deals.
- Reference: Broan ONE BLP150E75NS-PC $250 Addison IL sold 2026-09-26; nothing comparable found.

## 2. Carry-forward: SNZB-06P item 406125834553
- `browser.open https://www.ebay.com/itm/406125834553` → **upstream 500, retry exhausted** (3rd consecutive run unfetchable).
- Shipping still unverifiable. Stays on watch-list: $17.99 ea / 4+ for $16.91 ea, Whippany NJ, Zigbee 3.0 / 5V USB-C, ZHA+Z2M path per prior snippets. Would be ~$18.16/unit all-in at 4 if the sibling $5 flat-shipping variant holds — under the $22 cap — but price cannot be verified live.

## 3. Carry-forward: U.S. Solid 1/2" brass ball valve (USS-MSV00010 / USS-MSV00035)
- `"USS-MSV00010" OR "USS-MSV00035" ebay` → no live eBay listings (search returned unrelated junk).
- Model-family facts re-confirmed via Amazon variant tables (informational, out of scope for reporting):
  - USS-MSV00010: brass, 9–24V AC/DC, 2-wire auto-return, **Normally Closed** ✔
  - USS-MSV00035: brass, 9–24V AC/DC, 2-wire auto-return, Normally Closed, manual override ✔
  - USS-MSV00074: Normally Open — excluded per spec.
  - USS-MSV00007: SS304 stainless, NSF-61, 2-wire auto-return, NC ✔ (stainless acceptable per spec).
- Stays on watch-list; stale $28.05 PicClick BIN still unconfirmed.

## 4. Rotation: Keen Home smart vent 4x10/4x12 (complete unit ≤ $85)
- `"Keen Home smart vent 4x10 ebay"` → **no live eBay listings**; only informational pages (Consumer Reports 2015 launch piece, SlashGear Keen Home demise recap).
- Keen Home effectively defunct (ConnectM acquisition; site out of stock since ~2021) — used eBay/Mercari remains the only channel, but nothing live this run.

## 5. Rotation: Zigbee power-monitoring plugs (≤ $10 all-in, US NEMA 5-15)
- **ThirdReality 3RSP02028BZ**: one hit — ebay.ca/itm/389089417896 (UPC 7445036641606), but **no price visible**, seller with zero feedback, stale crawl (57 days). Cannot verify ≤ $10 → not reportable.
- **Sonoff S31**: all eBay hits are **WiFi variants** (S31 w/ monitoring, S31 Lite WiFi) → rejected per protocol filter. The Zigbee variant (S31 Lite ZB) **has NO energy monitoring** (confirmed via allthethings.best review: "Doesn't have energy monitoring"; iPlug S60 is Sonoff's Zigbee monitoring plug, not US plug shape) → rejected. Note: spec lists "Sonoff S31 Lite zb" as an example, but its lack of W/A/V/kWh monitoring disqualifies it against the monitoring requirement.
- **Tuya TS011F**: no eBay listings surfaced — only GitHub/Z2M device-request references (AliExpress items). Nothing to verify.
- Verdict: no qualifying plugs on eBay this run.

## 6. Rotation: Tuya TS0222 Zigbee illuminance (≤ $12, explicit 0–100,000 lux)
- No eBay listings surfaced for TS0222 this run (searches returned only GitHub Z2M device-request threads).
- Supporting intel (AliExpress-relevant): Z2M device-request for `_TZ3000_hy6ncvmw`/TS0222 quotes a listing described as "0-100000 LUX" → the TS0222 family does claim the wide range in seller copy; see AliExpress section for live-price status.

## 7. Rotation: ESP32-C3 SuperMini + MAX485 set (≤ $8 total)
- One eBay hit: picclick.co.uk mirror of eBay item **266368259438**, "ESP32-C3 SuperMini WiFi Bluetooth Development Board", seller mecklenburg8 (99.9%, 43.7k), **£3.05 (~$4.09), ships from China**. Board-only — no MAX485, not a set → near-miss, not a deal.
- Side note (from hisense-w41h1 ESPHome guide): **avoid 5V MAX485 modules with ESP32-C3** — the 5V RO output can damage the ESP32 RX pin; use a 3.3V transceiver (MAX3485/SP3485/SN65HVD75) instead. Relevant for the water-heater serial bridge wiring.

## 8. Rotation: Zooz ZEN17 (steal pricing only)
- No eBay listings surfaced. Retail baseline: The Smartest House $33.95 (700-series) / $36.95 (800LR); innovativehomesys $36.99. A genuine steal would need to be roughly half (~$17 or less) — nothing close.

## Cross-platform informational (out of sweep scope, no action)
- Amazon ZAOJIAO 1/2" motorized ball valve (B07SK7FX4K): 1/2" NPT, brass, DC9–24V, 2-wire auto-return, **Normally Closed** — matches the purge-valve spec family. Amazon is outside this sweep's platforms; flagging only as a spec match reference.
