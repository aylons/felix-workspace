# Run 2026-10-01 06:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set B; ERV rotation: "energy recovery ventilator")

Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, not errors): Broan ERV, ESP32-C3, mmWave Zigbee, Zigbee power monitoring plug, Zigbee DS18B20 probe, SNZB-06P, Tuya temp/humidity Zigbee, Tuya Zigbee illuminance.

Hits, all rejected (cross-checked against seen list):
- Keen Home Smart Vent (1 hit): Howeall Smart Quiet Register Booster Fan WiFi 6"x10" $76 (28361040260199093) — known FP (WiFi booster, not Keen, not Zigbee, wrong size). Reject.
- Zigbee door/window sensor (4 hits): Shelly Door/Window 2 $18 Milwaukee (1803540160821682) — already rejected (WiFi); 3 car listings — keyword noise. Reject.
- energy recovery ventilator (5 hits): glass-block "ventilator" $40 Chicago (1333082025569272) — known noise; drum ventilator $100 Chicago; Panasonic WhisperChoice bath fan $180 Plainfield; Reversible Fan $25; Lasko box fans $15 — none are ERVs. Reject all.
- Zooz ZEN17 (2 hits): ZEN16 $40 Cudahy (1396415979108820) — already rejected (over new retail); Le Creuset Zen Kettle $80 — keyword noise. Reject.
- 1/2" motorized ball valve NPT (1 hit): Milwaukee 1-1/2" gate valve $20 (1779327556429283) — manual, wrong size. Reject.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

**No qualifiers.**
- Watch: MSV00010 (272602802091) 25th consecutive unverifiable run (item-ID search returned only Amazon/ussolid.com pages) — carried at $38.68/Best Offer; SKOPOS 397219654094 itm.ebaydesc mirror still live, crawl 154 days old, price still unverifiable (WiFi LD2450 unit, not a Zigbee target anyway); lead 204869049610 (coolo Tuya 24GHz mmWave) — PicClick mirror $15.99–$18.04 BIN, 2 avail, 0 sold, listing still admits motion-detection-only variants, model unconfirmed — kept as lead, not reportable; lead 146261711152 CONFIRMED STILL DEAD (out of stock, seller away until Oct 24, $54.75=$13.69/unit); Akamatis 397024377278 still DELISTED.
- New price reference (not reportable): 318875310648 — genuine ThirdReality 3RSP02028BZ 4-pack, ETL listed, $56.99 ($14.25/unit) free ship, Katy TX — correct model, over $10/unit cap.
- Sweeps: Keen vents — no buyable listings; TS0601 lux — zero results; Zigbee DS18B20 probes — bare cables only (364903334227, 397463954620); ThirdReality plugs — only the $14.25/unit 4-pack (over cap) + ended switch 4-pack; valve — Atlantic SS 292940254723 $74.95 over cap, pneumatic units rejected; ESP32-C3+MAX485 — eletechsup 376537132138 $17.53+$9.99=$27.52 over cap (relay module, not plain MAX485); SNZB-06P — 296606508772 $54.99/3-pack (superseded plan, price trend only).
- ERV rotation ("energy recovery ventilator"): ended $379.99 China 220V mini-ERV; RenewAire BR130 used $400+$153.59 ship (Rochester NY) over $150 used cap; Ventika 230V Poland unit wrong voltage. Nothing qualifying. **Next run rotates to "RenewAire".**

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB + AliExpress note (`appended_20261001_0627`) and eBay note (`appended_20261001_0627_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"RenewAire"**; next query set: **A**.
