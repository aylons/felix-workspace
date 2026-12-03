# eBay half — raw evidence, run 2026-09-26 18:27 CDT
Method: browser.search (text) only; ebay.com listing pages not fetchable this run (upstream RECV_TIMEOUT/500, instructed not to retry browser.open for item 406125834553).

## 1. mmWave — Sonoff SNZB-06P, eBay item 406125834553 (carry-forward lead)
- Title: "SONOFF Zigbee 3.0 Human Presence Sensor Motion Sensor SNZB-06P Local Smart Scene"
- $17.99/ea (was $22.99, sale ends ~7d14h), qty 10+, 76 sold; bulk: buy 4+ for $16.91/ea.
- Specs confirmed in snippet: Zigbee 3.0, 5V USB-C, presence detection, model SNZB-06P. HA path: ZHA/Zigbee2MQTT.
- Location: Whippany, New Jersey. Shipping: "Delivery: Varies" — NOT verified. Live listing page could not be opened (http 500 ×3, no retry per runtime instruction).
- A sibling listing variant (same title, crawled 13 days ago) showed "US $5.00 delivery in 2–4 days" — likely the same seller's prior listing shape; if $5 flat ship holds, 4-pack = $67.64+$5 = $72.64 ($18.16/unit) — well under $22 cap.
- VERDICT: NEAR-MISS (still unverified shipping). 4 × $16.91 = $67.64 would cover all 4 mmWave units Gustavo needs.

## 2. mmWave — eBay item 296606508772 (already in seen list)
- 1/3-pack SNZB-06P, $54.99/ea, free ship — SKIP (already reported).

## 3. Ball valve — U.S. Solid 1/2" NPT brass 9-24V auto-return (carry-forward lead)
- No live eBay item ID found this run. site:ebay.com searches returned only category pages and 1" USS-MSV00009 ($53.22, wrong size).
- ussolid.com reference pages confirm the qualifying family: USS-MSV00010 (1/2", brass, full port, 9-24V AC/DC, 2-wire auto-return, NORMALLY CLOSED, NPT) and USS-MSV00035 (NPT/G, NC). USS-MSV00074 is normally-OPEN (excluded per spec).
- The stale $28.05 PicClick BIN sighting remains unconfirmed; no live eBay listing with item ID located.
- VERDICT: NEAR-MISS — re-check next run; target the ussolid.com SKU USS-MSV00010 / "2-wire auto return" on eBay/PicClick.

## 4. Ball valve — eBay item 292940254723
- 1/2" stainless motorized ball valve 9-24V 2-wire auto-return potable: $74.95 + $19.50 ship = $94.45 all-in — REJECT (over $35 cap).

## 5. Smart vents — Keen Home on eBay
- No LIVE 4x10/4x12 complete Keen Home listing found. Only stale references: eBay.ca/ebay.ie feedback entries for LONG-SOLD 6x12 (397533357257), 6x12 w/cover (255851847588), 6x10 w/cover (304794960467) — wrong sizes anyway, sold long ago.
- eCrunch 6x10 KT01-610-002 $88.95 — out of stock, wrong size.
- The $35/$60 stale category-page listings from the 15:27 run still have no item IDs — unresolvable.
- VERDICT: none on eBay this run. NOTE for Gustavo: Keen Home is effectively defunct (acquired by ConnectM 2019, site out of stock since ~2021, per SlashGear 2023) — used eBay/Mercari is the only channel.

## 6. Power-monitoring plugs on eBay
- Sonoff S31 Lite zb (item 297548401609): $17.99 + $2.00 ship = $19.99; bulk 4+ $16.19. REJECT: over $10 cap AND S31 Lite zb has NO power monitoring (spec requires W/A/V/kWh).
- Sonoff S31 Lite WiFi (295395128081): $9.99 free ship — REJECT: WiFi (SonoffLAN-able, but spec wants Zigbee) and NO power monitoring ("S31 LITE NO Power Monitoring" in seller's own item specifics).
- ThirdReality 3RSP02028BZ (item 389188082191, crawled ~270d): $15.57–$18.27 + $27.66–$27.74 eBay intl shipping — REJECT, way over cap.
- VERDICT: nothing under the $10 cap on eBay.

## 7. ERV/HRV rotation (this run: Fantech ERV / RenewAire / heat recovery ventilator)
- "Fantech ERV" site:ebay.com — no results.
- RenewAire Breeze BR130 HRV, eBay item 297653300478: USED, $400.00 + $153.59 shipping = $553.59 all-in, Rochester NY, no returns. REJECT: over $150 used cap, and it's HRV not ERV. (New BR130 retails ~$500-600 — not even a deal on paper.)
- "heat recovery ventilator Panasonic NuTone" — only NuTone bath fans (not HRV) and Panasonic FV-0511VF1 bath fan; no ERV/HRV units.
- VERDICT: nothing qualifying on eBay.
- Extra: ThirdReality Gen2 plug safety note surfaced (domotics.medium.com): firmware ≤ v1.00.65 had an infinite on/off cycling bug after power loss — buyers should update to v1.00.71+. Worth a footnote if the AE plug order ever revisits.

## Gaps
- ebay.com listing pages not openable this run (upstream RECV_TIMEOUT/500 on 406125834553; instructed not to retry). All eBay prices above are from search-result snippets — treated as indicative, not confirmed.
