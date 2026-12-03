# Run 2026-09-28 06:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 rotated queries (set A)

Raw JSON per query in `fb/`.

Zero qualifying candidates:
- RenewAire (1): Porsche 911 air filter $75 — noise.
- Fantech ERV (0), Tuya Zigbee illuminance (0), SNZB-06P (0), motorized damper (0): no results.
- energy recovery ventilator (2): 24x16 glass-block ventilator $40 (11 mi); Panasonic WhisperChoice bath fan $180 (38 mi) — noise.
- Keen Home Smart Vent (1): Howeall WiFi register booster $76 (72 mi) — known FP (WiFi, not Keen).
- ThirdReality smart plug (14): all WiFi plugs (Amazon, Wemo, Kasa, Geeni, My Touch) — noise; Mundelein 4-pack $10 is known checked-and-rejected (generic WiFi).
- Zigbee temperature probe (7): INKBIRD dual probes $40 (non-Zigbee), meat/thermocouple probes, temp controller — noise.
- Z-Wave relay (1): Zooz ZEN16 $40 Cudahy WI (70 mi) — known (above $35.95 new retail).
- CR02 ball valve (15): all MANUAL ball valves ($4–$99) — noise.
- 24VAC transformer (10): Honeywell humidifier/AT120B and 40VA control transformers $20 each ≈ retail; $10 Morton Grove "Transformer" is the known audio-transformer FP (00:27 run); Linkind path lights — noise.

Verdict: no new qualifiers on FB; no new listing IDs worth detail-verification. Known FPs unchanged.

## eBay — delegated subagent, completed ~06:30 CDT (all-in = price + shipping; no tax)

**NEW QUALIFYING FINDS: none.** Raw findings in `ebay/ebay-findings.md`.
- Keen vent 4x10/4x12: nothing live; POWERSCALE B410 booster fan $56.06 (FL) — not a Keen zone vent, rejected.
- TS0222/TS0601 0–100k lux: zero eBay listings.
- Zigbee DS18B20 probe: bare probes only, no Zigbee head — rejected.
- TS0201/SNZB-02D puck: SNZB-02D singles $20.99+ — over $4–7 target (already satisfied via AliExpress).
- SNZB-06P item 406125834553: $17.99 + $5.00 = $22.99 all-in ($22.09 w/ SONOFFFALL26, exp Oct 8) — still over $22 cap; watch retired.
- Monitoring plugs: no live TS011F; ThirdReality 3RSP02028BZ (ebay.ca) $18.27 + $27.74 intl ship — way over $10 cap.
- Ball valve: Atlantic Valves 1/2" SS NC 2-wire $74.95 — over cap; no new qualifying valve.
- ESP32+RS485 set: eletechsup 376537132138 confirmed live (updated Sep 22), price still unverifiable — stays on watch.
- ERV (this run's rotation: "Broan ERV"): only an ended $379.99 unbranded single-room unit — nothing qualifying. **Next run's rotation query: "Panasonic ERV".**
- Dampers/relays: nothing at steal pricing; ZEN17 absent. Near-miss: Honeywell ARD6TZ 6" motorized damper $50.00 BIN on PicClick (~3wk-old crawl) — stale, secondary category, not reportable.
- Caveat: all eBay item-page fetches failed with upstream transport timeouts (3rd consecutive run) — all prices are search-crawl snapshots.

## AliExpress — delegated subagent, completed ~06:29 CDT

**NEW QUALIFYING FINDS: none.** Raw findings in `aliexpress/aliexpress-findings.md`.
- Live aliexpress.us item-page fetches failed with upstream RECV_TIMEOUT — **three runs in a row** (21:27, 03:27, 06:27); recovery directive continue_without_tool used, no retries. Nothing live-verified; watch items carried at last-verified values.
- TS0222 lux A (1005008235484533): DELISTED (404, 00:27 run) — treat as gone.
- TS0222 B (1005007877339487): Z2M pairing precedent confirmed; range unconfirmed, price unverified.
- Gleco probes ($7.22/$9.54): protocol-rejected (NOT SUPPORT ZHA/gateway-required).
- Tuya lux 3256807897091013 ($7.79, explicit HA/Z2MQTT-nonsupport — rejected) / 3256812346952783 ($10.29, range unstated).
- Tuya Zigbee US plug 3256807569576186: carried $9.41 (under $10 cap) — watch.
- TS0201 puck: stale caches $7.19–$7.82, no buyable lead under $4–7 target. ESP32-C3 baseline $3.70.
- Side note: SP3485 search surfaced electropeak.com $1.25 — non-sweep channel, informational only.

## Run verdict

**No new qualifiers this run.** Seen list untouched. Watch list carried forward: MSV00010 (272602802091, $38.68/Best Offer — re-check BLOCKED 3rd consecutive run), eletechsup combo (376537132138), SKOPOS (397219654094, price unverified), Akamatis (397024377278) now treated as DELISTED (fetch 500 + zero item-ID search results), TS0222 B (unverified), Gleco probes, SP3485 module ($1.88), Tuya plug ($9.41). Next ERV rotation query: Panasonic ERV.
