# Run 2026-09-28 15:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set B)

Raw JSON per query in `fb/`.

Zero qualifying candidates:
- ESP32-C3-SuperMini (0): no results.
- Keen Home Smart Vent (1): Howeall WiFi booster $76 (72 mi) — known FP (WiFi, not Keen).
- RenewAire (2): Porsche 911 air filter $75 (29 mi); ProVia fiberglass door $2,850 (31 mi) — noise.
- heat recovery ventilator (3): heating pad, sauna blanket, space heater — noise.
- Zigbee light sensor 100000 lux (0), human presence 24GHz (0), Zigbee DS18B20 probe (0), Zigbee power monitoring plug (0): no results.
- U.S. Solid 1/2 brass valve (8): all noise (Dodge trucks, gas engine, anvil, PTO light, whistle valve).
- motorized damper (1): 20"&36" NEW damper $175 (13 mi) — commercial size, not a steal; rejected.
- zone control board (15): mostly furnace/refrigerator/appliance control boards — noise. Honeywell HZ322 TrueZONE panel + THM4000R wireless, $120 used (19 mi) — not ~half retail; rejected.
- door window sensor (14): GE SmartHome Door/Window Sensor NEW $8, Bolingbrook IL (30 mi, id 3186605708212961) — VERIFIED via listing details: GE 319.5 MHz proprietary (Interlogix), works with GE SmartHome security panels, NOT Zigbee/Z-Wave. HA path would need an RTL-SDR + rtl_433 (Gustavo has no SDR in his setup); single unit, not a bundle. REJECTED — not a clean HA path, logged so future runs skip re-verification. Shelly Door/Window 2 (1803540160821682) — already checked-and-rejected 2026-09-28 12:27 run; skip. Garage-door safety beams ($10 Chamberlain, $30 Genie) — not HA door/window sensors. Rest: draft stoppers, doors, sealant, storm doors — noise.

Verdict: no new qualifiers on FB; no new listing IDs worth detail-verification beyond the GE sensor (done). Known FPs unchanged.

## eBay — delegated subagent, completed ~15:30 CDT

**NEW QUALIFYING FINDS: none.** Raw findings in `ebay/ebay-findings.md`.
- Discovery this run: web search against eBay-indexed listings (browser.open on ebay.com returned HTTP 500, blocked by platform rules — not retried). Coverage weaker than a true search snapshot; item pages still 403.
- Keen Home Smart Vent 4x10/4x12: no live listing (community consensus: remaining stock goes at outrageous prices).
- TS011F plugs, lux sensors, probes, ≤$35 valves, ZEN17: nothing qualifying.
- Near-miss lead (NOT reported): Tuya 24GHz mmWave Zigbee presence, **$15.99 BIN**, eBay item 204869049610 (seller "coolo", new) — under $22 cap BUT model unconfirmed as ZY-M100-S, listing admits variants are "motion detection only", new seller → unverifiable; kept as lead, not reportable.
- Watch items: MSV00010 (272602802091) — 6th consecutive unverifiable run, carried at $38.68/Best Offer; eletechsup 376537132138 (indexed, price unverifiable); SKOPOS 397219654094 (indexed, price unverifiable, stale crawl); Akamatis 397024377278 — remains DELISTED.
- Notable rejects: Atlantic Valves 1/2" NPT SS auto-return $74.95 (2.1× cap); RenewAire Breeze BR130 used $400+$153 ship (2.7× over, and HRV not ERV); POWERSCALE booster fan (not Zigbee); Tuya WiFi EU plugs; probe-only DS18B20s; Blue by ADT (no HA path).

## Run verdict

**No new qualifiers this run.** Seen list: appended checked-and-rejected notes (GE 319.5 MHz sensor FB; Tuya 24GHz eBay lead 204869049610). Watch carried forward unchanged. Next ERV rotation query: **Panasonic ERV**.

## AliExpress — single probe

- Single quick probe: curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in, under $10 cap) → HTTP 302 to login.aliexpress.com/sync_cookie_read.htm = cookie/bot wall. Per protocol: carried at last-verified values, no further attempts this run.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; Gleco probes protocol-rejected (Tuya-gateway-only, no ZHA); TS0222 B (1005007877339487) unverified.

## Run verdict

**No new qualifiers this run.** Seen list: appended checked-and-rejected notes (GE 319.5 MHz sensor FB; Tuya 24GHz eBay lead 204869049610). Watch carried forward unchanged. Next ERV rotation query: **Panasonic ERV**.
