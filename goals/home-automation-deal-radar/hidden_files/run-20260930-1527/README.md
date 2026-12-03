# Run 2026-09-30 15:27 CDT — sweep summary (FB + AliExpress; eBay pending)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set A; ERV rotation: "Broan ERV")

Raw JSON per query in `fb/`.

Zero-result queries (genuine empty `data[]`, not errors): Broan ERV, Tuya Zigbee illuminance, SNZB-06P.

Hits, all rejected (cross-checked against seen list):
- Keen Home Smart Vent (1 hit): Howeall Smart Quiet Register Booster Fan WiFi 6"x10" $76 — known FP (WiFi booster, not Keen, not Zigbee, wrong size). Reject.
- CR02 ball valve (15 hits): all manual valves — Milwaukee Valve Co 2" brass $10 Whiting, Grainger 3/4" manual lot $75, butterfly valve $50 Countryside, Apollo 2" $30, bronze 1-1/2" $105, Watts 3" $200, assorted manual brass/CPVC/ProPress $25-$500 — none motorized. Reject all.
- Motorized damper (1 hit): "MOTORIZED DAMPER 36'' NEW" $280, Des Plaines — commercial 36" size. Reject (commercial damper category).
- Zigbee door sensor (5 hits): Genie Safe-T-Beam garage safety sensors $30 South Elgin + 4 car listings — keyword noise. Reject.
- Heat recovery ventilator (4 hits): drum ventilator fan $100 Chicago, FitRx heat pad $20 Bridgman MI, sauna blanket $400 Wanatah IN, Honeywell space heater $20 Milwaukee — keyword noise. Reject.
- ThirdReality smart plug (13 hits): all WiFi — Linkind Matter, Amazon, Kasa, My Touch Smart, Eightree, Wemo (2), HubSpace outdoor — Mundelein 4-pack (2615597768880464) already checked-and-rejected. No Zigbee energy-monitoring plugs. Reject all.
- Zigbee temperature probe (10 hits): INKBIRD/thermocouple/meat-probe/thermometer/velociCalc/vital-signs-monitor noise $9-$220. No Zigbee DS18B20. Reject all.
- 24VAC transformer (14 hits): $49 120/240→24V, JOYLIT 24V DC LED driver $15, Morton Grove $10 (2086127748654228) already checked (115VAC doorbell-type, ambiguous), Honeywell 24VAC $20 Glendale Heights/Naperville ≈ retail, 18VAC phone-type box $40 New Lenox, misc $90-$100 — none are steals. Reject all.
- Z-Wave relay (3 hits): Zooz ZEN16 $40 Cudahy — already rejected (above new retail $35.95); Eaton RF9601DSG $41 Caledonia — known FP, rejected; car listing. Reject.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect to login.aliexpress.com/sync_cookie_read.htm = cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

**No qualifiers.** Raw findings in `ebay/ebay-findings.md`.
- 13 queries (5 watch re-checks + 7 target sweeps + Broan ERV rotation).
- Watch: MSV00010 (272602802091) 20th consecutive unverifiable run (item-ID search returned only unrelated items) — carried at $38.68/Best Offer; SKOPOS 397219654094 back in index, price still unverifiable (155-day crawl; snapshot confirms WiFi unit, sold Feb 17, out of stock — not a Zigbee target anyway); lead 204869049610 (coolo Tuya 24GHz mmWave) BACK in index after 10 absent runs — PicClick mirror $15.99–$18.04 BIN, 2 available, 0 sold, model unconfirmed, listing admits motion-detection-only variants — kept as lead, not reportable; lead 146261711152 CONFIRMED STILL DEAD ($54.75=$13.69/unit, out of stock, seller away until Oct 24, Sri Lanka + import fees); Akamatis 397024377278 still DELISTED (absence confirmed).
- Sweeps: Keen vents — no buyable listings (POWERSCALE B410 booster FP only); TS0601/TS0222 lux — zero buyable hits (driver docs only); SNZB-06P single $17.99 + $5 ship = $22.99 all-in, coupon $21.91 all-in — under $22 spec cap but over ~$14/unit qualifier bar, plan superseded — not reportable; 3-pack $54.99 already reported/superseded; probes — bare cables only; plugs — only known non-qualifiers (ThirdReality 4-pack $56.99=$14.25/unit, S40ZBTPB Lite on/off-only); valve — Atlantic SS $74.95 over cap; observation (not eBay): ussolid.com family price tables show 1/2" brass 1-pack $31.99, 304SS 1-pack $35.99 direct — model-to-price mapping unverified, watch item stays carried.
- ERV rotation this run ("Broan ERV"): zero qualifying deals (bath fans, range hood, ended unbranded China mini-ERV $379.99 + $189.99 ship, retail/spec pages). **Next run rotates to "Panasonic ERV".**

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB + AliExpress note (`appended_20260930_1527`) and eBay note (`appended_20260930_1527_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"Panasonic ERV"**; next query set: **B**.
