# Run 2026-10-01 09:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set A; ERV rotation: "RenewAire")

Raw JSON per query in `fb/` (q1..q13).

Genuine zero-result queries (empty `data[]`, not errors): Broan ERV, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (cross-checked against seen list):
- RenewAire (4 hits): Porsche 911 air filter $75 Barrington (1106909268752766); Nike sneakers $33 Schaumburg; T-post insulators $20 Plymouth IN; Valspar paint $25 South Bend — keyword noise, no ERVs. Reject.
- Keen Home Smart Vent (1 hit): Howeall Smart Quiet Register Booster Fan WiFi 6"x10" $76 Milwaukee (28361040260199093) — known FP (WiFi booster, not Keen, not Zigbee, wrong size). Reject.
- Zigbee power monitoring plug (15 hits): all monitors/speakers/KVM switches/docks — keyword noise on "monitor". No Zigbee plugs. Reject.
- Zooz ZEN17 (2 hits): ZEN16 $40 Cudahy (1396415979108820) — already rejected (over new retail); Le Creuset Zen Kettle $80 — keyword noise. Reject.
- 1/2" motorized ball valve NPT (12 hits): all manual/gate/drain/brass valves + WATTS Leak Defense 1-1/2" $1,200 + a BMW — no motorized auto-return unit. Reject.
- ESP32-C3 (1 hit): 3pc ESP32-C3 SuperMini $10 DeKalb (1057950963744796) — already rejected (no MAX485, ~retail/board, long drive). Reject.
- Zigbee door/window sensor (14 hits): Shelly IoT bundle $35 Chicago (1099243386406122) — WiFi Shelly gear, not Zigbee; checked-and-rejected per "when in doubt stay silent" rule (prior run checked the $40 version). GE 319.5 MHz $8 Bolingbrook (3186605708212961) — already rejected (proprietary). Hive Sensor Starter Pack $50 La Grange Park (1230805255896585) — composition still ambiguous, skip per prior rule. Shelly DW2 $18 Milwaukee (1803540160821682) — already rejected. Rest: cars, food truck, baby monitor — noise. Reject all.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect to login.aliexpress.com/sync_cookie_read.htm — cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked, no item-page fetches attempted)

**No qualifiers.**
- Watch: MSV00010 (272602802091) 26th consecutive unverifiable run — no index price surfaced; carried at $38.68/Best Offer (over $35 cap). SKOPOS 397219654094: no snapshot found, price still unverifiable (WiFi LD2450 unit, not a Zigbee target anyway). Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): PicClick mirror still live at $16.99/$18.04 variants, 2 avail, 0 sold — listing still admits motion-detection-only variants, model unconfirmed as ZY-M100-S — kept as lead, not reportable. Lead 146261711152 CONFIRMED STILL DEAD (out of stock, seller away until Oct 24, $54.75=$13.69/unit). Akamatis 397024377278 still DELISTED (no eBay match anywhere).
- Sweeps: Keen vents — no genuine Keen hits (POWERSCALE booster only). TS0601 lux / TS0201 puck — zero eBay snapshot hits. Zigbee DS18B20 probes — bare cables only (364903334227, 397463954620), not Zigbee heads. Plugs: Sercomm/Xfinity 5-pack 365724352049 $32.99 ($6.60/plug) + SZ-ESW02 lots 326899069713 $18.99 ($3.80/plug) — both excluded as on/off-only, no energy monitoring. ThirdReality 4-pack reference unchanged. Valve: Atlantic SS 292940254723 $74.95 over $35 cap. ESP32-C3+MAX485: eletechsup 376537132138 $17.53+$9.99=$27.52 all-in, over $8 cap (relay module anyway). SNZB-06P 3-pack 296606508772 $54.99 (~$18.33/unit), China singles $16.99–$18.04 — price floor still well above the $12.14 Wenzhi M100 benchmark; plan superseded, not reportable.
- ERV rotation ("RenewAire"): only indexed hit was a RenewAire Breeze BR130 HRV (297653300478) — used $400 + $153.59 ship, Rochester NY, 361-day stale crawl, fails price gates — nothing qualifying. **Next run rotates to "Fantech ERV".**
- No passive steals.

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB + AliExpress note (`appended_20261001_0927`) and eBay note (`appended_20261001_0927_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"Fantech ERV"**; next query set: **B**.
