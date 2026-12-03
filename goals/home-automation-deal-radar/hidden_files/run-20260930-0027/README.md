# Run 2026-09-30 00:27 CDT — sweep summary (FB + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set A; ERV rotation: "heat recovery ventilator")

Raw JSON per query in `fb/`.

Zero-result queries (genuine empty `data[]`, not errors): Fantech ERV, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P.

Hits, all rejected:
- CR02 ball valve (15 hits): all manual valves — Milwaukee Valve Co 2" brass $10 Whiting (manual, not motorized), Grainger 3/4" manual lot $75 Highland IN, butterfly valve $50 Countryside, assorted manual brass/CPVC/Apollo $25-$500 — none motorized. Reject all.
- Motorized damper (1 hit): "MOTORIZED DAMPER 36'' NEW" $280, Des Plaines — commercial 36" size, over ~$150 used / not residential. Reject (commercial damper category).
- Zigbee door sensor (3 hits): Genie Safe-T-Beam garage safety sensors $30 South Elgin + 2 car listings — keyword noise. Reject.
- Heat recovery ventilator (4 hits): drum ventilator fan $100 Chicago, heat pad $20 Bridgman MI, sauna blanket $400 Wanatah IN, Honeywell space heater $20 Milwaukee — keyword noise. Reject.
- ThirdReality smart plug (14 hits): all WiFi — Amazon/Kasa/Wemo/BN-LINK/Linkind Matter/TP-Link collection/LED strip $5-$100. Mundelein 4-pack (2615597768880464) already checked-and-rejected (WiFi, protocol unstated). No Zigbee energy-monitoring plugs. Reject all.
- Zigbee temperature probe (10 hits): INKBIRD/thermocouple/meat-probe/thermometer/medical monitor noise $9-$220. No Zigbee DS18B20. Reject all.
- 24VAC transformer (10 hits): retail-ish ($15-$100). Morton Grove $10 (2086127748654228) already checked (115VAC doorbell-type, ambiguous). New Lenox "18VAC box of 17" $40 — 18VAC phone-type, not 24VAC HVAC. Honeywell 24VAC listings $20 Glendale Heights/Naperville ≈ retail, no steal pricing. Reject all.
- Z-Wave relay (2 hits): Zooz ZEN16 $40 Cudahy (70 mi) — already rejected (above new retail $35.95); Eaton RF9601DSG $41 Caledonia — known FP, rejected. Reject both.

No Keen vents listed. No detail-verification candidates.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect to login.aliexpress.com/sync_cookie_read.htm = cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

**No qualifiers.** Raw findings in `ebay/ebay-findings.md`.
- 12 queries (5 watch re-checks + 7 target sweeps).
- Watch: MSV00010 (272602802091) 16th consecutive unverifiable run (item-ID search returned zero results) — carried at $38.68/Best Offer; SKOPOS 397219654094 back in index, price still unverifiable; lead 204869049610 (coolo Tuya 24GHz mmWave) absent 7th consecutive run — kept as lead; lead 146261711152 CONFIRMED STILL DEAD ($54.75=$13.69/unit, out of stock, seller away until Oct 24, Sri Lanka + import fees, over $10 cap); Akamatis 397024377278 still DELISTED (absence confirmed).
- Sweeps: Keen vents — no buyable listings (POWERSCALE booster only); TS0601/TS0222 lux — zero site results; probes — bare cables only; SNZB-06P retired $22.99 single / $54.99 3-pack (already reported 2026-09-26, superseded — not re-reported); plugs — only non-qualifiers (S40ZBTPB Lite, Sercomm 5-pack, Kasa KP125M, SONOFF S31 WiFi, SZ-ESW02 lot, Emporia CT monitor); ball valve — Atlantic SS $74.95 (over $35 cap), Belimo non-spring-return (reject), ISLY-IVA DN10 3/8" $38.99 (wrong size + over cap).
- ERV rotation this run ("heat recovery ventilator"): Ventika Solo 100 Plus 230V Poland (reject); RenewAire BR130 used $400 + $153.59 ship = $553.59 all-in (known, over ~$150 cap); rest keyword noise. **Next run rotates to "Broan ERV".**

## Run verdict

**No new qualifiers this run.** Seen list: appended FB + AliExpress note (`appended_20260930_0027`) and eBay note (`appended_20260930_0027_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"Broan ERV"**; next query set: **B**.
