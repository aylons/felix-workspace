# AliExpress aggregate order list

Created 2026-09-26. Purpose: bundle AliExpress-sourced BOM items into as few orders as possible for combined shipping. **All prices below are signed-in personalized prices, verified 2026-09-26 afternoon** (Gustavo signed in during verification).

## Ready to aggregate

| # | Item | Qty | Verified unit | Est. line total | Link | Notes |
|---|------|-----|---------------|-----------------|------|-------|
| 6 | Tuya Zigbee 20A power-monitoring plug, US (TS011F-style) | 4 | $9.41 | $37.64 | https://www.aliexpress.us/item/3256809666554523.html | **Zigbee variant CONFIRMED** ("Tuya Zigbee US Plug"; buyer review shows it linked through a Hubitat hub). Kayesmart Global Store, 95.0%. Free shipping over $10; delivery Oct 01–06. |
| 4 | Tuya Zigbee temp/humidity puck (TS0201-style) | 1 | $5.41 | $5.41 | https://www.aliexpress.us/item/3256807569576186.html | **Zigbee variant CONFIRMED** — order the "1pcs (need gateway)" variant (non-WiFi = Zigbee). Lvhong Store, 94.2%. Free shipping over $10; delivery Oct 03–08. |
| 7a | ESP32-C3 SuperMini | 1 | $3.70 | $3.70 | https://www.aliexpress.us/item/3256807754944428.html | **Must select the "C3 SuperMini" variant** — the $1.61 default variant is just a Type-C cable! SNVI Snvi official store, 96.3%. 152 in stock. Free shipping over $10; delivery Oct 01–06. |
| 7b | MAX485 TTL-to-RS485 module | 1 | $1.22 | $1.22 | https://www.aliexpress.us/item/3256808071939310.html | SuperDeals price (was $3.48). HONGWEIWEI Factory Store, 98.2%, 4.9★ / 66 reviews / 2,000+ sold. A/B screw terminal confirmed on product image. **Only 7 left.** Free shipping over $10; delivery Oct 01–06. |

**Verified total: ~$47.97** (4×$9.41 + $5.41 + $3.70 + $1.22).

## Pending — add if verified under cap

- **2× wide-range lux sensor (0–100,000 lux, Zigbee, ≤$12 ea):** no verified listing yet. Borderline lead TS0222 (sku 1005008235484533) could not be price-verified — re-check.
- **2× complete Zigbee DS18B20 probe (≥1 m lead, ≤$10 ea):** the $9.24 probe-only listing (YS Sensor Store) was REJECTED 2026-09-26 — it's sensor-only with an audio-jack plug and needs a separate Zigbee controller head, blowing the per-unit cap. Only a complete Zigbee unit qualifies.
- **4× Sonoff SNZB-06P mmWave (≤$22 ea):** eBay 3-pack found 2026-09-26 midday at $54.99 ($18.33/ea, SONOFF store, item 296606508772) — covers 3 of 4, beats the $19.99 singles. One more single still needed. AliExpress official-store pricing still unverified; only fold into this order if AliExpress beats ~$18 all-in.

## Deliberately NOT on this list (other channels)

- 3× Keen Home smart vents → eBay ($61 all-in candidate)
- 4× SNZB-06P mmWave → eBay 3-pack $54.99 + 1 single (unless AliExpress beats ~$18/ea — see above)
- 1× motorized ball valve → Gustavo buying the eBay U.S. Solid $24.12 unit himself

## Before ordering checklist

1. ✅ Zigbee variants confirmed and priced (plug $9.41, puck $5.41) — verified signed-in 2026-09-26.
2. ✅ ESP32-C3 ($3.70 — select the C3 variant, not the $1.61 cable) and MAX485 ($1.22 SuperDeals) verified.
3. All four listings show **free shipping over $10.00** — the combined ~$48 order clears it easily.
4. Expect 7–15 day shipping from China; site estimates delivery Oct 01–08. Nothing here is urgent, but don't stack it behind a deadline.
5. MAX485 shows **only 7 left** — if ordering, don't sit on this one too long.

## Order status — 2026-09-26 14:03 CDT
- Order submitted for the 4 items ($53.02 total: $47.97 subtotal + $5.05 taxes/fees, free shipping), paying with saved Mastercard ••3266, shipping to 4935 N Kenmore Ave, Chicago IL 60640, delivery est. Oct 3–8.
- BLOCKED at AliExpress "Verification needed" step: site demands the FULL card number of the saved card before completing payment. Browser cannot proceed; awaiting Gustavo to take over the browser and type the card number into AliExpress's verification dialog himself (nothing charged yet; no order confirmation number issued).
- Alternative on the table: switch payment to Stripe Link (one-time virtual card) to skip the card-number check.
