# eBay sweep — 2026-09-28 06:27 CDT

All-in = item price + shipping only (no sales tax on eBay for Gustavo). Read-only; nothing bought, nobody messaged.

## NEW QUALIFYING FINDS

None this run. No item under cap, exact-model-verified, with a working HA integration path appeared on eBay.

## Per-category results

1. **Keen Home Smart Vent (4"x10"/4"x12")** — nothing live in 4x10/4x12. Only hit: POWERSCALE B410 4"x10" booster-fan vent (item 327088896428, $49.99 + $6.07 ship, North Port FL) — NOT a Keen vent (register booster fan, no Zigbee zone control) → REJECT. Keen Home remains defunct (used is the only channel); keep sweeping.
2. **Tuya TS0222 / TS0601 illuminance 0–100,000 lux** — zero eBay listings surfaced; search returned only Z2M docs. Stays an AliExpress-side hunt (TS0222 `_TZ3000_hy6ncvmw` is 0–100k lux per Z2M device request #1320, but its AliExpress listing 1005008235484533 is delisted).
3. **Zigbee DS18B20 probe (≥1 m lead)** — only bare probes: item 397463954620 (€2.24 ≈ $2.55 + $7.96 SpeedPAK ship, 1–3 m lead options, no Zigbee head) and item 364903334227 (probe-only). REJECT (no Zigbee).
4. **Tuya TS0201 / Sonoff SNZB-02D puck** — eBay SNZB-02D singles $20.99+ (eBay Sonoff sensor search page; PicClick CA shows $15.99+), 2-pack $29.99 — all over the $4–7 target. Need already satisfied (AliExpress $5.98 puck in Processing). Not qualifying.
5. **mmWave presence (SNZB-06P / ZY-M100-S)** — item 406125834553 re-priced via search crawl (5h-old): $17.99 + $5.00 ship = **$22.99 all-in**; coupon SONOFFFALL26 ($17.09 w/ coupon) → $22.09 all-in — still over the $22 cap. Watch retired unless it drops. px-smarthome item 296606508772 (in seen list): 3-pack tiers ~$50+/unit — way over. NOTE: SNZB-06P plan superseded by the tiered Wenzhi M100 hunt; only exceptional steals would be reported.
6. **Power-monitoring Zigbee plugs 15A US (TS011F / ThirdReality 3RSP02028BZ)** — no qualifying hits:
   - TS011F search returned only Z2M/Hubitat driver docs — no live eBay listings.
   - ThirdReality 3RSP02028BZ on ebay.ca (item 389188082191): $18.27 + $27.74 international ship, "last one" — massively over the $10 cap. Amazon 4-pack (B0BPY5D1KC) remains the retail reference.
7. **Motorized ball valve 1/2" NPT NC auto-return (max $35)** — Atlantic Valves 1/2" SS NC 2-wire (item 292940254723) $74.95 free ship — exact criteria family but over cap (already known). No new qualifying valve this run.
8. **ESP32-C3 SuperMini + 3.3V-native SP3485/MAX3485** — eletechsup item 376537132138 ("RISC-V SOC Wi-Fi BLE Development Board ESP32 C3 Super Mini RS485 Relay Module") confirmed to exist via search crawl (brand: eletechsup, updated Sep 22) but still NO price in crawl data — price remains unverified. AliExpress SP3485 module ($1.88, 7 left) remains the reference path.
9. **ERV/HRV (rotation: "Broan ERV")** — no qualifying unit. Only eBay hit: unbranded single-room wall-mount ERV/HRV (item 375557167096), $379.99 + $189.99 ship from China — ENDED Sep 18 (seller error) and over cap anyway. SupplyHouse Broan B210E75RT 210 CFM AI Series is retail, not eBay. Next run rotation: "Panasonic ERV".
10. **Complementary: dampers / zone boards / 24VAC transformers / multi-channel relays** — nothing on eBay at steal pricing:
    - Dampers: DuroZone 6" NSPRD024-6NC $79.98, Honeywell ARD6TZ 6" motorized $50.00 BIN (PicClick aggregate, ~3wk-old crawl), iO MD-14 14" $89.99, HOYME 6" $74.59 — all around retail or stale-crawl; secondary category anyway (smart vents are primary). The ARD6TZ at $50 is a near-miss worth one future look if it relists fresh.
    - Zooz ZEN17: nothing on eBay (Radwell "ZEN17" hit is an industrial overload relay, unrelated).
    - Multi-channel Zigbee relays: no eBay listings surfaced (Alibaba/Alibaba-style hits only).

## Passive radar

No genuine steals (≥~half typical new retail) with a verified HA path surfaced this run.

## Watch-list status updates

- **ebay:272602802091 (U.S. Solid MSV00010)** — live price re-verification BLOCKED again (item-page fetch: upstream RECV_TIMEOUT, 3rd consecutive run). Carry at last verified $38.68 new, free 2–4d shipping, Best Offer live (2026-09-28 00:27 CDT) — $3.68 over the $35 cap. Stays on watch. Supporting evidence this run: U.S. Solid's own variant table (via Amazon crawl) reconfirms MSV00010 = brass, 2-wire auto-return, NC — exact spec-family match.
- **ebay:376537132138 (eletechsup ESP32-C3 + RS485 combo)** — item-page fetch timed out; price STILL unverified after three runs. Listing confirmed live (updated Sep 22). Stays on watch.
- **ebay:397219654094 (SKOPOS LD2450 + ESP32-C3)** — item-page fetch timed out; price STILL unverified. Stays on watch.
- **ebay:397024377278 (Akamatis v2.1 presence)** — item-page fetch returned upstream http 500 "Page not found"; last run's item-ID search also returned zero results. Treat as DELISTED; future runs should check via item-ID search only.
- **ebay:406125834553 (SNZB-06P)** — retired; only re-add if all-in drops below $22 (currently $22.99, $22.09 w/ SONOFFFALL26 coupon expiring Oct 8).

## Run evidence notes

- eBay item-page fetch (browser.open) failed on ALL four watch-list items this run with upstream transport timeouts (Akamatis additionally 500/page-not-found). Per transport-failure guidance, not retried. All prices above are search-crawl snapshots; last-crawl timestamps noted per result.
- Queries run via browser.search (independent requests, not item-page fetches): Keen vent, MSV00010 valve, SNZB-06P, Broan ERV, ZEN17, TS011F plug, ESP32-C3 RS485, SNZB-02D, TS0222 lux, DS18B20 probe, dampers, ThirdReality 3RSP02028BZ, 4ch Zigbee relay. 13 queries, 2026-09-28 ~06:29–06:40 CDT.

Nothing reported to the user chat (mode rules: silent when nothing qualifies).
