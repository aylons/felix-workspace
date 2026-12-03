# Run 2026-10-03 15:27 CDT — sweep summary (FB + AliExpress + eBay)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "energy recovery ventilator")

Raw JSON per query in `fb/`. All 12 queries exit=0, no errors.

Genuine zero-result queries (empty `data[]`, not errors): Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US,
Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (IDs cross-checked against seen list):
- energy recovery ventilator (1 hit): glass-block "ventilator" $40 Chicago (1333082025569272, known FP) — keyword noise, not an ERV.
- 1/2" motorized ball valve NPT (2 hits): Apollo 3" manual $500 Elk Grove Village
  (2160366424510445, known FP — manual, wrong size, over cap); Lot of plumbing
  materials $105 Joliet (1774084917133119, known noise — no motorized auto-return unit).
- ESP32-C3 (1 hit): 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796,
  already rejected — no MAX485, ~retail/board).
- Zigbee door/window sensor (3 hits): Shelly Door/Window 2 $18 Milwaukee
  (1803540160821682, already rejected — WiFi) + 2 car listings.
- Zooz ZEN17 (1 hit): Le Creuset Zen Kettle $80 Arlington Heights
  (4389579254688359, known FP) — keyword noise.

No Keen vents listed. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302, 0 bytes, redirect loop (max 3 redirects followed), 3.4s — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
  MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

14 queries (watch re-checks + target sweeps + energy-recovery-ventilator ERV rotation).
**No qualifiers.** Logged separately on the goal ("eBay radar sweep 2026-10-03 15:27").
- MSV00010 (272602802091): another consecutive unverifiable run — carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): PicClick mirror live $15.99–$18.04 BIN,
  2 avail, 0 sold — model unconfirmed as ZY-M100-S, motion-only variants admitted — kept as lead.
- Lead 146261711152 (unbranded Zigbee plug 4-pack): STILL DEAD (out of stock, seller away until
  Oct 24 2026, $54.75 = $13.69/unit, Sri Lanka + import fees, over $10 cap).
- Akamatis 397024377278 still DELISTED; 397268541121 + 397000184128 indexed, no prices surfaced
  (WiFi ESPHome units $24.99–29.99, over $22 mmWave cap — note only).
- Sweeps: no Keen vents; no 0–100k lux TS0601; no Zigbee DS18B20 probes (bare cables only);
  ThirdReality 4-pack $56.99–$59.98 over cap; SNZB-06P single $17.99+$5 ship = $22.99 all-in
  (coupon ~$21.91 — under $22 spec cap but plan superseded by Wenzhi M100, not reportable);
  SNZB-02D singles $12.99–$26.27 over $4–7 target; eletechsup ESP32-C3 relay combo $27.52 all-in
  over cap; ZEN17 retail only ($36.99–$38.95, domotinc sold out).
- Near-miss: HSH-Flo 1/2" NPT brass CR-04 auto-return NC $33.01 BIN (PicClick 121822478154 /
  196464110589, ships Suzhou CN) — under cap but brass, no lead-free/NSF-61 confirmation → fails
  potable requirement, non-reportable.
- Passive radar: nothing near the ~half-retail steal threshold.

## Run verdict

**No new qualifiers on any platform.** Staying silent per mode rules.
Next ERV rotation query: **"RenewAire"**; next query set: **A**.
