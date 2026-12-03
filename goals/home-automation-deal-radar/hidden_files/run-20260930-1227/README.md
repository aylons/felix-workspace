# Run 2026-09-30 12:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set B; ERV rotation: "heat recovery ventilator")

Raw JSON per query in `fb/`.

Zero-result queries (genuine empty `data[]`, not errors): heat recovery ventilator, Broan ERV, mmWave Zigbee, SNZB-06P, Zigbee DS18B20 probe, Tuya Zigbee illuminance, Tuya temp/humidity Zigbee.

Hits, all rejected (all known FPs / noise, cross-checked against seen list):
- Keen Home Smart Vent (1 hit): Howeall Smart Quiet Register Booster Fan WiFi 6"x10" $76 Milwaukee — known FP (WiFi booster, not Keen, not Zigbee, wrong size). Reject.
- Zigbee power monitoring plug (3 hits): 3 computer monitors $15–$40 Tinley Park / Munster / Chicago — keyword noise. Reject.
- 1/2" motorized ball valve NPT (15 hits): all manual/gate/drain/solenoid valves + WaterCop 115VAC actuator $200 River Grove (over cap) + car listing + bubble balls — none motorized NC auto-return NPT. Reject all.
- Zooz ZEN17 (2 hits): ZEN16 $40 Cudahy (already rejected, over retail) + ZEN wall art $5 Wauconda — reject.
- ESP32-C3 (1 hit): 3pc SuperMini $10 DeKalb (already rejected — no MAX485, over set target, long drive). Reject.
- Zigbee door/window sensor (3 hits): Shelly Door/Window 2 lot (already rejected — WiFi) + 2 car listings — reject.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

**No qualifiers.** Raw findings in `ebay/ebay-findings.md`.
- 12 queries (5 watch re-checks + 7 target sweeps).
- Watch: MSV00010 (272602802091) 19th consecutive unverifiable run (item-ID search only unrelated excavator parts) — carried at $38.68 new/Best Offer; SKOPOS 397219654094 back in index, price still unverifiable (153-day crawl; noted WiFi, not a Zigbee target); lead 204869049610 (coolo Tuya 24GHz mmWave) absent 10th consecutive run — kept as lead; lead 146261711152 CONFIRMED STILL DEAD ($54.75=$13.69/unit, out of stock, seller away until Oct 24, Sri Lanka + import fees — over $10 cap); Akamatis 397024377278 still DELISTED (absence confirmed).
- Sweeps: Keen vents — no buyable listings (POWERSCALE B410 booster only, known FP); TS0601/TS0222 lux — zero site results; probes — bare cables only; SNZB-06P single dropped to $16.99 + $5 ship = $21.99 all-in, bulk 4+ $16.88/unit — still over ~$14/unit qualifier bar, plan superseded, not reportable; 3-pack $54.99 already reported/superseded; plugs — only known non-qualifiers (S40ZBTPB Lite, Sercomm, SZ-ESW02, Kasa KP125M WiFi, Fusion panel monitor); valve — Atlantic SS $74.95 over $35 cap, rest rejects.
- ERV rotation this run ("heat recovery ventilator"): Ventika Solo 100 Plus 230V Poland (reject); RenewAire BR130 used $400+$153.59 ship known, over cap; rest noise. **Next run rotates to "Broan ERV".**

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → RECV_TIMEOUT (28s, 0 bytes) bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## Run verdict

**No new qualifiers this run.** Seen list: appended FB + AliExpress note (`appended_20260930_1227`) and eBay note (`appended_20260930_1227_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"Broan ERV"**; next query set: **A**.
