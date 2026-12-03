# Run 2026-10-02 15:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "Broan ERV")

Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, not errors): Broan ERV, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (cross-checked against seen list):
- 1/2" motorized ball valve NPT (3 hits): BALL VALVE BRONZE 1-1/2" FNPT (1993700634670903, Des Plaines) — manual, wrong size; New 4pc Apollo 1-1/2" 70-147-64 (1065097639573045, Chicago) — manual, wrong size; WATTS Leak Defense LDS 1-1/2" (852795307826940, Villa Park) — known FP, over cap. No 1/2" NPT auto-return motorized unit. Reject.
- ESP32-C3 (1 hit): 3pc ESP32-C3 super mini (1057950963744796, DeKalb) — already rejected (no MAX485, ~retail/board). Reject.
- Zigbee door/window sensor (4 hits): Shelly Door/Window 2 Sensors (1803540160821682, Milwaukee) — already rejected (WiFi); 3 car listings — keyword noise. Reject.
- Zigbee power monitoring plug (5 hits): all monitors/speakers keyword noise (HP 17" LCD $15 Tinley Park, ASUS 27" $40 Munster, dual-monitor setup $40 Chicago, Moonki DJ speaker $400 Naperville, Dell 86" touchscreen $1,400 Hoffman Estates). No Zigbee plugs. Reject.
- Zooz ZEN17 (1 hit): Le Creuset Zen Kettle (4389579254688359, Arlington Heights) — keyword noise. Reject.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect loop (max 3 redirects followed) — cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked, no item-page fetches attempted)

14 queries. **No qualifiers.**
- CHECKED AND NOT REPORTABLE: U.S. Solid JFMSV-series 1/2" brass 1-pack 2-wire auto-return NC, direct from manufacturer at $31.99 — under the $35 cap, and model mapping now verified (the same JFMSV family page at ussolid.com, confirmed via direct page fetch: USS-MSV00017 3/4" spec table + 1/2" brass 1-pack row in the model table; 9-24V AC/DC, 2-wire auto return, NC, NPT). BUT: disqualified on the potable requirement — the product family's own FAQ states "This motorized ball valve is made of brass, which contains lead, should not be used for drinking water." The spec requires lead-free potable; brass must be lead-free. The NSF-61 304SS variant (USS-MSV00007) is $35.99, just over cap. Not a qualifying find. Noted for the record.
- Watch: MSV00010 (272602802091) 32nd consecutive unverifiable run (no PicClick mirror price anywhere) — carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): still live on PicClick mirror — $16.99 BIN (2d 6h left), $15.99 BIN (22d 4h), TYPE1 "For Zigbee2MQTT" variant $18.04 (25d 18h). Price band stable ($15.99-$18.04). Listing still admits motion-only vs static-presence variants, model unconfirmed as ZY-M100-S — kept as lead, not reportable.
- Lead 146261711152: no index trace — verify-still-dead ✓. Akamatis 397024377278: no trace, absence confirmed. SKOPOS 397219654094: no trace, not resurfacing.
- Near-misses/leads: SNZB-06P single $17.99 BIN ($16.91 w/ coupon, NJ, 87 avail/86 sold) — under $22 cap but 48% above the $12.14 Wenzhi M100 benchmark — lead only; 3-pack $54.99 ($18.33/unit). eletechsup 376537132138 ESP32+RS485 again $17.53+$9.99=$27.52 all-in, over cap. Atlantic Valves 1/2" SS auto-return NC $74.95 over cap. SNZB-02D eBay singles $15.99-$29.99, 2-pack $29.99 ($15/unit) — far over $4-7 target. ThirdReality 3RSP02028BZ: zero eBay listings (4-pack ~$60 retail = $15/unit). TS0201/TS0601 lux/Zigbee DS18B20 probes: no eBay listings (bare non-Zigbee cables only). Keen vents: no buyable listings (POWERSCALE booster FP only).
- ERV rotation ("Broan ERV"): nothing live and qualifying (ended $379.99 Chinese single-room wall unit; RONA retail ERV130 $1,339; Ferguson B210E75RT trade retail) — **next run rotates to "Panasonic ERV"**.
- Index coverage patchy: PicClick mirrors worked for watched items; four small-sensor categories (Keen, ThirdReality, TS0201, TS0601 lux) returned zero eBay listings.
- No passive steals.

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB note (`appended_20261002_1527`) and eBay note (`appended_20261002_1527_ebay`). Watch carried forward unchanged. Staying silent per mode rules. Next ERV rotation: **"Panasonic ERV"**; next query set: **A**.
