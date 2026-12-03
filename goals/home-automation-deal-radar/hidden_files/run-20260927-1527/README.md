# Run 2026-09-27 15:27 CDT — sweep summary (full: FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 queries — subagent, completed ~15:33 CDT

Zero qualifying candidates. Raw JSON per query in `fb/`.

**Zero-result queries (4):** Broan ERV, Panasonic ERV, mmWave Zigbee presence, Zigbee DS18B20 probe.

**Results by query (all FAIL vs spec):**

| Query | Results | New IDs (not in seen) | Verdict |
|---|---|---|---|
| Broan ERV | 0 | — | — |
| Panasonic ERV | 0 | — | — |
| energy recovery ventilator | 2 | glass-block window ventilator $40; Panasonic WhisperChoice bath fan $180 | FAIL — not ERVs |
| heat recovery ventilator | 4 | air purifier, heating pad, sauna blanket, space heater | FAIL — keyword noise |
| Keen Home Smart Vent | 1 | Howeall WiFi register booster fan $76 Milwaukee (72 mi) | SKIP — known FP (WiFi, not a Keen vent) |
| mmWave Zigbee presence | 0 | — | — |
| Zigbee power monitoring plug | 6 | computer monitors, speakers, plug-in hybrid car | FAIL — keyword noise |
| Zigbee DS18B20 probe | 0 | — | — |
| Zooz ZEN17 | 2 | Zooz ZEN16 $40 Cudahy (70 mi); $5 "ZEN WALL ART" | SKIP — known FPs |
| motorized ball valve 1/2 NPT | 13 | 12 manual/plumbing/industrial valves; WaterCop WCDACT1 actuator $200 River Grove | FAIL/SKIP — wrong type/over cap/known FP |
| ESP32-C3 | 1 | 3pc ESP32-C3 SuperMini $10 DeKalb (57 mi) | SKIP — known FP |

**FB verdict: nothing new qualified. Seen list untouched.**

## eBay — subagent sweep, completed ~15:34 CDT (all-in = price + shipping; no tax for Gustavo)

**NEW QUALIFYING:** none.

**Near-misses:**
- SNZB-06P 406125834553 ($17.99/ea, bulk 4+ $16.91/ea, smart-pxmy, Whippany NJ) — item page shows no shipping price → all-in unverifiable; need already filled via AliExpress (~$58.80). Not reported.
- ThirdReality 3RSP02028BZ (ebay.ca 389089417896 / 389188082191): $15.57–$18.27 + $27.74 intl shipping — over $10 cap; crawl 268–275d stale, likely dead.
- ESP32-C3 + RS485 combo 376537132138 — no price shown, $9.99 SpeedPAK shipping alone exceeds $8 cap; RS485 relay module, not MAX485 TTL module.
- Atlantic Valves 1/2" SS motorized ball valve 292940254723: $74.95 + $19.50 ship — over $35 cap; nothing beats reported $28.09 brass / $28.00 stainless.
- Generic China ERV 375557167096: $379.99 + $199.99 ship — over cap, not target brand.
- Keen vents: nothing listed (retail $99.99–$129.99 at keenhome.io; ecrunch 6x10 $88.95 sold out). Zooz ZEN17: no listings (retail $36.95). No lux/DS18B20-puck eBay listings (bare non-Zigbee probes only — excluded).

**eBay verdict: nothing new qualified.**

## AliExpress (signed-in) — browser task, completed ~15:41 CDT

- **Lux 3256807897091013 ($7.79):** still no lux range stated anywhere; "Z2MQTT Nonsupport! HomeAssistant (HA) Nonsupport!" text STILL present → protocol-rejected.
- **Lux 3256812346952783 ($10.29):** description is only "Need to be used with zigbee gateway" — no range. Rejected.
- **Probe 3256812555746790 (Gleco, $7.22, 38 avail):** still Tuya-gateway-required, "NOT SUPOORT ZHA" still in description; lead length unstated. Near-miss watch, not reportable.
- **Probe 3256812609607586: PRICE UP $8.83 → $9.54 (+$0.71), only 6 left;** still "NOT support ZHA or Zigbee2MQTT" → protocol-rejected.
- **MAX485 3256808071939310:** $1.22, only 5 left — still over the $1.50 all-in re-order gate.
- **Tuya Zigbee plug 3256809666554523:** Zigbee variant $9.41, only 9 left — still over $10 cap.
- **ESP32-C3 3256807754944428:** $3.70, 148 in stock — unchanged.
- **SNZB-06P 3256812499653542:** single $14.90; 4-pack $55.09 with EXPRESS-ONLY $48.91 shipping — still dead (the "deal" flag in the task report was a misread; 4-pack was already in seen list at this price). Singles path ($14.70/unit all-in) stands.
- **Search "TS0222 0-100000 lux":** no range-stating listing under $12 found.
- **Search "MAX3485 / SP3485 3.3V RS485":** NEW WATCH-LIST LEAD — 3256806645317623 "3.3V UART to RS485 SP3485 module" $1.88 (was $5.71, −67%), $1.79 ea ≥3 pcs, only 7 left, delivery Oct 03–07. All-in ≈ $3.87 single. Over the $5–8 SET budget once paired with the $3.70 ESP32-C3 + shipping → not reportable yet, but directly matches Gustavo's 3.3V-native preference (he declined the 5V MAX485). Alt: 3256806263673428 MAX3485 module $1.82, 22 avail (≈$3.81 all-in) — caveat: one May-2026 review says the shipped chip is MAX13487 (5V, not 3.3V) → caveat emptor.

**AliExpress verdict: no new qualifying finds.**

## Overall verdict: 0 new qualifying finds. Seen list untouched. Deal log + watch list updated.
