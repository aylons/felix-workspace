# AliExpress price re-check — 2026-09-27 18:27 CDT run

**Status: ITEM-PAGE RE-CHECK NOT COMPLETED — fetch-layer failure.**
The per-item live price/stock re-checks could not be performed from this
subagent. AliExpress item pages (`www.aliexpress.us/item/<id>.html`) are
unreachable from this environment:
- `3256807897091013` → browser.open RECV_TIMEOUT (no HTTP status returned)
- `3256812609607586` → browser.open RECV_TIMEOUT
- `3256812346952783` → fetched successfully but rendered EMPTY (anti-scrape
  shell; AliExpress returns a near-blank page to this fetcher)

Dev/runtime instruction forbids retrying the failed fetch (including with
changed arguments or via another tool/endpoint, e.g. curl scraping). This
subagent also has no live-browser / sign-in access; prior runs' signed-in
checks were done from the parent's browser session. **Recommendation: re-run
the nine item checks from the parent's signed-in AliExpress browser session.**

## Item checklist (last-known values from watch-list / deal-log)

| Item ID | Last known | Gate / cap | Check status |
|---|---|---|---|
| 3256807897091013 (TS0222 lux $7.79) | "Z2MQTT Nonsupport! HomeAssistant (HA) Nonsupport!" present → protocol-rejected | need 0–100k range stated | NOT CHECKED — page timed out |
| 3256812346952783 (lux $10.29) | no range stated | need 0–100k range stated | NOT CHECKED — page rendered empty |
| 3256812555746790 (Gleco DS18B20 probe $7.22) | desc requires Tuya gateway, "NOT SUPPORT ZHA" → protocol-rejected | ZHA/Z2M support | NOT CHECKED |
| 3256812609607586 (Daily Home Sensors probe $9.54, 6 left) | Tuya-gateway-only, NOT SUPPORT ZHA; rose $8.83→$9.54 | ZHA/Z2M support, ≤$10 | NOT CHECKED — page timed out |
| 3256808071939310 (MAX485 $1.22, 5 left) | all-in ~$3.21 vs $1.50 re-order gate → over gate; Gustavo declined 5V modules, wants 3.3V-native (SP3485/MAX3485) | $1.50 all-in gate | NOT CHECKED |
| 3256806645317623 (3.3V SP3485 module $1.88, 7 left) | ~$3.87 all-in single; over $5–8 set budget paired with ESP32-C3 $3.70; matches Gustavo's 3.3V preference | set budget $5–8 | NOT CHECKED |
| 3256809666554523 (Tuya Zigbee US plug $9.41, 9 left) | all-in ~$11.40 vs $10 cap → over | $10 cap | NOT CHECKED |
| 3256807754944428 (ESP32-C3 SuperMini $3.70) | variant-confirmed price | informational | NOT CHECKED |
| 3256812499653542 (SNZB-06P singles $14.90 + $1.99 ship) | singles path viable; 4-pack $55.09+$48.91 express shipping = dead; 4× singles ≈ $58.80 ≈ $14.70/unit | report only if better unit price | NOT CHECKED — web search mirrors only stale (imall.net crawls 84+ days old) |

## Fresh search 1: TS0222 illuminance sensor with explicit "0-100000 LUX" range

Query: `Tuya TS0222 Zigbee illuminance sensor "0-100000 LUX" AliExpress`.
**Result: no buyable listing found.** The only range-relevant hit is the
Zigbee2MQTT device-request issue quoting `_TZ3000_hy6ncvmw` with
"Device Description: ...0-100000 LUX" referencing AliExpress item
`1005008235484533` — the same listing already known to be a 404/dead.
All other hits were unrelated (0–1000 lux indoor models, MOES manuals,
WiFi models). → Still no range-verified 0–100k lux TS0222 listing;
the two lux candidates remain unverifiable on range.

## Fresh search 2: Zigbee DS18B20 probe, ≥1m lead, ZHA/Zigbee2MQTT

Query: `Zigbee DS18B20 temperature probe external waterproof 1m lead support
Zigbee2MQTT ZHA AliExpress`.
**Result: no qualifying new listing.** Hits were: bare 1-Wire DS18B20
waterproof probes (no Zigbee radio/head), Alibaba MOQ listings, an eBay
probe from Shenzhen with $7.96 shipping, and unrelated manuals. → No new
Zigbee DS18B20 probe qualifier under $10.

## Verdict

- **Genuine price drops: none confirmed** (no live prices obtainable this run).
- **New qualifiers: none.**
- Action needed: re-run the nine item checks from the signed-in parent
  browser session; several are time-sensitive (MAX485 "5 left",
  Daily Home Sensors probe "6 left", Tuya plug "9 left").
