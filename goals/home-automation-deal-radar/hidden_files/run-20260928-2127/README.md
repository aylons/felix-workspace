# Run 2026-09-28 21:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set B + door/window sensor; ERV rotation: "energy recovery ventilator")

Zero-result queries: Broan ERV, mmWave Zigbee, Zigbee power monitoring plug, Zigbee DS18B20 probe, ESP32-C3.

Checked-and-rejected:
- energy recovery ventilator ($300 cap, 2): glass-block ventilator $40 Chicago; Panasonic WhisperChoice bath fan $180 Plainfield — not ERVs.
- heat recovery ventilator ($150 cap, 2): heating pad / space heater — keyword noise.
- Keen Home Smart Vent ($85 cap, 1): Howeall WiFi register booster $76 Milwaukee — WiFi, not Keen (known FP pattern).
- Zooz ZEN17 ($36 cap, 1): "ZEN Wall Art" decor — keyword noise.
- 1/2" motorized ball valve NPT ($35 cap, 1): GHM Pneumatics 4V210-08 solenoid $10 Oak Lawn — solenoid + 1/4" NPT + 110V coil.
- Tuya temp humidity ($7 cap, 1): wood clock with temp/humidity $5 Chicago — not a Zigbee puck.
- door window sensor ($12 cap, 13): GE 319.5MHz $8 Bolingbrook (3186605708212961) — already rejected, not re-verified; rest is window-hardware noise.
- Zigbee light sensor ($12 cap, 9): motion-sensor LED night lights / UV nail lamp — no TS0601 lux sensors.

No marginal candidates; no detail fetches needed.

## eBay — subagent (web-search index; item pages still bot-walled, single probe RECV_TIMEOUT)

No new qualifiers. Near-misses / leads:
- 146261711152 — Zigbee Smart Plug 4 Pack, real-time energy monitoring, 15A US (unbranded AMZ-B0BPY5D1KC, seller joined Jan 2024, 633 fb) — spec matches, PRICE UNVERIFIABLE (snapshot had no price, item page blocked). Strongest unverified lead of this run; re-check when verification is possible. https://www.ebay.com/itm/146261711152
- 406125834553 — SONOFF SNZB-06P new, $17.99 + $5.00 = $22.99 all-in (coupon → $22.09) — over $22 cap; plan superseded by Wenzhi M100 anyway.
- 326899069713 — 5x Sercomm SZ-ESW02 Zigbee plugs $18.99/OB — on/off only, no monitoring evidence; excluded.
- 292940254723 — Atlantic Valves 1/2" NPT SS NC auto-return potable $74.95 — spec-perfect, way over $35 cap; confirms US floor high.
- Keen Home: zero listings; register booster 327088896428 rejected (non-Zigbee).
- DS18B20: only bare probes, no Zigbee. TS0201/TS0601: no Zigbee listings. ERV: Broan = nothing; Panasonic = exhaust fans only. ZEN17/relays/transformers/dampers: nothing.

Watch: MSV00010 (272602802091) did NOT surface in this run's index — cannot confirm still live; carried at $38.68/Best Offer (over cap). eletechsup 376537132138 still indexed, price unverifiable. SKOPOS 397219654094 absent this run. Akamatis 397024377278 still delisted. Lead 204869049610 (Tuya 24GHz mmWave $15.99–$18.04) absent this run — kept as lead.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug) → _____tmd_____/punish secdata bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88.

Next ERV rotation query: "RenewAire".
