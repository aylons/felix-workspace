# Hardware Procurement Specification — saved 2026-09-26

Source: Gustavo's own spec table. This drives the home-automation deal radar's active hunt.

## Line items

| # | Subsystem | Component | Example models | Protocol | Qty | Target unit price |
|---|---|---|---|---|---|---|
| 1 | Zone airflow throttling | Motorized smart floor register, 4"x12" (size CONFIRMED 2026-10-13) | Keen Home Smart Vent (Flair EXCLUDED — proprietary 915 MHz radio, not Zigbee; confirmed 2026-09-26) | Zigbee (ZHA/Z2M native) | 3 | $50–75 used/bundle, <$99 new |
| 1b | Zone airflow throttling (interim) | DROPPED 2026-10-27 (Gustavo: floor vents smart-only from now on — plain registers are a pass, incl. the $25 OfferUp 5x lot 2026-10-27) | — | N/A | 0 | — |
| 9 | Label printing | STOPPED 2026-11-02 (Gustavo: radar OFF for label printers entirely — he owns two already, likes the one he's using, and is setting up the second for family use; do not surface label printers again). Historical spec, kept for reference only: Portable Bluetooth thermal label printer (Phomemo-class, NOT desktop Brother-class — Gustavo: "too serious", 2026-10-14). QR-capable via bitmap rendering. Integration: ESP32 BT proxy (he's fine putting a SuperMini on it) — Alexa → HA renders label (text + date + QR bitmap) → ESP32 → printer over BT | Phomemo M110/M120/M220, Niimbot B1/B21, white-label 58mm BT thermal printers (AliExpress / Temu / Banggood — all game per Gustavo 2026-10-14) | BT | 1 | <$40 |
| 10 | CatGenie replacement (URGENT) | Used CatGenie 120 — full unit OR head/processor unit only. MUST be 120 (not 60, not AI — 120 is the hackable one, no consumables treadmill) | eBay used / processor-only | N/A | 1 | <$200 full unit, <$150 processor |
| 2 | Solar insolation | Wide-range illuminance sensor, 0–100,000 lux (reject 0–1,000 lux indoor-only) | Tuya TS0601 Zigbee 3.0 | Zigbee 3.0 | 2 | $7–12 |
| 3 | HVAC air stream telemetry | Wired thermistor probe, ext. wire ≥1 m, thin head | Tuya Zigbee DS18B20 probe | Zigbee 3.0 (Z2M) | 2 | $5–9 |
| 4 | Stairwell convection | Ambient temp/humidity puck | Tuya TS0201 / Sonoff SNZB-02D | Zigbee 3.0 | 1 | $4–7 |
| 5 | Occupant heat gain modeling | mmWave micro-motion radar, true stationary presence (reject PIR-only), USB 5V | Sonoff SNZB-06P / Tuya ZY-M100-S (5.8/24 GHz) | Zigbee 3.0 | 4 | $14–22 |
| 6 | Appliance thermal injection | 15A US power monitoring plug, NEMA 5-15, W/A/V/kWh | ThirdReality 3RSP02028BZ / Sonoff S31 Lite zb / Tuya TS011F | Zigbee 3.0 | 4 | $6–10 |
| 7 | Water heater serial bridge | ESP32 MCU + TTL-to-RS485 transceiver, 5V DC, A/B terminal block | ESP32-C3 SuperMini / WROOM-32D + MAX485 | ESPHome / HA API | 1 set | $5–8 total |
| 8 | Hot water purge actuator | Motorized STAINLESS STEEL ball valve 1/2" NPT, auto-return on power cut, NSF/ANSI/CAN 61 (potable) — DECIDED 2026-10-19: U.S. Solid JFMSV00007 (USS-MSV00007), 2-wire auto-return NC, 9–24V AC/DC, SS304, NPT | Steel replaces brass (2026-10-19); qty 4x (one per sink tee). Cart STAGED (browser profile): 4 @ $34.42 = $137.68 + USPS Ground $8.39 = $146.07 + tax at final order; delivery Oct 21–23 from Ohio warehouse. Purchase ON HOLD per Gustavo 2026-10-19 — do NOT surface checkout nudges unless asked. | 12V DC relay | 4 | $34.42/ea, ~$160 delivered w/ tax (est.) |

## Scout query rules (verbatim from spec)

```json
{
  "scout_targets": [
    {
      "category": "smart_vents",
      "include_keywords": ["Flair Smart Vent", "Keen Home Smart Vent"],
      "size_regex": "(4x10)",
      "exclude_keywords": ["cover only", "faceplate only", "bridge only", "puck only", "4x12"],
      "max_price_usd": 85.00
    },
    {
      "category": "label_printer",
      "stopped": true,
      "include_keywords": ["Phomemo M110", "Phomemo M120", "Phomemo M220", "Niimbot B1", "Niimbot B21", "mini bluetooth thermal printer", "58mm bluetooth label printer", "portable bluetooth label printer"],
      "exclude_keywords": ["inkjet", "laser", "toner", "embossing", "Brother QL", "Zebra", "Dymo", "desktop"],
      "max_price_usd": 40.00,
      "note": "Portable BT class only — desktop label printers (Brother QL etc.) rejected as 'too serious' 2026-10-14. Integration is ESP32 BT proxy; QR via bitmap rendering. Both families are community reverse-engineered — no new RE needed: niimprint (Python, BLE+USB) drives Niimbot B1/B21/D11; phomemo-tools drives Phomemo M110/M120/M220; sticker-mac documents the Phomemo-family BLE GATT protocol (svc FF00/char FF02, ESC/POS-like dialect). ESP32 BLE GATT proxy feasible for either."
    },
    {
      "category": "catgenie_120",
      "include_keywords": ["catgenie 120", "catgenie 120 processor", "catgenie head unit"],
      "exclude_keywords": ["cartridge", "sanisolution", "granules", "scooper", "scrubber", "hose", "hopper", "bowl", "dome lid", "side wall", "CG AI", "AI model", "maintenance", "refill kit"],
      "max_price_usd": 200.00,
      "note": "URGENT: verify listing PHOTOS — titles lie (2026-10-13: $117.50 'CatGenie 120' was a rake-style box). Must be model 120, not 60/AI."
    },
    {
      "category": "solar_sensors",
      "include_keywords": ["Tuya Zigbee illuminance", "Zigbee light sensor 100000 lux"],
      "exclude_keywords": ["Bluetooth", "Tuya WiFi", "1000 lux Cap", "soil tester"],
      "max_price_usd": 12.00
    },
    {
      "category": "presence_sensors",
      "include_keywords": ["SNZB-06P", "Tuya mmWave Zigbee", "human presence 24GHz", "human presence 5.8GHz"],
      "exclude_keywords": ["PIR only", "SNZB-03", "battery PIR", "WiFi"],
      "max_price_usd": 22.00
    },
    {
      "category": "plenum_probes",
      "include_keywords": ["Zigbee temperature probe DS18B20", "Tuya Zigbee waterproof probe"],
      "exclude_keywords": ["WiFi", "PT100 non-zigbee"],
      "max_price_usd": 10.00
    },
    {
      "category": "power_monitoring_plugs",
      "include_keywords": ["Zigbee power monitoring plug 15A US", "ThirdReality smart plug power", "S31 Lite zb"],
      "exclude_keywords": ["No energy monitoring", "WiFi", "EU plug", "UK plug"],
      "max_price_usd": 10.00
    },
    {
      "category": "purge_ball_valve",
      "include_keywords": ["1/2 motorized ball valve stainless NPT 12V", "U.S. Solid 1/2 stainless valve NSF", "CWX-15N NPT CR04 normally closed"],
      "exclude_keywords": ["solenoid", "plastic", "DN15 BSPP", "BSPT", "normally open", "reverse polarity"],
      "max_price_usd": 35.00,
      "note": "Steel/NPT/NC/2-wire auto-return decided 2026-10-19 (JFMSV00007 @ $34.42/ea, 4x, on hold). Watch only for cheaper spec-meeting alternatives."
    }
  ]
}
```

## Platforms

- Swappa (added 2026-10-16 per Gustavo): used-tech marketplace — phones, tablets, smartwatches, laptops, home tech (incl. streaming boxes). Public listings, no API, no login needed → browser-task sweep leg, max once/day. Two roles: (1) deal hunt on overlapping targets — tablets (HA wall dashboards — PARKED 2026-10-17 per Gustavo until the low-visibility fortnight lifts ~2026-10-28; do not surface tablet/dashboard finds meanwhile), mini PCs/laptops, Apple TV/streaming devices, phones; (2) price intel — product pages show recent *completed-sale* prices, the reference for pricing Gustavo's own sales (first use 2026-10-16: Pixel Watch 3 41mm LTE mint ≈ $140 sold Sep 2026). iPhone 13 is NOT a qualifier target (wife already owns one) — do not surface iPhone 13 listings as qualifiers.
- SPARE-PHONE BAR (2026-11-05, Gustavo): a $222 Galaxy S23 is NOT "spare range" — % -of-retail alone does not make a phone a spare-handset deal. For HA Companion / spare duty, only surface phones at genuinely cheap spare prices, well under $222; a $222 phone is a real-phone purchase and should not be pitched as a spare.

## Notes / open items (2026-09-26)

- Register size CORRECTED 2026-10-14: 4"x10" (Gustavo re-measured; the 2026-10-13 "4x12" was wrong) — scout narrowed to 4x10 only. Plain (non-smart) 4x10 vents DROPPED 2026-10-27 — floor vents smart-only from now on.
- AESTHETIC BAR (2026-10-21): Gustavo rejected the Chicago 4-pack (fb:1420533746689069) on looks alone ("Ugly"). Interim vents must be clean-looking stamped-steel standard-louver designs (Hart & Cooley 421 class); do NOT resurface cheap/odd-looking designs even when the price qualifies. Only 3 holes total — bulk lots are overkill; right-sized counts win.
- Label printer hunt STOPPED 2026-11-02 (Gustavo): he owns two label printers already, likes the one he's using, and is setting up the second for family use — the radar must not surface label printers again. (Originally ADDED 2026-10-13: wide thermal, BT or WiFi, QR-capable. End-goal architecture: Alexa voice → HA (routine/webhook) → HA renders label (text + current date + QR) → printer. Note: BT-only printers (Niimbot/Phomemo) need a BT proxy in the loop — his ESP32 fleet can serve; WiFi models (Brother QL-810W/820NWB) are directly network-reachable.)
- ERV scope narrowed 2026-11-13 (Gustavo): spot / single-room ERVs are a PASS — he passed on a $400 open-box Panasonic WhisperComfort 60 (FV-06VE1, 20–60 CFM, Crown Point IN) with "not putting the effort for single room." ERV interest is WHOLE-HOUSE class only (Broan ONE / Intelli-Balance class); do not surface spot ERVs again.
- Weather station hunt CLOSED 2026-10-22: bought the validated eBay Ecowitt WS90+GW2000 kit (item 227561517632) — price had dropped $169 → $160.55; total $185.01 ($160.55 + $6.88 ship + $17.58 tax), order 01-15349-73392, ETA Oct 24–28. NOTE: $17.58 sales tax charged — the checkout went on Gustavo's own account, not the wife's zero-tax one (standing rule violated). Wife's 2026-10-13 veto is moot (the kit sat in her own eBay cart 2026-10-18). Mount is a VISIBLE outdoor install (roof/pole) — flag under the visibility rule before it goes up; the low-visibility fortnight runs to ~Oct 28.
- Zone approach is smart vents at registers (no duct surgery) — in-duct motorized dampers are now secondary/backup.
- Planned Zigbee growth: ~16 new endpoints (3 vents + 2 lux + 2 probes + 1 puck + 4 mmWave + 4 plugs) on the Pi 4 coordinator. Pair mains-powered routers (the 4 plugs) first.
- Projects in the pipeline: upstairs automated distribution/zoning, water heater RS485 serial bridge (ESPHome), hot water purge loop with motorized ball valve.
