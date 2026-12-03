# Run 2026-09-27 09:27 CDT — sweep summary

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 queries — delegated, completed 09:32 CDT

Zero new candidates. Raw JSON per query in `fb/`.

**Zero-result queries (5):** Broan ERV, Panasonic ERV, Tuya mmWave Zigbee, SNZB-06P, Zigbee DS18B20 temperature probe.

**Only false positives / junk (6):**
- Keen Home Smart Vent: Howeall WiFi booster fan $76 Milwaukee (known false positive)
- Zooz ZEN17: ZEN16 800LR $40 Cudahy WI (watch-list reject, above $35.95 new retail); $5 "ZEN WALL ART" Wauconda (known FP)
- heat recovery ventilator: window ACs, heating pad, air purifier, sauna blanket, space heater — no actual HRV
- energy recovery ventilator: $40 glass-block vent; $180 Panasonic WhisperChoice bathroom exhaust fan Plainfield (not an ERV, ~retail)
- 1/2" motorized ball valve: 13 junk; only electromechanical-adjacent = WaterCop WCDACT1 actuator motor only $200 River Grove (id 1584619793212659) — reject: actuator-only, 115VAC, 5.7× the $35 cap
- 24VAC transformer: no steals — known watch-list near-misses at ≈retail; $15 JOYLIT Skokie is a 24VDC LED driver (wrong class); $40 box of 18VAC phone transformers New Lenox (wrong class)

**FB verdict: nothing new qualified this run.**

## eBay — browser sweep, completed ~10:30 CDT

**NEW QUALIFYING:**
- **SONOFF SNZB-06P singles path is dead on eBay pricing** — all ≤$22/unit options worse than the AliExpress $14.90 singles. No new eBay mmWave report.
- **U.S. Solid 1/2" brass ball valve, 9-36V AC/DC NC auto-return WITH 3 signal wires (position feedback), item 276097553707 — $28.09 all-in, free delivery** (machining_is_art, 99.7% / 7.8K, MPN JFMBV00007, brass, NPT, NC). Under the $35 cap. NOTE: not plain 2-wire — the 3 signal lights/wires are position feedback, drive is still 2-wire auto-return NC. → REPORTED, added to seen as `ebay:276097553707`.
- **MAX485 TTL-to-RS485 module, item 223816803977 — $0.99 all-in, free delivery** (songlcd, 99.7% / 6.7K). Under Gustavo's $1.50 all-in re-order gate (MAX485 AliExpress order expired unpaid 2026-09-26). CAVEAT: standard 5V MAX485 module — see wiring footnote re 3.3V preference for ESP32-C3. → REPORTED, added to seen as `ebay:223816803977`.

**Verified, rejected / near-misses:**
- Keen Home Smart Vents: new 4x10 $99.87 all-in (298708844650, over $85 hard max); lot of 5 used $245 ($49/unit, id 206570600965) — SIZE-VERIFIED REJECTED (3× SV01-612 + 2× SV01-610 = 6x12/6x10, not 4x10/4x12); parts-only 4x12 $67.99 all-in (147539840465) reject; 6x10 open box $99.30 (wrong size, over cap); 137650652652 already reported.
- Broan ERV: cheapest $629.00 (ERVS100S new) — nothing near $300 new / $150 used caps.
- Panasonic ERV: cheapest $559.98+; auction FV-06VE1 open-box at $325+ $100.18 ship = $425.18 all-in w/ 4d left — over cap and will rise.
- SNZB-06P: $19.99 all-in single (137297937148, allisomori0 99.8% 8.6K — domestic, but matches the already-reported $19.99 UK-store price point); 3-pack $54.99 SONOFF STORE (296058594612, = already-reported 3-pack deal at $18.33/unit); 2-pack $35.99 = $18.00/unit (296634187925, SONOFF UK); 127897863660 already reported; 406125834553 over cap (watch-list retired).
- ThirdReality 3RSP02028BZ: cheapest $18.07 all-in (dlozano1993) — over the $10 cap.
- Zooz ZEN17: cheapest $52.90 all-in (respectech) — nowhere near the $17 steal cap.
- U.S. Solid MSV00010 brass 2-wire NC: $38.68 all-in (272602802091) — exact criteria match but OVER $35 cap; Best Offer available — watch-listed as near-miss.
- MSV00007 stainless new $24.12 (127785618853) and open-box $25.55 (358622208175) — already reported.
- ESP32-C3 SuperMini + MAX485: no eBay combo beats the ~$5 AliExpress baseline; combo sets $27.52+; cheapest separate path = board $6.19 (336316972323, Pittsford NY) + module $0.99 = $7.18 — moot, ESP32 already ordered, MAX485 reported above at $0.99.

## AliExpress (signed-in) — browser sweep, completed ~09:55 CDT

**NEW QUALIFYING:**
- **SONOFF SNZB-06P singles, item 3256812499653542 (AEVYVKV, 95.4%, 10,000+ sold) — "1 piece SNZB-06P" $14.90, standard shipping $1.99 (NOT express-only for singles; the $48.91 express option exists too). 4× $14.90 = $59.60 − 3% (2+ pcs) − $1.00 off over $30 ≈ $56.81 + $1.99 ship ≈ $58.80 ≈ $14.70/unit all-in — under the $22/unit cap and better than every eBay option.** Delivery Sep 30–Oct 11, 998 available. This is the singles path on the cancelled 4-pack listing — the 4-pack was $55.09 + $48.91 express-only shipping (cancelled); singles carry sane shipping. → REPORTED as follow-up to the cancelled 4-pack (ID already in seen list from the 06:27 run; noted as re-reported with new material facts).
- TOP-Smart-Home SNZB-06P (2255801069049654) $21.89 — worse than AEVYVKV singles; not reported.

**Verified, rejected:**
- Lux: 3256807897091013 ($7.79) and 3256812346952783 ($10.29) still don't state any lux range on the page — protocol/rejected again (no 0–100k claim).
- Tuya Zigbee plug 3256809666554523: Zigbee variant $9.41 confirmed, but only 9 left (WiFi variant 33 avail). Already ordered/reported — watch-list stock note only.
- MAX485 3256808071939310: $1.22 confirmed, only 7 left — all-in $3.21, still over the $1.50 re-order gate. eBay $0.99 beats it.
- ESP32-C3 SuperMini 3256807754944428: $3.70 C3 variant confirmed (the $1.61 cheapest variant is a Type-C cable). Already ordered.

## Overall verdict: 3 new qualifying finds (valve, MAX485, SNZB-06P singles path), all reported. Seen list + deal log + watch list updated.
