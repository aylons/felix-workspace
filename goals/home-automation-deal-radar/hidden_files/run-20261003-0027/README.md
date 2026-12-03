# Run 2026-10-03 00:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set A; ERV rotation: "RenewAire")

Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`, not errors): Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US,
Zigbee DS18B20 probe, Tuya temp/humidity Zigbee, Zooz ZEN17.

Hits, all rejected (cross-checked against seen list):
- RenewAire (1 hit): bella PRO 4qt air fryer $40 Gary IN (4315667448683329) — keyword noise, not an ERV.
- 1/2" motorized ball valve NPT (2 hits): NIBCO 41E355 bronze 1-1/2" manual $95 Des Plaines
  (1993700634670903, known FP, manual + wrong size); WATTS Leak Defense LDS 1-1/2" $1,200
  Villa Park (852795307826940, known FP, over cap). No 1/2" NPT auto-return motorized unit.
- ESP32-C3 (2 hits): 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796, already rejected —
  no MAX485, ~retail/board); i7-9700k $100 Island Lake (1700816847681887) — keyword noise.
- Zigbee door/window sensor (3 hits): Shelly Door/Window 2 lot of 7 $18 Milwaukee
  (1803540160821682, already rejected — WiFi); 2 car listings — keyword noise.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302, 0 bytes, redirect loop (max 3 redirects followed), 2.5s — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
  MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

14 queries: 4 watch re-checks + target sweeps + RenewAire ERV rotation. **No qualifiers.**
- Watch: MSV00010 (272602802091) 33rd consecutive unverifiable run (item-ID search surfaced only
  Amazon/ussolid product pages) — carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave): PicClick mirror live — $18.04 / $16.99 (new stock) /
  $15.99 variants; listing still admits motion-only variants, model unconfirmed as ZY-M100-S —
  kept as lead, not reportable.
- Lead 146261711152 (unbranded Zigbee plug 4-pack): STILL DEAD (out of stock, seller away until
  Oct 24, 2026; $54.75 = $13.69/unit, over $10 cap anyway).
- Akamatis 397024377278: STILL DELISTED — but seller `akamatis` is active under NEW IDs:
  397268541121 (Metra v1 + Tekna AHT-20 combo, $24.99 + free ship, out of stock on 10cm variant)
  and 397000184128 (PLAKA LD2401+VEML7700, no price indexed) — revived lead, not at reportable
  price/availability; Akamatis presence units at $24.99–29.99 are over the $22 mmWave cap.
- Near-misses (trend only, not reportable): SNZB-06P single $17.99 + $5 = $22.99 all-in, $21.91
  w/ coupon (under $22 cap but plan superseded by Wenzhi M100 $12.14 benchmark); 3-pack $54.99;
  Atlantic Valves 1/2" SS NC auto-return $74.95 (retail anchor, 2.1x cap); SZ-ESW02-CZ3 5-pack
  $18.99 = $3.80/unit but on/off-only, no energy monitoring (excluded); TS0201 pucks ≥$8.54
  over $4–7 target; eletechsup 376537132138 no price indexed (relay board, over cap anyway).
- ERV rotation (RenewAire): only hit 297653300478 — RenewAire Breeze BR130 HRV (not ERV), used
  $400 + $153.59 ship (Rochester NY), over budget — **next run rotates to "Fantech ERV"**.
  Broan/Panasonic/Fantech sanity query: bathroom fans and range hoods only, no ERV/HRV units.
- No passive steals.

## Run verdict

**No new qualifiers on any platform.** Staying silent per mode rules.
Next ERV rotation: **"Fantech ERV"**; next query set: **B**.
