# Run 2026-10-04 00:27 CDT — sweep summary (FB + AliExpress + eBay + Mercari/OfferUp)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "Fantech ERV")

All 12 queries exit=0, no errors. Raw JSON per query in `fb/`.

Genuine zero-result queries (empty `data[]`): Fantech ERV, Flair Smart Vent,
Zigbee light sensor 100000 lux, human presence 24GHz, human presence 5.8GHz,
Tuya mmWave Zigbee, Tuya Zigbee waterproof probe, S31 Lite zb, MAX485.

Noise hits, all rejected without detail verification:
- ThirdReality query (9 hits): 15Amp camping plug $10 Newark (adapter, not smart plug);
  2 Alexa/WiFi smart plugs + ext cords $25 Chicago (WiFi, no monitoring); power
  inverter $100 Racine; Friedrich Smart AC $300; Dell PowerEdge T440 $800; ArkPak 730
  $290; Orbea bike $1,650; 2 Volvo plug-in hybrids $66k/$79k.
- U.S. Solid valve query: 1999 Dodge Ram 2500 $5,500 Garden Prairie (vehicle).
- ZEN17 query: Le Creuset Zen teapot $50 Mokena (keyword noise, again).

No Keen vents. No Fantech/residential ERV. No detail-verification candidates.

## AliExpress — single probe

curl aliexpress.us item 3256809666554523 (Tuya Zigbee US plug, carried at $9.41 all-in)
→ HTTP 301 redirect, 263 bytes — bot wall. Per protocol: carried, no further attempts.
Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

13 queries (6 watch re-checks + 6 target sweeps + "heat recovery ventilator" ERV rotation).
**No qualifiers.** Seen-list updated with appended_20261004_0027_ebay.
- MSV00010 (272602802091): 36th consecutive unverifiable run (only Amazon/USSolid mirrors in index) — carried at $38.68/Best Offer (over $35 cap). Bonus: Amazon index for B06XCZ35NB re-confirms USS-MSV00004 = 3-wire 2-point control, "Auto Return: NO" — that near-miss elimination stands.
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): still live on PicClick mirror — $18.04 (25d 18h) / $16.99 BIN (2d 6h, time-sensitive) / $15.99 (22d 4h), 2 avail, 0 sold. Model still unconfirmed as ZY-M100-S; motion-only variants admitted — lead only.
- Lead 146261771152 (unbranded Zigbee plug 4-pack): CONFIRMED STILL DEAD — fresh eBay snapshot: out of stock, seller away until Oct 24, $54.75 = $13.69/unit, Sri Lanka + import fees, over $10 cap. (Task ID was a digit transposition of seen-list ID; checked both.)
- T6 Pro Z-Wave (127509625229): only stale crawls (247-283 days); no restock, no price — carried out-of-stock at $36.99+$6.03.
- Akamatis 397024377278: no matching items anywhere — stays DELISTED. TS0222 lux lead: zero eBay results.
- SNZB-06P single 406125834553: $17.99 (sale ends ~6d), coupon $16.91 + $5 ship = $22.99/$21.91 all-in, 87 avail/86 sold — under $22 only via coupon, but superseded by Wenzhi M100 — not reportable, trend only. 3-pack 296606508772 unchanged $54.99.
- Rejected: Atlantic Valves 1/2" SS auto-return $74.95 (over cap); brass 3-way 220VAC $31.45 (wrong voltage, no auto-return); pneumatic/Belimo excluded; S40ZBTPB Lite $12.99 on/off only; Sercomm 5-pack, SZ-ESW02 5-pack (no monitoring); Kasa KP125M (WiFi); ThirdReality 820116914094 wireless switch (known FP); eletechsup ESP32-C3+RS485 relay $27.52 all-in (over $8 cap); ESP32-S3 box $65.75; Keen vents only POWERSCALE B410 4x10 booster $49.99 (not Keen/Zigbee, known FP); TS0601 lux zero site results.
- ERV rotation ("heat recovery ventilator"): RenewAire BR130 used $400+$153.59 ship (over used cap); ended China 220V unit dead. Next rotation wraps to "Broan ERV".
- Passive radar: nothing near the steal threshold. All from search-index snapshots — no live inventory claims.

## Mercari/OfferUp — delegated browser task (first daily sweep; Gustavo's signed-in sessions)

- **Mercari: BLOCKED 3rd day running** — Cloudflare "verify you are human" challenge on both visits; not solved per rule, no results. Next attempt 2026-10-05.
- **OfferUp: 6 NEW QUALIFIERS** (all verified live today, added to reported_ids; deal-log appended):
  1. Axis Gear Blinds System (solar/battery, app-based), used normal wear, $35 Chicago — ~14% of ~$250 retail; Z2M community converter; caveat Axis defunct (app setup risk).
  2. Smart Electric Water Valve (arm-style clamp-on Tuya Zigbee controller), new, $25 Chicago — ~50% of $40-60; Z2M; NOT the inline 1/2" auto-return spec valve — heads-up only.
  3. Sylvania SMART+ Wall Switch 4-pack, new, $20 Lombard — ~17-20% of retail; HomeKit variant local via HA HomeKit Controller (BLE, needs proxy).
  4. AEOTEC Heavy Duty Smart Switch ZW078-A 40A Z-Wave relay, new, $25 Western Springs — ~25% of $90-100; Z-Wave JS local; also candidate for water-heater/purge-loop load switching.
  5. 2x ecobee Enhanced (ecb601), used, $50 each Palatine — ~26% of $190; HomeKit local path exists but ecobee is cloud-first (conflicts with local-only preference); seller reports heat-pump compatibility issue — echoes the dual-fuel staging questions.
  6. Yesterday's 3 qualifiers all still live (Broan ONE ERV $250 Lombard, Hubitat C-7 $50 Naperville, Axis Gear $20 Chicago) — UUIDs backfilled into reported_ids.
- Near-misses: Pirouette/PowerView $125 Chicago (hub not included ~$200 retail, size/qty unstated, battery missing); RenewAire $700 Wheaton (over cap); Keen faceplates; generic Zigbee plug (monitoring unverified); 3/4" 110V valve (wrong size/voltage); 24VAC transformer (29VAC unloaded, at retail); 6" damper $75 (retail); Centralite stat $55; Kwikset 916 $60 (repair attempt); SONOFF dongle $30 (retail); S31 WiFi 4-pack (rejected); NSPanel Pro (cloud); cloud hubs (rejected).

## Run verdict

**5 new qualifiers on OfferUp — reporting to main chat.** FB: nothing. AliExpress: bot-wall, watch carried. eBay: no qualifiers; coolo mmWave lead still live ($15.99/$16.99 BIN ~2d left / $18.04, model unconfirmed); T6 Pro Z-Wave no restock; MSV00010 36th unverifiable run.
Next run: query set A, ERV rotation "Broan ERV".
