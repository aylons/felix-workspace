# Run 2026-10-02 00:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "Broan ERV" — doubles as the standing Broan ERV query)

Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, not errors): Broan ERV, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (cross-checked against seen list):
- Zigbee power monitoring plug (5 hits): all keyword noise on "monitor"/"plug" — ASUS 27" monitor $40 Munster, HP 17" monitor $15 Tinley Park, dual-monitor setup $40 Chicago, Moonki DJ speaker $400 Naperville, Dell 86" touchscreen $1,400 Hoffman Estates. No Zigbee plugs. Reject.
- Zooz ZEN17 (1 hit): Le Creuset Zen Kettle $80 Arlington Heights — keyword noise. Reject.
- 1/2" motorized ball valve NPT (2 hits): $105 Joliet plumbing-materials lot (wrong, lot), $500 Apollo 3" manual ball valve Elk Grove Village (wrong size, manual, over cap) — no 1/2" NPT auto-return motorized unit. Reject.
- ESP32-C3 (1 hit): 3pc ESP32-C3 SuperMini $10 DeKalb (1057950963744796) — already rejected (no MAX485, ~retail/board, 57 mi drive). Reject.
- Zigbee door/window sensor (2 hits): Shelly Door/Window 2 $18 Milwaukee (1803540160821682) — already rejected (WiFi, not Zigbee); 2024 Honda Civic $24,586 Merrillville — keyword noise. Reject.

No Keen vents listed (no Howeall FP this run either). No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect loop (max 3 redirects followed) — cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked, no item-page fetches attempted)

**No qualifiers.**
- Watch: MSV00010 (272602802091) 28th consecutive unverifiable run (no snapshot price surfaced) — carried at $38.68/Best Offer (over $35 cap). USS-MSV00004 $32.46 near-miss lead: no item-level info surfaced; U.S. Solid spec page confirms MSV00-series covers 3-wire (non-auto-return) variants, so auto-return NC status on the $32.46 unit remains unverified — stays a lead, not reportable. SKOPOS 397219654094: no indexed trace (confirmed non-target — WiFi LD2450+ESP32-C3). Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): still live on PicClick mirror at $16.99 (novaamarketus) — "supported versions" caveat, model unconfirmed as ZY-M100-S — kept as lead, not reportable. Lead 146261711152 CONFIRMED STILL DEAD (out of stock, seller away until Oct 24, $54.75=$13.69/unit). Akamatis 397024377278 absence persists — presumed delisted.
- Sweeps: Keen vents — no indexed listings. TS0601 lux — zero indexed results. Zigbee probes — bare cables only ($2.22–$2.54, non-Zigbee). Plugs — only known non-qualifiers (Sercomm/SZ-ESW02 on/off-only, ThirdReality toggle switches 820116914094). Valve — Atlantic SS $74.95 (2.1× cap). ESP32-C3+RS485 — only known over-cap eletechsup ($27.52 all-in). SNZB-06P 3-pack $54.99 (~$18.33/unit, Whippany NJ, free ship) — price trend only, Wenzhi M100 plan stands. ZEN17 — no indexed listings this run.
- ERV rotation ("Broan ERV"): no indexed eBay listings for residential units. **Next run rotates to "Panasonic ERV".**
- No passive steals. Note: eBay search-index coverage was thin this run (several target queries returned zero or 1–2 results).

## Run verdict

**No new qualifiers this run on any platform.** Seen list: appended FB note (`appended_20261002_0027`) and eBay note (`appended_20261002_0027_ebay`). Watch carried forward unchanged. Goal entry logged; staying silent per mode rules. Next ERV rotation: **"Panasonic ERV"**; next query set: **A**.
