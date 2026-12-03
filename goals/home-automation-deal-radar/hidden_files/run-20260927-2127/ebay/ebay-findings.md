# eBay sweep findings — 2026-09-27 21:27 CDT run

Read-only; nothing reported this run. All prices all-in = price + shipping (no tax on eBay for Gustavo).

Note: browser_open to eBay item pages is currently failing with upstream transport timeouts (RECV_TIMEOUT from the fetch tier) — live item-page verification was impossible this run. All prices below come from search-crawl snapshots, so nothing could be promoted past "watch" status this run.

## 1. Keen Home Smart Vent 4x10/4x12 (hard max $85)
- POWERSCALE 4x10 booster register fan, new, $49.99 + $6.07 = $56.06 (item 327088896428) — FAIL: not Keen Home, corded booster fan, no Zigbee.
- No live Keen 4x10/4x12 listings under cap surfaced. Watch-list: Keen 4x10 new $99.87 — over cap, no change.

## 2. Residential ERV/HRV (new/sealed ≤$300, used ≤$150; reject commercial)
- RenewAire Breeze BR130 HRV, used, $400 + $153.59 = $553.59 (item 297653300478, Rochester NY) — FAIL: over the $150 used cap. Unchanged.
- No Fantech ERV listings; no Broan ONE BLP150E75NS-PC relist; Panasonic hits were bath exhaust fans (FV-0511VF1 etc.), not ERVs — FAIL (not heat/energy recovery).

## 3. SNZB-06P / Tuya ZY-M100-S mmWave (max $22 all-in)
- Item 406125834553 (single SNZB-06P, Whippany NJ): $17.99 + $5.00 ship = $22.99; 5% coupon (SONOFFFALL26) → $22.09 — still OVER $22 cap. Price-verification of the "buy 4+ at $16.91/ea" bulk tier impossible this run (page fetch failing). Watch-list status unchanged.
- 1/3-pack listing (item 296606508772) already in seen list.
- Incidental passive candidates (no verifiable price — fetch failing): Akamatis "Human Presence Sensor v2.1 for Home Assistant, WiFi (LD2410C or LD2401)" — ESP32-C3 based, ESPHome, US-made, item 397024377278; and "SKOPOS" LD2450 + ESP32-C3, item 397219654094. WiFi/ESPHome = valid HA path (no Zigbee needed). Price unknown → not reportable; flag for a browser-enabled re-check.

## 4. Zigbee 15A US power-monitoring plugs (max $10 all-in)
- Sercomm lot of 5 Zigbee plugs, $32.99 free ship (item 365724352049) — FAIL: item specifics on/off + power indicator only, no W/A/V/kWh monitoring.
- Sonoff S40ZBTPB Lite ($12.99, Bordentown NJ) — FAIL per note: no energy monitoring (S31-line Lite), and over cap anyway.
- Tuya 4-packs with real-time energy monitoring: $54.59–$54.75 (~$13.65/ea), ships Vietnam/Sri Lanka, seller-away — FAIL on price/cap.
- Nothing under cap.

## 5. Motorized ball valve 1/2" NPT, NC auto-return (max $35 all-in)
- Watch-list re-check (U.S. Solid MSV00010, item 272602802091, $38.68 all-in, Best Offer): ITEM-PAGE FETCH FAILED again this run (transport timeout, same as 18:27 run's http 500). Price drop / Best Offer viability still unverifiable. **Kept on watch list** — not reportable this run.
- No new under-cap U.S. Solid/CR02/CR03 1/2" NPT N/C candidates surfaced via search.

## 6. ESP32-C3 SuperMini + 3.3V RS485 (set $5–8 all-in)
- eletechsup "ESP32 C3 Super Mini RS485 Relay Module" (item 376537132138): relay module, not a TTL-to-RS485 module; previously noted $9.99 shipping — FAIL.
- No SP3485/MAX3485 3.3V RS485 modules found on eBay via search this run. Nothing under cap.

## 7. Zooz ZEN17 multi-relay (steal ≤~$17)
- No eBay results this run. Nothing.

## 8. Passive radar (steals ≈ half retail or better)
- Nothing found.

## Watch-list status (carried)
- 272602802091 (U.S. Solid MSV00010 ball valve): unverifiable two runs in a row — re-check next run (needs live page fetch).
- 406125834553 (SNZB-06P single): over cap at $22.09 best-case; bulk tier needs live verification.
- Keen 4x10 new $99.87: over $85 hard max — no change.
- Akamatis LD2410C/LD2450 ESPHome presence sensors (items 397024377278, 397219654094): new candidates for the tiered mmWave hunt; price unverified — needs browser re-check.
- No new seen-list additions this run.
