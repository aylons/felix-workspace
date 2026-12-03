# Run 2026-09-27 06:27 CDT — sweep summary

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 queries — delegated, completed 06:29 CDT

Zero qualifying candidates. Raw JSON per query in `fb/`.

Zero-result queries: fantech, lux, mmwave, plugs, ballvalve, aranet.
Checked-and-rejected (false positives / already-reported): Howeall WiFi booster fan $76 Milwaukee (not a Keen vent, WiFi); bella PRO air fryer (RenewAire false positive); ZEN wall art (Zooz false positive); Invensys actuator $19 Glenview (already reported 1605207151183257); Airthings Mini $20 Alsip (already reported 1687468749022591); pet air tag / air pump / Coke canisters.

**FB verdict: nothing new qualified this run.**

## eBay — browser sweep, completed 06:34 CDT

**NEW QUALIFYING:**
- SONOFF SNZB-06P, item 127897863660 — $15.00 + $6.88 FedEx Ground Economy = **$21.88 all-in** (cap $22). New; LunaJAR 100% (411), 272 sold, Aberdeen MD. Zigbee 3.0, ZHA/Z2M. → reported, added to seen list as `ebay:127897863660`.

**Flagged lead resolved:** item 406125834553 confirmed live — $17.99 + $5.00 = $22.99 all-in single, over cap; "buy 4+ at $16.91" tier NOT visible on live page; coupon SONOFFFALL26 (5% off, exp Oct 8) → $22.09, still over. Watch-list retired.
**No new:** Keen vents (only over-cap or parts-only), ThirdReality 3RSP02028BZ ≥$18.07, Zooz ZEN17 cheapest $43.95+$8.95, RenewAire EV130-AH used $459.99+freight (over $150 used cap), Fantech ≥$758.88, no ESP32+MAX485 set. Machinerybazaar open-box "2Wire Auto Return SS 1/2in" at $25.55 all-in — NC status unconfirmed, not reported.

## AliExpress (signed-in) — browser sweep, completed 06:37 CDT

**NEW QUALIFYING:**
- SONOFF SNZB-06P, item 3256812499653542 (AEVYVKV, 95.4%, 10,000+ sold, 998 available) — single $14.90, **4-pack $55.09 = $13.77/unit**, free shipping ("Shipped by AliExpress", over $10 threshold), delivery Sep 30–Oct 11. Zigbee 3.0, ZHA/Z2M. → reported, added to seen list as `aliexpress:3256812499653542`. Beats prior verified best $21.89 and the eBay 3-pack $18.33/unit.

**Verified, rejected:**
- Lux: 3256807897091013 ($7.79) and 3256812346952783 ($10.29) still don't state the 0–100k range; 1005008235484533 is a 404; "TS0222" search returned only unrelated items.
- Zigbee DS18B20 complete probes: 3256812555746790 ($7.22) and 3256812609607586 ($8.83) both require a Tuya Zigbee gateway, explicitly NOT supported on ZHA/Zigbee2MQTT → protocol-rejected.
- CR02 brass valve 3256810013652759: CR02 variant $21.24 + $13.37 shipping = $34.61 all-in, but **BSP thread** (spec requires NPT) → rejected on thread standard.
- MAX485 module 3256808071939310: $1.22 confirmed, only 7 left — all-in still over the $1.50 re-order gate. No action.
- Old SNZB-06P lead 1005006252241967: dead (404).

**Overall verdict: 2 new qualifying finds (both SNZB-06P), both reported. Seen list + deal log + watch list updated.**
