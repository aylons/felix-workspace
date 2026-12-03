# Run 2026-09-27 21:27 CDT — sweep summary (full: FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 11 rotated queries

Raw JSON per query in `fb/`. Rotated this run (set B): Broan ERV, Panasonic ERV, heat recovery ventilator, Keen Home Smart Vent, mmWave Zigbee, Zigbee power monitoring plug, Zigbee DS18B20 probe, Zooz ZEN17, 1/2" motorized ball valve NPT, ESP32-C3, Tuya temp/humidity. Each run used a --max-price matching the category cap.

Zero qualifying candidates:
- Broan ERV (0), Panasonic ERV (0), mmWave Zigbee (0), Zigbee power plug (0), DS18B20 probe (0): no results.
- heat recovery ventilator (2): FitRx heating pad $20 Bridgman MI; Honeywell 360 surround heater $20 Milwaukee — noise.
- Keen Home Smart Vent (1): Howeall WiFi register booster $76 Milwaukee — known FP (WiFi, not Keen).
- Zooz ZEN17 (1): "ZEN WALL ART" $5 Wauconda IL — known FP.
- motorized ball valve NPT (1): GHM pneumatics solenoid 1/4" $10 Oak Lawn — excluded (solenoid).
- ESP32-C3 (1): 3pc ESP32-C3 SuperMini $10 DeKalb IL — known near-miss (no MAX485, over $5–8 set target, 57 mi).
- Tuya temp/humidity (1): wood clock with temp/humidity display $5 Chicago — noise.

## eBay — delegated subagent, completed ~21:34 CDT (all-in = price + shipping; no tax for Gustavo)

**NEW QUALIFYING:** none. Raw findings in `ebay/ebay-findings.md`.
- Item-page fetches failing with upstream transport timeouts — all prices from search-crawl snapshots; nothing could be promoted past watch status.
- Keen vents: POWERSCALE 4x10 booster fan $56.06 (327088896428) — not Keen, no Zigbee → FAIL. No under-cap Keen listings.
- ERV/HRV: RenewAire Breeze BR130 used $553.59 all-in (over $150 used cap); no Fantech; Panasonic hits were bath fans.
- SNZB-06P: item 406125834553 still over cap ($22.99; $22.09 w/ coupon); bulk tier unverifiable.
- Zigbee plugs: Sercomm 5-pack $32.99 (no monitoring) → FAIL; Tuya 4-packs w/ monitoring $54.59–54.75 (~$13.65/ea) → over cap.
- Ball valve: MSV00010 watch-list re-check (item 272602802091) BLOCKED again (transport timeout) — stays on watch list.
- ESP32+RS485: eletechsup item is a relay module, not TTL module → FAIL; no 3.3V RS485 modules found.
- ZEN17: no results. Passive radar: nothing.
- NEW watch candidates: Akamatis "Human Presence Sensor v2.1 for HA, WiFi (LD2410C)" (397024377278) and "SKOPOS" LD2450 + ESP32-C3 (397219654094) — ESPHome = valid HA path, prices unverifiable (fetch failing) → browser re-check next run.

## AliExpress — subagent web-search leg + live-browser read-only re-check, completed ~21:36 CDT

Web search (no sign-in): **no new qualifiers**. TS0222 critical gap: item 1005008235484533 (TS0222 / `_TZ3000_hy6ncvmw`) — title explicitly states "0-100000 LUX" AND Z2M has a successful device-support converter for this fingerprint — the first listing with BOTH range and Z2M path; but direct page fetch failed (upstream timeout), so price and any "Tuya gateway only" disclaimer remain unverified → NOT reportable yet. Retry next run. Candidate B 1005007877339487 (TS0222 / `_TZ3000_do6txrcw`) has Z2M pairing precedent but range unconfirmed. Moes ZSS-ZK-THL rejected (known design flaw). Only new DS18B20 probe lead (1005008108312985) is ~$13, over cap, quirk-dependent. No cheaper verifiable 3.3V SP3485 module than the $1.88 watch item.

Live re-check of all 9 known items: 8 unchanged (price + stock). **FLAGGED: SONOFF SNZB-06P (3256812499653542) — standard $1.99 shipping on the 1-piece variant is GONE; both variants now show Express-only $48.91** → 1-piece $63.81 all-in, 4-pack $104 all-in. The singles path from the 09:27 run is dead. (SNZB-06P plan is dead anyway — superseded by the tiered Wenzhi M100 hunt.)

## Verdict

**No new qualifiers this run.** Seen list untouched. Watch list updated: SNZB-06P AliExpress path retired (shipping regression); TS0222 candidates 1005008235484533 / 1005007877339487 promoted to watch-for-price-verification; MSV00010 item 272602802091 still unverifiable (3 runs); Akamatis/SKOPOS ESPHome presence sensors added as price-unverified watch candidates.
