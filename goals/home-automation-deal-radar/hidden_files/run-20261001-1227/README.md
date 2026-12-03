# Run 2026-10-01 12:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set B; ERV rotation: "Fantech ERV")

Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, not errors): Broan ERV, Fantech ERV, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (cross-checked against seen list):
- 1/2" motorized ball valve NPT (12 hits): all manual/gate/drain/spigot/brass valves (Des Plaines $105, Apollo $50, Milwaukee gate $20 Palos Hills, Michigan City drain/spigot lots $80–$975) + VEVOR bumper balls + $10,000 hit-miss engine + WATTS Leak Defense LDS 1-1/2" automatic shut-off $1,200 Villa Park (18 mi) — no 1/2" NPT auto-return motorized unit, $1,200 system fails price gates. Reject all.
- Zigbee door/window sensor (4 hits): Shelly Door/Window 2 $18 Milwaukee (1803540160821682) — already rejected (WiFi, not Zigbee); 3 car listings (Ford Expedition, Audi A7, Audi Q5) — keyword noise. Reject.
- ESP32-C3 (2 hits): 3pc ESP32-C3 SuperMini $10 DeKalb (1057950963744796) — already rejected (no MAX485, ~retail/board, long drive); 8TB HDD $100 Joliet — noise. Reject.
- Keen Home Smart Vent (1 hit): Howeall Smart Quiet Register Booster Fan WiFi 6"x10" $76 Milwaukee (28361040260199093) — known FP (WiFi booster, not Keen, not Zigbee, wrong size). Reject.
- Zigbee power monitoring plug (14 hits): all keyword noise on "monitor"/"plug" (monitors, docks, KVM, speakers, EFI harness) — no Zigbee plugs. Reject.
- Zooz ZEN17 (2 hits): ZEN16 800LR $40 Cudahy (1396415979108820) — already rejected (over new retail $35.95); Le Creuset Zen Kettle $80 — keyword noise. Reject.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect loop (max 3 redirects) — cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked, no item-page fetches attempted)

**No qualifiers.**
- Watch: MSV00010 (272602802091) 28th consecutive unverifiable run (item-ID search returned only Amazon pages/manuals, 327d+ crawls) — carried at $38.68/Best Offer (over $35 cap). SKOPOS 397219654094: price still unverifiable; new datum — itm.ebaydesc.com/itmdesc/397219654094 description mirror (seller=akamatis, ~154-day crawl, no price) confirms it's the WiFi Skopos device, not a Zigbee target anyway. Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): still live via PicClick mirror (~23d crawl), variants $15.99/$16.99/$18.04 BIN, 2 avail — listing still admits motion-detection-only variants, model unconfirmed as ZY-M100-S — kept as lead, not reportable. Lead 146261711152 CONFIRMED STILL DEAD (out of stock, seller away until Oct 24, $54.75=$13.69/unit). Akamatis 397024377278 still DELISTED (absence confirmed).
- Price references (not reportable): ThirdReality 3RSP02028BZ 4-pack 318875310648 — no fresh eBay index price, carry at $56.99=$14.25/unit (over $10 cap). SNZB-06P single $17.99+$5 ship=$22.99 all-in (coupon to $16.91+ship), 87 avail/86 sold — above $12–14/unit Wenzhi benchmark, plan superseded. SNZB-02D 4-pack $58.99 (~$14.75/unit) over $7 cap. Atlantic SS valve $74.95 (known FP). eletechsup ESP32-C3+relay $27.52 all-in over $8 cap (known FP). DS18B20: bare probes only, no Zigbee heads.
- ERV rotation ("Fantech ERV"): only hit was ended listing 375557167096 (ended Sep 18, unbranded China wall-mount mini-ERV $379.99+$189.99 ship) — ended, over cap, not residential-grade. **Next run rotates to "heat recovery ventilator".**
- No passive steals.

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB + AliExpress note (`appended_20261001_1227`) and eBay note (`appended_20261001_1227_ebay`). Watch carried forward unchanged. Goal entry logged; staying silent per mode rules. Next ERV rotation: **"heat recovery ventilator"**; next query set: **A**.
