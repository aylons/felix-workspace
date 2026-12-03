# Run 2026-10-03 12:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set A; ERV rotation: "Panasonic ERV")

Raw JSON per query in `fb/`. All 12 queries exit=0, no errors.

Genuine zero-result queries (empty `data[]`, not errors): Panasonic ERV,
Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee,
Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (cross-checked against seen list):
- Zigbee power monitoring plug 15A US (6 hits): Middle Atlantic RLNK PDU $100
  Chicago (2030767120975591) — rack PDU, not a Zigbee plug; USB charging station
  $15 Chicago; Arlo cameras; laptop screen extender; 2 cars. All keyword noise.
- 1/2" motorized ball valve NPT (15 hits): all manual/gate/drain/hitch/fittings
  keyword noise — NIBCO 1-1/2" manual $95 Des Plaines (1993700634670903, known FP),
  Joliet plumbing lot $105, Elk Grove gate valves $125, $500 Apollo 3" manual
  (2160366424510445, known FP), hitch balls, baseball glove, truck. No motorized
  auto-return 1/2" unit.
- ESP32-C3 (1 hit): 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796,
  already rejected — no MAX485, ~retail/board).
- Zigbee door/window sensor (5 hits): Shelly Door/Window 2 $18 Milwaukee
  (1803540160821682, already rejected — WiFi) + 4 car listings.
- Zooz ZEN17 (1 hit): Le Creuset Zen Kettle $80 Arlington Heights
  (4389579254688359, known FP) — keyword noise.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302, 0 bytes, redirect loop (max 3 redirects followed), 3.8s — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
  MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

14 queries (5 watch re-checks + 8 target sweeps + Panasonic ERV rotation). **No qualifiers.**
- Watch: MSV00010 (272602802091) — item-ID search surfaced only unrelated auction PDFs;
  another consecutive unverifiable run. Carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee) — LIVE on PicClick mirror:
  $18.04 (25d 18h) / $16.99 BIN (~2d 6h, time-sensitive) / $15.99 (22d 4h), 2 avail,
  0 sold. Listing still admits motion-detection-only variants; model still unconfirmed
  as ZY-M100-S. Kept as lead, not reportable.
- Lead 146261711152 (unbranded Zigbee plug 4-pack) — CONFIRMED STILL DEAD: out of stock,
  seller away until Oct 24 2026, $54.75 = $13.69/unit, Sri Lanka + import fees, over $10 cap.
- Akamatis 397024377278 — no reappearance. New-ID query (397268541121 / 397000184128)
  returned no matching items; revived lead carried from the 00:27 run (Metra v1+Tekna
  AHT-20 combo $24.99 out of stock; PLAKA LD2401+VEML7700 price still unindexed).
- Target sweeps: Keen vents — no buyable listings (press/forum/SimplySmart directory only);
  TS0601 lux — zero buyable hits (wholesale/datasheet noise); ZY-M100-S — no confirmed
  buyable item with a US price (AU listing 157967607052 ships AU only); Zigbee DS18B20
  probes — bare cables only (364903334227, 397463954620), excluded; power-monitoring
  plugs — ThirdReality 4-packs retail ($38.99–$59.98), Sercomm/SZ-ESW02/S40 Lite on/off-only
  (excluded); ball valve — Atlantic SS (292940254723) $74.95 over $35 cap;
  NEAR-MISS (kept, not reportable): HSH-Flo 1/2" NPT brass CR-04 auto-return NC $33.01 BIN
  (PicClick 196464110589, ships Suzhou CN) — under cap but brass with no lead-free/NSF-61
  confirmation, fails the potable requirement like the disqualified U.S. Solid JFMSV brass
  ($31.99); ZEN17 — retail only ($36.99 800LR, $33.95 700-series sale), no ~$19 deal;
  SNZB-02D puck — $12.99+ singles, over $4–7 target.
- Trend-only (not reportable): SNZB-06P single (406125834553) $17.99 (was $22.99, 22% off,
  $16.91 w/coupon) + $5 ship = $21.91–$22.99 all-in, Whippany NJ, sale ends ~6d — under
  $22 spec cap but far over the ~$12.14 Wenzhi M100 benchmark, plan superseded;
  3-pack 296606508772 unchanged $54.99 free ship; eletechsup 376537132138 unchanged
  $17.53+$9.99=$27.52 all-in, over $8 cap.
- ERV rotation (Panasonic ERV): zero qualifying deals — bath fan 157667537091
  $88.19+$24.16 (known FP), ended unbranded China 220V wall unit (375557167096),
  retail WhisperComfort/Intelli-Balance $491.83–$1,036.99.
- Passive radar: nothing at ~half retail or better — silence.

Next ERV rotation query: energy recovery ventilator; next query set: B.
