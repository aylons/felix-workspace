# ESP32-H2 SuperMini price hunt — 2026-10-18

Question: does any H2 SuperMini listing get near C6 parity (~$6.50/board, C6 5-pack $32.48 Newegg)? Known H2 anchor: 2-pack $38.99 (~$19.50/board).

## Alibaba (via accio.com PLP, aggregated 2026-10-12, Alibaba supplier listings)

| Supplier | Title | Price | MOQ | Notes |
|---|---|---|---|---|
| Shenzhen Haifasheng Electronics (2 yrs, 4.2/5.0) | SuperMini ESP32-H2 Development Board Microcontroller Programming Learning Controller Core | $2.90–3.15 | 1 pc | cheapest unit price |
| Shenzhen Tuozhanteng Electronic Components (4 yrs, 4.7/5.0) | SuperMini ESP32-H2 Development Board Microcontroller Programming Learning Controller Core Board | $2.90–3.15 | 1 pc | better-rated supplier, same price |
| Beijing Mengxing Electronic Technology (7 yrs, 4.8/5.0) | SuperMini ESP32-H2 Development Board ... Core Board | $4.38–4.87 | 5 pcs | bulk band |
| Shenzhen Hongtai Shengye (1 yr, 4.8/5.0) | ESP32-H2 Super Mini Development Microcontroller ... Core Board Module | $0.10 (!) | 1 pc | suspicious placeholder price, 13 sold — likely $0.10 teaser or listing error |
| Shenzhen Lonten Technology (12 yrs) | ESP32-H2 Dev board, ESP32-H2-MINI-1 module | $8.64 | 1864 pcs | wholesale only, irrelevant |
| Shenzhen Odorchip | ESP32-H2-Devkitm-1 variants | $1.80–2.50 | 50 pcs | DevKitM, not SuperMini |

Source page: https://www.accio.com/plp/esp32-h2-supermini (opened 2026-10-18; data dated 2026-10-12).
Caveat: Alibaba B2B shipping to US for small quantities not reflected; freight for a small parcel is typically $5–15, which spreads well over ≥10 boards.

## Also spotted (web search)
- ESP32-H2-Zero (Waveshare H2-Zero mini, USB-C, 23.5x15.24mm) on AliExpress: $3.79 no headers / $4.65 with (CNX Software, 2025-09-04). Not SuperMini but close form factor.
- espboards.dev suggests ~$5/board typical for H2 SuperMini.

## Banggood (live browser, completed 10:26 CDT)
Only ONE matching purchasable listing (no bot-block):
- Title: "ESP32-H2 SuperMini Development Board Bluetooth IoT Module Microcontroller Programming Learning Controller Core Board - Black"
- Qty: 1 pc; Flash Deal US$6.79 (37% off, was US$17.99; 24 pcs sold; in stock, "Only 1 left")
- Shipping to US: US$3.99 Standard (free over US$49.99); est. delivery Nov 7–17
- Delivered per-board for 1: $10.78
- URL: https://www.banggood.com/ESP32-H2-SuperMini-Development-Board-Bluetooth-IoT-Module-Microcontroller-Programming-Learning-Controller-Core-Board-p-2048926.html
- Excluded near-matches: ESP32-C3 SuperMini $5.99 (wrong chip), ESP32-H2 border-router board $19.39 (not Mini), LILYGO T-Panel $52.99.

## Temu (live browser, completed 10:27 CDT)
No ESP32-H2 SuperMini or H2 Mini boards exist on Temu (6 search variants run; SuperMini results were C3/S3/C6 only). No bot-block.
Only H2 board: "1pc Type-C ESP32-H2-DevKitM-1-N4 Development Board" — 1pc, $5.14 after promos (was $7.14; est. $3.14 w/ promo codes), FREE US shipping, fastest 5 business days, $20 min order value; 4.9 stars, 627 sold.
URL: https://www.temu.com/1pc-type-c-esp32--devkitm-1-n4-development-board-esp32-development-board-g-605594077488197.html
Note: DevKitM-1 is a full-size dev board (USB-C + UART), NOT SuperMini form factor — bigger, but Zigbee-capable.

## AliExpress (live browser, completed 10:28 CDT) — THE BIG ONE
All prices as guest, USD, Chicago destination. No bot-block.

1. Nextronics Store (rating 5.0, 1 review, 6 sold) — "1/3/5/10PCS ESP32-H2 SuperMini Development Board Microcontroller WiFi Bluetooth Core Board for Arduino IoT"
   - 5PCS SKU: $32.49 total, FREE US shipping (delivery Oct 25–30) → $6.50/board EXACT C6 parity
   - Tier: $26.09 per 5-pack for ≥3 packs (= $5.22/board if buying 3+ packs!)
   - $0.90 off over $15.02 coupon
   - 1PCS SKU: $5.89, but shipping fee applies (store free-ship threshold $10)
   - URL: https://www.aliexpress.us/item/3256812512452322.html

2. SaiHuaSi Technology Store (13 sold) — "1/5/20PCS ESP32-H2 SuperMini Development Board 4MB Flash 32-bit RISC-V CPU Wifi BLE 5.0 ESP32 H2 Mini Module for Thread/Zigbee"
   - 5pcs SKU: $29.69 + $5.71 standard shipping = $35.40 delivered ($7.08/board), delivery Oct 26–Nov 1
   - 1pcs: $4.59 (no welding) + shipping; welded-header variants offered; 20pcs SKU available
   - "Buy 5 pieces get 5% off" promo

3. TZT 123 Official Store (5.0, 9 reviews, 343 sold) — "TZT SuperMini ESP32-H2 WiFi+Bluetooth ESP32 Development Board Microcontroller Programming Learning Controller Core Board"
   - Cheapest unit price: 1pcs $2.83 (wholesale $2.76 ≥10pcs) — BUT Standard shipping $14.13 → $16.96 delivered for one board. Only good in larger combined carts.

4. MI YU KOUNG Store (5.0, 34 reviews, 900+ sold) — "SuperMini ESP32-H2 Development Board Microcontroller Programming Learning Controller Core Board"
   - 1pc $3.75, "Free shipping over $10.00" (delivery Oct 24–28) — shipping fee applies on single board.

Note: multi-variant listings at $2.65–2.99 sticker sell C3/S3/C6/H2 together — not pure H2 listings, excluded.

## LCSC (live browser, completed 10:31 CDT)
No ESP32-H2 SuperMini/Mini boards on lcsc.com. Only H2 dev board is ESPRESSIF ESP32-H2-DEVKITM-1-N4 (LCSC #C19952136) — OUT OF STOCK (0), not purchasable; ref pricing 1+ $25.605 / 200+ $10.2171; US shipping quoted at checkout only. No bot-block.
URL: https://www.lcsc.com/product-detail/C19952136.html

## VERDICT
**H2 DOES reach C6 parity.** The anchor H2 price ($19.50/board 2-pack) is obsolete:
- Best: Nextronics 5-pack $32.49 FREE shipping = **$6.50/board** — exactly the C6 5-pack $32.48 level. Tier pricing even beats C6: $26.09/pack for ≥3 packs = $5.22/board.
- Runner-up: SaiHuaSi 5pcs $29.69 + $5.71 shipping = $35.40 ($7.08/board).
- Caveats: Nextronics is a thin store (rating 5.0 but 1 review, 6 sold); delivery Oct 25–30 from China (vs Newegg C6 domestic).
- ESPHome fit: native Zigbee component supports ESP32-H2 (ESP-IDF) since ESPHome 2026.5.0; router mode (router: true) available. H2 = NO WiFi radio — no WiFi OTA/API fallback; config changes need reflash + re-pair in ZHA/Z2M, device shows "offline" in ESPHome dashboard.
- Recommendation: the chip choice genuinely reopens on price. C6 keeps WiFi fallback + easier OTA; H2 is the cleaner Zigbee-only chip at equal money. Gustavo's call.
