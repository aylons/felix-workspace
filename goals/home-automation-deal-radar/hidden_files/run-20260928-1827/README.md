# Run 2026-09-28 18:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set A + door sensor; ERV rotation: "Panasonic ERV")

Raw JSON per query in `fb/`.

Zero qualifying candidates:
- Fantech ERV (0), Panasonic ERV (0), Tuya Zigbee illuminance (0), SNZB-06P (0): no results.
- Keen Home Smart Vent (1): Howeall WiFi booster $76 (72 mi) — known FP (WiFi, not Keen).
- motorized damper (1): 20"&36" NEW damper $175 (13 mi) — commercial size, not a steal; rejected (same as 15:27 run).
- ThirdReality smart plug (14): all WiFi plugs (Amazon, Wemo, Kasa, Geeni) — noise; Mundelein 4-pack $10 known checked-and-rejected (generic WiFi).
- Zigbee temperature probe (15): INKBIRD dual probes $40 (non-Zigbee), meat/thermocouple probes, temp controller — noise.
- Z-Wave relay (2): Zooz ZEN16 $40 Cudahy WI (70 mi) — known, above $35.95 new retail; Eaton RF9601DSG $41 switch, not a steal.
- CR02 ball valve (15): all MANUAL plumbing ball valves ($4–$300) — noise, no motorized valve.
- 24VAC transformer (10): $20 listings ≈ retail (Honeywell 40VA); "18VAC box of 17 $40" is 18VAC not 24VAC; JOYLIT 24V DC LED driver $15 not a transformer. No steal.
- door window sensor (14): GE 319.5 MHz $8 Bolingbrook — already checked-and-rejected (proprietary, no HA path); Shelly Door/Window 2 lot — already checked-and-rejected (WiFi, not half-retail); Hive Sensor Starter Pack $50 La Grange Park — Zigbee-compatible but cannot verify ~half-retail, not reportable; Shelly IoT bundle $40 Chicago (6 WiFi bulbs + DW2 + relay) — WiFi bulbs not wanted, borderline value, not reportable per "when in doubt, stay silent". Garage-door safety beams, draft stoppers, casing, sealant — noise.

Verdict: no new qualifiers on FB; no new listing IDs worth detail-verification. Known FPs unchanged.

## eBay — subagent, completed ~18:31 CDT (web-search discovery; item pages still bot-walled, browser.open ebay.com HTTP 500)

No new qualifiers. Full findings in `ebay/ebay-findings.md`.
- SNZB-06P 3-pack (296606508772, seller mnxk5939) now has snapshot pricing: $54.99/3-pack ≈ $18.33/unit free ship — under $22 cap but already in reported_ids (2026-09-26) and superseded by Wenzhi M100 hunt; not re-reported.
- Watch: MSV00010 (272602802091) 7th consecutive unverifiable run — carried at $38.68/Best Offer (manuals confirm USS-MSV000 1/2" auto-return series exists; NC must be confirmed with seller before any buy); eletechsup 376537132138 + SKOPOS 397219654094 indexed, prices unverifiable; Akamatis 397024377278 stays DELISTED. Lead 204869049610 (Tuya 24GHz mmWave $15.99–$18.04 BIN, new seller) still model-unconfirmed — not reportable.
- ERV rotation "Panasonic ERV": no ERV units on eBay (only exhaust fans). Intel: Panasonic discontinued FV-10VE2/H (Jul/Aug 2026), replaced by FV-11ES1 — watch used FV-10VE2/H and FV-06VE1 WhisperComfort for clearance pricing.
- Notable rejects: Sercomm Zigbee 5-plug lot $6.60/unit (no energy monitoring per item specifics); out-of-stock $54.75 Zigbee monitoring 4-pack (over cap); POWERSCALE booster fan (not Zigbee); Ecobee WiFi 2-pack (wrong protocol); ADT sensors (proprietary).

## AliExpress — single probe

- Single quick probe: curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried $9.41 all-in) → _____tmd_____/punish secdata bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; TS0222 B lux (1005007877339487) unverified; Gleco probes protocol-rejected.

Next ERV rotation query: "energy recovery ventilator".
