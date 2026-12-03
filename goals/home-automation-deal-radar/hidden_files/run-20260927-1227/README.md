# Run 2026-09-27 12:27 CDT — FB Marketplace sweep (subagent)

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 queries — completed ~12:33 CDT

Zero qualifying candidates. Raw JSON per query in `fb/`.

**Zero-result queries (4):** fantech-erv, tuya-zigbee-illuminance, tuya-temp-humidity-zigbee. (renewaire returned 1 false positive, see below.)

**Results by query (all FAIL vs spec):**

| Query | Results | New IDs (not in seen) | Verdict |
|---|---|---|---|
| RenewAire | 1 | 4315667448683329 — bella PRO air fryer $40, Gary IN (34 mi) | FAIL — air fryer, name-only FP ("AIR F...ER" match) |
| Fantech ERV | 0 | — | — |
| Keen Home Smart Vent | 1 | 28361040260199093 — Howeall WiFi register booster fan $76, Milwaukee WI (72 mi) | FAIL — known FP from 09:27 run |
| Tuya Zigbee illuminance sensor | 0 | — | — |
| Zigbee power monitoring plug | 6 | 1743361036781272, 1065031399738589, 1050637471213249, 1771446090659060, 2883759988675638 (computer monitors), 1592748015666098 (Toyota RAV4) | FAIL — all junk, no plugs |
| Zooz ZEN17 | 2 | 1396415979108820 — Zooz ZEN16 800LR $40, Cudahy WI (70 mi); 1059144113765080 — $5 "ZEN WALL ART" Wauconda | FAIL — ZEN16 = watch-list reject (above $35.95 new retail); wall art = known junk |
| 1/2" motorized ball valve | 10 | 1993700634670903, 3214333295427373, 1098514809354053, 4454508064805196, 1065097639573045 (manual ball/butterfly/gate valves), 1031775859696169 (bicycle kit), 1117142560978934, 1959935554668962 (bumper balls), 1370016685311046 (gas engine), 1584619793212659 — WaterCop WCDACT1 actuator-only $200, River Grove (10 mi) | FAIL — no qualifying motorized 1/2" NPT valve; WaterCop = known reject (actuator-only, 115VAC, 5.7× $35 cap) |
| 24VAC transformer | 9 | 1058469297061478 ($49 Bolingbrook), 1387078756875368 ($15 JOYLIT Skokie — 24VDC LED driver, wrong class), 2086127748654228 ($10 Morton Grove), 3536121333222533 ($20 Naperville), 1696784764746881 ($20 Glendale Heights), 1413542447411064 ($20 Glendale Heights), 2169932460401188 ($40 box of 18VAC New Lenox, wrong class), 1401540191903563 ($100 Kenosha), 28516235331341523 ($100 Linkind path lights Wheaton — landscape lights FP) | FAIL — no steal pricing; all ≈retail or wrong class (matches watch-list guidance) |
| ESP32-C3 | 1 | 1057950963744796 — 3pc ESP32-C3 SuperMini $10, DeKalb IL (57 mi) | FAIL — watch-list near-miss: no MAX485, over $5–8 set target, long drive |
| Tuya temp humidity Zigbee | 0 | — | — |
| Keen vent 4x10 | 2 | 1420533746689069 — Floor Choice 4Pk vent covers $20, Chicago (5 mi); 933974342592191 — $5 vent register, Valparaiso IN (42 mi) | FAIL — dumb vent covers/registers, not smart vents |

**FB verdict: nothing new qualified this run. Seen list untouched (no reported finds).**

## AliExpress (signed-in) — browser sweep, completed ~12:35 CDT

- **TS0222 lux:** NO range-stating listing. 3256807897091013 ($7.79) and 3256812346952783 ($10.29) still don't state the 0–100k range. NOTE: 3256807897091013's description now explicitly states "Z2MQTT Nonsupport! HomeAssistant (HA) Nonsupport!" — protocol-rejected regardless of price.
- **DS18B20 probe:** 3256812555746790 (Gleco, $7.22, 38 avail) title now reads "...Work With TUYA 2MQTT" but description still requires a gateway and explicitly says "NOT SUPPORT ZHA"; lead length ≥1m unstated — near-miss watch-list (conflicting listing claims), not reportable. 3256812609607586 ($8.83, only 6 left) still Tuya-gateway-only — protocol-rejected.
- **MAX485** (3256808071939310): $1.22, **only 5 left** (down from 7), all-in ~$3.21 — over $1.50 re-order gate.
- **Tuya Zigbee US plug** (3256809666554523): Zigbee variant $9.41, only 9 left, all-in ~$11.40 — over $10 cap.
- **ESP32-C3 SuperMini** (3256807754944428): C3 variant $3.70, 148 in stock. Combined set path ESP32+MAX485+shared ship ≈ $6.91 — under $8 set cap, but ESP32-C3 already ordered 2026-09-26 and eBay $0.99 MAX485 already reported → baseline note only.

**AliExpress verdict: no new qualifying finds.**

## eBay — browser sweep (pending)

## eBay — browser sweep, completed ~12:36 CDT (all-in = price + shipping, sorted price+ship lowest)

**NEW QUALIFYING:**
- **U.S. Solid 1/2" NPT motorized ball valve, N/C 9V 12V 24V AC/DC 2-wire SS304 — $24.50 + $3.50 ship = $28.00 all-in** (item 197457568756, pre-owned, mlsupplycompany 100% / 1.6K) — stainless SS304, NPT, normally-closed 2-wire, under $35 cap. → REPORTED, added to seen as `ebay:197457568756`.

**Near-misses (not reported):**
- SNZB-06P 296183549566: $19.90 + $3.00 = $22.90 — over cap by $0.90. mnxk5939 2-pack $35.99 ($18.00/unit) still worse than AEVYVKV AliExpress $14.70/unit.
- Keen 4x10 new 298708844650: $99.87 all-in — over $85 hard max. Keen 4x12 parts-only 147539840465: $67.99 — parts-only, excluded.
- Broan ERV: cheapest $629 (ERVS100S, was $849.95) — nothing near $300 new / $150 used caps. Panasonic ERV: cheapest $425.18 all-in auction / $580 BIN — nothing near caps.
- ThirdReality 3RSP02028BZ: cheapest $18.07 (377134753779, dlozano1993) — over $10 cap. 4-pack $50.99 = $12.75/plug, still over. SZ-ESW02 lot $18.99 = $3.80/plug but NO energy monitoring — excluded by filter.
- Zooz ZEN17: cheapest $52.90 all-in (227391254597) — far over $17 steal cap.
- ESP32-C3 SuperMini board cheapest $3.50 all-in (336777897449, chiphome); no ESP32+MAX485 combo set under $8 on eBay; MAX485 module alone (177536984618) $24.29 — irrelevant.

## Overall verdict: 1 new qualifying find (stainless NC ball valve $28.00), reported. Seen list + deal log + watch list updated.
