# eBay sweep — 2026-09-28 03:27 CDT

All-in = item price + shipping only (no sales tax on eBay for Gustavo). Read-only; nothing bought, nobody messaged.

## NEW QUALIFYING FINDS

None this run. No item under cap, exact-model-verified, with a working HA integration path appeared on eBay.

## Per-category results

1. **Keen Home Smart Vent (4"x10"/4"x12")** — nothing live in 4x10/4x12. eBay air-vent browse pages show only generic fan/booster vents (POWERSCALE B410 etc.) and used Keen inventory remains only the size-rejected 6x10/6x12 lot (item 206570600965, DO NOT re-report).
2. **Tuya TS0601 / TS0222 illuminance 0–100,000 lux** — zero eBay results for TS0222/TS0601 illuminance listings. Stays an AliExpress-side hunt.
3. **Zigbee DS18B20 probe (≥1 m lead)** — only bare DS18B20 probes (item 397463954620, 364903334227 — probe-only, no Zigbee head). REJECT (no Zigbee).
4. **Tuya TS0201 / Sonoff SNZB-02D puck** — Sonoff SNZB-02D listings present (item 295591711626, 298446968779) but no sub-$7 pricing visible in crawls; SNZB-02P at $12.99/ea. Already-satisfied need (AliExpress $5.98 puck in Processing). Not qualifying.
5. **mmWave presence (SNZB-06P / ZY-M100-S)** — item 406125834553 re-priced: $17.99 + $5.00 ship = $22.99 all-in (bulk $16.99/ea tier; coupon SONOFFFALL26 brings $17.99→$17.09 list… coupon math earlier showed $22.09 all-in) — still over the $22 cap. Watch-list status unchanged (retired unless price drops). Note: the SNZB-06P plan itself is superseded by the Wenzhi M100 tiered hunt.
6. **Power-monitoring Zigbee plugs 15A US (TS011F / ThirdReality 3RSP02028BZ)** — no qualifying hits:
   - Sercomm lot of 5 Zigbee plugs (item 365724352049), $32.99 free ship ($6.60/unit) — on/off only per item specifics, NO energy monitoring → REJECT.
   - Unbranded "ZigBee Smart Plug 4 Pack with Real-Time Energy Monitoring, 15A" (item 358202711086), $54.59 from Vietnam = $13.65/unit → over $10 cap.
   - ThirdReality "smart switch" 4-pack open box (item 820116914094), $80 + $7.90 ship — wall toggle/rocker switches, not plugs, and ended Sep 16 anyway.
7. **Motorized ball valve 1/2" NPT NC auto-return (max $35)** — watch item ebay:272602802091 (MSV00010, $38.68 all-in, Best Offer): live price re-verification BLOCKED again this run (item-page fetch failed with upstream timeout; direct item-ID search returned only an unrelated excavator part, so no price evidence available). Assume $38.68 / still over cap; stays on watch. Atlantic Valves 1/2" SS NC 2-wire (item 292940254723) $74.95 free ship — exact criteria family but over cap. No new qualifying valve.
8. **ESP32-C3 SuperMini + 3.3V-native SP3485/MAX3485** — eletechsup "ESP32 C3 Super Mini RS485 Relay Module" (item 376537132138) surfaced, but no price in crawl data; price still unverified. AliExpress SP3485 module ($1.88, 7 left) remains the reference path.
9. **ERV/HRV (rotation: RenewAire)** — only hit: RenewAire Breeze BR130 HRV used (item 297653300478), $400.00 + $153.59 shipping, Rochester NY — massively over the $150 used cap. No qualifying unit.
10. **Dampers / zone boards / 24VAC transformers / ZEN17 relays** —
    - Zooz ZEN17: nothing on eBay (only a Renogy Zigbee relay $13.49+$4.50 — not a ZEN17, single-channel, not qualifying).
    - 24VAC 40VA transformers: Mars 50302 new $39.87 free ship; FATKITT 40VA $34.99 OBO; used Dormeyer $15.00+$9.20=$24.20. Used Dormeyer is cheap-ish but a 40VA chassis transformer is a commodity part — not a genuine steal (~$15 new retail at supply houses), per passive-radar bar.
    - Motorized dampers/zone boards: no new live candidates this run.
11. **Akamatis 397024377278 / SKOPOS 397219654094 re-check** — Akamatis "Human Presence Sensor v2.1 for HA, WiFi (LD2410C or LD2401)" (397024377278): eBay item-ID search returned no results — listing may be ended/re-listed. SKOPOS (397219654094): specs confirm LD2450 + ESP32-C3 SuperMini, USB-C, ESPHome-friendly, seller akamatis 4.9★/209 — but NO price appeared in any crawl; price still unverified. Keep on watch for a price-verifiable run.

## Passive radar

No genuine steals (≥~half typical new retail) with a verified HA path surfaced this run. Near but not qualifying: Sercomm Zigbee 5-pack plugs at $6.60/unit (no power monitoring, fails spec).

## Watch-list updates (carry to next run)

- ebay:272602802091 (MSV00010) — re-check price; still over cap on last confirmed read; Best Offer live.
- ebay:376537132138 (eletechsup ESP32-C3 + RS485 combo) — verify price once item-page fetches work.
- ebay:397219654094 (SKOPOS LD2450 + ESP32-C3) — verify price; ESPHome HA path is valid.
- ebay:397024377278 (Akamatis v2.1) — search returned no results; treat as possibly delisted, confirm next run.
- ebay:406125834553 (SNZB-06P) — retired unless price drops below $22 all-in.

Run evidence: eBay item-page fetch (browser.open) blocked this run via upstream timeout; all prices above are from search-crawl data (last crawl timestamps noted per result).
