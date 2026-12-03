# Zigbee Color Bulb Cross-Marketplace Sweep — 2026-11-10

REPORT-ONLY sweep. No purchases, no cart adds, no seller messages.
Channels: AliExpress, Alibaba, Temu, Banggood, LCSC, eBay, Facebook Marketplace.

## Spec (all points required)

- A19, E26 base, US 120V
- Zigbee 3.0, full color + tunable white (RGBCW), ~2700–6500K, ≥800 lm class
- Zigbee2MQTT-supported, verified model/fingerprint (zigbee2mqtt.io / blakadder)
- Acts as a Zigbee router (Sengled Zigbee excluded — end devices)
- Local control in Home Assistant, no cloud-only

## Benchmark

**THIRDREALITY Smart Color Bulb ZL1, model 3RCB01057Z** — 4-pack $29.99 = **$7.50/bulb**
(Amazon ASIN B0DHFSDV46 / THIRDREALITY direct).
Z2M: zigbee2mqtt.io/devices/3RCB01057Z.html — exposes color_temp, color_xy, color_hs; manufacturer manual confirms Zigbee repeater/router.
Pack math (Amazon/direct list prices): qty 6 = 4-pack + 2 singles ($11.99) = $53.97 ($9.00/bulb); qty 10 = 2×4-pack + 2 singles = $83.96 ($8.40/bulb); qty 16 = 4×4-pack = $119.96 ($7.50/bulb). Shipping to 60640 not yet checked on either storefront.

## Verdict

**No listing on any swept channel beats the ZL1 benchmark with a verified delivered price and verified Z2M support.** The only candidates that *could* beat it are price-unverified: AliExpress Tuya TS0505B A19 listings (need a live-browser, variant-selected check) and one Alibaba listing at $4.10–4.50/bulb *pre-shipping* (needs the seller to confirm the Zigbee model ID — Gustavo's own seller-contact step). Best-case saving if either pans out: ~$3/bulb before shipping/DDP, i.e. ~$30 at qty 10 — worth one follow-up check each, not a fleet decision yet.

## Ranked table — verified delivered $/bulb at qty ~10

| # | Listing | Channel | $/bulb (delivered) | Z2M evidence |
|---|---------|---------|--------------------|--------------|
| 1 | THIRDREALITY ZL1 4-pack ×2 + 2 singles | Amazon / direct | $8.40 at qty 10; $7.50 in 4-pack multiples | 3RCB01057Z on zigbee2mqtt.io; router per manual |
| 2 | Philips Hue White & Color A19, lot of 6 (mixed A19+BR30), used | eBay 147663933101 | $25.00 (conditional — A19/BR30 split unstated, some may be 650 lm) | Hue LCT/LCA family on zigbee2mqtt.io |
| 3 | Philips Hue White & Color A19 4-pack, sealed | eBay 227293517697 (all4homeUSA) | $33.75 | Hue LCT/LCA family; UPC 046677591878 |
| — | THIRDREALITY ZL1 single | eBay 406477290592 | $38.01 (reject on price) | 3RCB01057Z |

Note: eBay crawl copies were stale and shipping was rendered for other ZIPs (30025/85204), not 60640 — eBay delivered totals need a live-browser confirm, but the gap to the benchmark is so large (3–5×) that ZIP-level shipping differences cannot change the ranking.

## Conditional candidates (could beat benchmark — NOT verified)

### C1. AliExpress — Tuya TS0505B A19 bulbs (Girier / Zemismart / Aubess / generic)
- Z2M-verified *device family*: TS0505B_1 / TS0505B_3 on zigbee2mqtt.io — "Zigbee RGB+CCT light", exposes color_temp + color_xy; white-labels include Zemismart LXZB-ZB-09A; fingerprints _TZ3000_kohbva1f, _TZ3000_th6zqqy6, _TZ3210_bf175wi4. TS0505B is a router.
- Search snippets showed $4.26–$9.05, but AliExpress product pages return no usable content to text fetch (JS/Choice pricing) — **no delivered price could be verified**. Example item: 1005008833900225.
- Traps: most listings are E27-first (E26 variant must be selected/confirmed), ≥800 lm only on 9W+ variants, and mixed Wi-Fi/Bluetooth/Zigbee variant listings price the cheapest SKU in the headline.
- Follow-up: live browser (felix-browser profile, ship-to 60640, Zigbee + E26 + 9W+ variant selected) → delivered totals for 6/10/16.

### C2. Alibaba — Shenzhen Dans Opto-Electronic, A19 RGBWW Zigbee/Wi-Fi listing
- $4.10–4.50/bulb, MOQ 2, 943 sold. Pre-shipping totals: 6 = $24.60–27.00; 10 = $41.00–45.00; 16 = $65.60–72.00 (DDP/shipping NOT included).
- Not qualifying as listed: title conflates Zigbee + Wi-Fi variants; no Zigbee model ID, no lumens/CCT table on the listing.
- Would qualify IF the Zigbee variant reports as Tuya TS0505B (Z2M-supported). Per Gustavo's rule, seller confirmation is his step: ask for Zigbee (not Wi-Fi) variant, E26, 120V, 9W, ≥800 lm, model ID TS0505B or another ID already on zigbee2mqtt.io.

### C3. Alibaba — Shenzhen CGT, A19 Zigbee 9W (A19-E27-9W-RGB-HK)
- Spec sheet: A19, E26/E27, 100–265V, 850 lm, RGB 2700–6500K, 9W. $5.41–7.14, MOQ 1. Pre-shipping: 10 = $54.10–71.40.
- Not qualifying: no Z2M/blakadder entry found for that model ID; low end of price range may be the Wi-Fi variant.

### C4. Gledopto GL-B-008P (Pro), 12W RGB+CCT — Z2M-verified, loses on price/size
- Z2M: zigbee2mqtt.io/devices/GL-B-008P.html — 12W, E26/E27, 100–240V, 900–1100 lm, 2200–6500K, router.
- Alibaba tiers: $11.36 @ MOQ 50 — above benchmark, MOQ unusable for 6/10/16. Size Φ70×147 mm is A21-class, not true A19 — a fit caveat in small fixtures.
- Sold on Banggood (product p-1839696) and AliExpress, but no US delivered price was fetchable from either storefront. Even AliExpress's likely price would need to land under $7.50 delivered to matter.

## Channel notes

- **Temu:** zero Zigbee A19 listings found in fetched pages — everything surfaced was Wi-Fi (e.g. A19 E26 9W 800 lm Wi-Fi packs; one search-page price $6.61 with pack size unstated, so no per-bulb total could be verified). Temu prices also sit behind JS/app walls. Dead end for this spec.
- **LCSC:** sells no finished A19 smart bulbs — components only (LED emitters, modules/drivers, sockets). One line, no padding.
- **Banggood:** genuinely thin. Only Zigbee bulbs are GU10/E14/MR16 spots, downlights, strip controllers, plus the unfetchable Gledopto above. Its one priced spec-adjacent bulb (Moes ZL11405, $7.99) is a 540 lm puck, not A19 — reject.
- **Facebook Marketplace (Chicago 40 mi + shipping):** ZERO qualifying. No Hue color A19 singles/lots, no ZL1, no innr in range. Near-misses: Hue E12 color candles $40/bulb (wrong base, 450 lm); Hue Lightguide Edison $55; Hue Edison 4-pack $32.50/bulb (spec unstated); Hue white-only A19 $10/bulb (no color). Best rejects for context: Govee Wi-Fi color 4-pack $7.50/bulb (ties benchmark, wrong protocol), Feit Wi-Fi color 6-pack $4.17/bulb (Wi-Fi).
- **eBay:** no ZL1 4-pack listed; no innr AE 287 C-4 found at any price in this sweep (the previously known $68.74 listing did not surface); no IKEA TRÅDFRI color E26 US listings (white-spectrum only). Used Hue did not go cheap — nothing clean under $25/bulb.

## Best rejects (almost qualified)

| Listing | Price | Why rejected |
|---------|-------|--------------|
| Feit Wi-Fi color A19 6-pack, FB Marketplace (South Barrington IL) | $4.17/bulb | Wi-Fi only, cloud app |
| Govee Wi-Fi/BT color A19 4-pack, FB Marketplace (Schaumburg IL) | $7.50/bulb | No Zigbee — ties benchmark price, wrong protocol |
| Moes ZB-TDA9-RCW-E27 (AliExpress/EU channels) | unverified | E27-only, documented 230V version; no US 120V/E26 variant or exact Z2M fingerprint verified |
| NOUS P3Z / WOOX R9077 (EU retail comparators) | €13.99/2pk · €9.75 | E27, 220–240V — fail US spec |
| Gledopto GL-B-007P 6W | — | Z2M-supported but 500–550 lm |
| Linkind Zigbee A19 (ZL1000100-CCT) | — | Z2M-supported but tunable-white only, no color |
| Sengled Zigbee color A19 (E11-N1EA) | — | Z2M-supported but non-routing end device (standing exclusion) |
| Hue White / White Ambiance A19 (many, eBay + FB) | $10–25/bulb | No color |

## Suggested follow-ups (only if Gustavo wants to chase ~$3/bulb)

1. Live-browser AliExpress check of one TS0505B listing with E26 + 120V + Zigbee + 9W+ variant, ship-to 60640, totals for 6/10/16.
2. Alibaba Dans listing: seller question on model ID (Gustavo's step under his Alibaba rule).
3. Check THIRDREALITY direct + Amazon shipping to 60640 to finalize the benchmark's true delivered totals.
