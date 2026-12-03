# Run 2026-10-03 18:27 CDT — sweep summary (FB + AliExpress + eBay + Mercari/OfferUp)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set A; ERV rotation: "RenewAire")

Raw JSON per query in `fb/`. All 12 queries exit=0, no errors.

Genuine zero-result queries (empty `data[]`, not errors): RenewAire, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US,
Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (IDs cross-checked against seen list):
- 1/2" motorized ball valve NPT (2 hits): Apollo 3" manual $500 Elk Grove Village
  (2160366424510445, known FP — manual, wrong size, over cap); Lot of plumbing
  materials $105 Joliet (1774084917133119, known noise — no motorized auto-return unit).
- ESP32-C3 (1 hit): 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796,
  already rejected — no MAX485, ~retail/board).
- Zigbee door/window sensor (5 hits): Shelly Door/Window 2 $18 Milwaukee
  (1803540160821682, already rejected — WiFi) + 4 car listings (keyword noise).
- Zooz ZEN17 (1 hit): Le Creuset Zen Kettle $80 Arlington Heights
  (4389579254688359, known FP) — keyword noise.

No Keen vents listed. No RenewAire residential ERV. No detail-verification candidates.

## AliExpress — single probe

- curl aliexpress.us item 3256809666554523 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302 redirect loop (3 redirects), 0 bytes — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
  MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

14 queries (watch re-checks + target sweeps + RenewAire ERV rotation).
**No qualifiers.** Logged separately on the goal ("eBay radar sweep 2026-10-03 18:27").
- MSV00010 (272602802091): 29th consecutive unverifiable run (no index hit at all) — carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): still live $15.99–$18.04 BIN; model unconfirmed as ZY-M100-S, motion-only variants admitted — lead only.
- Lead 146261711152 (unbranded Zigbee plug 4-pack): STILL DEAD (out of stock, seller away until Oct 24, $54.75 = $13.69/unit, over $10 cap).
- HSH-Flo 1/2" NPT brass CR-04 auto-return NC $33.01 BIN (PicClick 121822478154 / 196464110589, ships Suzhou CN) — under cap but no lead-free/NSF-61 confirmation → not reportable.
- TS0222 0–100k lux lead (aliexpress:1005008235484533): no current listing; GitHub device-request confirms TS0222 `_TZ3000_hy6ncvmw` = 0–100k lux model with Z2M converter — item stays delisted.
- Akamatis 397024377278: still delisted.
- SNZB-06P single 406125834553: $17.99+$5 ship = $22.99 all-in (coupon ~$16.91 shown in index) — under $22 cap but NOT reportable (superseded by Wenzhi M100 tiered hunt).
- Rejected: SNZB-02D singles $15.99–$67.45 (over $4–7 target); bare DS18B20 cables; WiFi probe switch; SONOFF S40ZBTPB Lite $12.99 (no energy monitoring); eletechsup ESP32-C3 relay combo 376537132138 $27.52 all-in (over cap); ZEN17 retail-only $36.95–$38.95 (TheSmartestHouse $22.95 open-graph price is an open-box variant, non-eBay, not under ~$17 steal threshold); RenewAire BR130 used $400+$153.59 ship (over cap); no Keen vents.
- NEW WATCH (not reportable): **Honeywell T6 Pro Z-Wave TH6320ZW2007, used, $36.99 + $6.03 ship** (Charlotte NC reseller, eBay item 127509625229) — well under the $89.99 budget but OUT OF STOCK. Flag for restock checks.
- Passive radar: nothing near the ~half-retail steal threshold.

## Mercari/OfferUp — delegated browser task (first daily sweep; Gustavo's signed-in sessions)

- **OfferUp: 3 QUALIFIERS** (reportable):
  1. Broan ONE ERV BLP150E75NS-PC, new, $250 (down from $400), Lombard IL — same model as the 2026-09-26 $250 Addison reference deal.
  2. Hubitat C-7 new in box, $50, Naperville IL (~1/3 of $149.95 retail; local-LAN HA integration).
  3. Axis Gear motorized shade driver, brand new, $20, Chicago (~1/10 of ~$199; Zigbee GR-ZB01-W in Z2M device list).
- Near-misses: 6" Clean Comfort in-duct damper $75 Northbrook (not quite half of ~$130); generic "Zigbee Smart Plug" $10 Chicago (monitoring unverifiable); Tuya clamp-on valve $25 Chicago (not ball-valve body); Zen57 $25 Plainfield (wrong model, over threshold); S31 Lite $8 (no monitoring); Keen 4x10 faceplates $25 (excluded category); Sylvania SMART+ 4-pack $20 Lombard (BLE/HomeKit variant); Sonoff WiFi 4-pack $28 (WiFi); T6 Pro unverified $50/$45; cloud hubs rejected (SmartThings V3 $30, Aeotec $70, Wink $21); Fantech $25 Palos Park (inline fan, not ERV).
- **Mercari: BLOCKED** — Cloudflare "verify you are human" challenge on both visits; no sign-in confirmation, no results. Per once/day rule, next Mercari attempt is 2026-10-04.

## Run verdict

**3 qualifiers on OfferUp — reporting to main chat.** Broan ONE ERV (BLP150E75NS-PC) new $250 Lombard (reference-deal model reappears); Hubitat C-7 new $50 Naperville; Axis Gear shade driver new $20 Chicago.
FB: nothing. AliExpress: bot-wall, watch carried. eBay: no qualifiers; T6 Pro Z-Wave used $36.99 lead out of stock — restock flag on watch-list. Mercari: blocked by Cloudflare challenge, retry tomorrow.
Next run: query set B, ERV rotation "Fantech ERV".

