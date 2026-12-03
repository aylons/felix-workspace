# AliExpress leg findings — run 2026-09-28 03:27 CDT

Read-only: no sign-in, no cart, no purchase.

## NEW QUALIFYING FINDS

**None this run.** Live AliExpress page fetches all failed (see Constraints), so no
live price/stock/description verification was possible — and the standing rule is
that nothing may be promoted to qualifying without live-page verification. No
watch-item price changes could be confirmed; no new candidates reached the
qualifying bar.

## Constraints (gaps)

- `browser.open` on `aliexpress.us/item/<id>.html` failed **3 of 3** attempts with
  upstream `RECV_TIMEOUT` at the fetch tier (same infrastructure failure as the
  2026-09-27 21:27 run). Developer recovery directive: `continue_without_tool`,
  not retried with changed arguments.
- Failed items: 1005008235484533, 1005007877339487, 3256806645317623.
- Consequence: ALL watch items below carry over their last verified values from
  the 2026-09-27 21:27 live re-check; nothing re-verified live this run.
- Evidence this run comes from `browser.search` only (imall/alitools price
  caches — most 75–150 days stale, GitHub device-issue databases, Alibaba/accio
  wholesale listings). Prices quoted from search are marked STALE.

## Watch-item status (unchanged since 2026-09-27 21:27 live check)

1. **TS0222 lux candidate A — 1005008235484533** (`_TZ3000_hy6ncvmw`): title
   "0-100000 LUX" re-confirmed via Koenkk zigbee2mqtt device-request issue #1320
   (GitHub search hit this run). Live fetch failed; the 00:27-run seen-note says
   DELISTED. Treat as likely gone; retry the fetch next run to settle it.
2. **TS0222 lux candidate B — 1005007877339487** (`_TZ3000_do6txrcw`): Z2M pairing
   precedent re-confirmed via koenkk/zigbee2mqtt#25449 (external definition,
   now likely built-in). Price and 0–100k range still unverified — NOT reportable.
3. **DS18B20 probes — 3256812555746790 ($7.22, Gleco)** and **3256812609607586
   ($9.54, 6 left)**: no live re-check possible. Gleco "TUYA 2MQTT" title claim
   and both "NOT SUPPORT ZHA" disclaimers remain unverified changes.
4. **3.3V RS485 module — 3256806645317623 ($1.88, 7 left)**: still the cheapest
   *verifiable* 3.3V SP3485/MAX3485 single-unit option. Web signals this run:
   accio R411A01_3V3 $1.90–2.07 MOQ 5 (reject, MOQ); Electropeak SP3485 breakout
   $1.25 (US seller, 226-day crawl; free ship only over $35 — single unit loses
   to watch item all-in); "automatic" TTL→RS485 boards $1.63 unverified chip —
   not buyable unverified. Watch item stands.
5. **ESP32-C3 SuperMini — 3256807754944428 ($3.70 baseline)**: no fresh signal;
   YouTube affiliate caches show $2.15 (148-day stale, unresolvable link). Stands.
6. **Tuya Zigbee lux — 3256807897091013 ($7.79) / 3256812346952783 ($10.29)**:
   no new signals this run.
7. **Tuya Zigbee US plug — 3256809666554523 ($9.41)**: no new price signals.
   (S31 Lite zb note: on/off-only, NOT power-monitoring — stays struck from the
   plug target list.)
8. **SNZB-06P — 3256812499653542**: singles path DEAD (Express-only $48.91
   shipping). Plan superseded by the tiered Wenzhi M100 presence hunt anyway.
   imall stale caches: $14.90 (1005006252241967, 84d), $17.09 (1005007403398344,
   169d), $22.90 (1005006344791800, 87d). Informational only.
9. **TS0201 puck ($4–7 target)**: kkossev ZHA/Z2M fingerprints re-confirmed
   (`_TZ3000_bguser20`, `_TZ3000_xr3htd96`); reference listings
   1005003401903108 / 1005004744650232 still standing but prices unverified this
   run. imall stale caches $7.19 (CORUI, 111d) and $7.82 (1005004862262768, 93d)
   — borderline above target, unverified. No qualifier.
10. **ERV/HRV**: no AliExpress residential-unit deals found. Reference: Panasonic
    BalancedHome FV-15VE1T retails $1,292.99 at Home Depot (fresh crawl, 6h).
    Nothing ≤ $300 new. The eBay leg carries this item.

## Rejections (this run)

- Moes ZSS-ZK-THL e-ink lux/thermo (100500...): still REJECT — 0°C temp-sensor
  design flaw + Tuya-gateway dependency.
- Alibaba DS18B20 probe showroom hits: MOQ 10–500, wholesale noise — no
  single-unit Zigbee probes under cap.
- Tuya WiFi plugs, Bluetooth lux sensors, soil moisture probes: excluded per
  protocol filter; none were serious candidates.

## Cross-check against ha-radar-seen.json

No item was promoted to qualifying this run, so no new IDs were added to the
seen list and nothing is re-reported. The 3256812499653542 SNZB-06P dead-shipping
note from the 00:27 run remains valid and need not be repeated.

## For next run

- Retry live fetches of all watch items — especially 1005008235484533
  (settle delisted-vs-fetch-failure) and the Gleco probe 3256812555746790
  (settle the "TUYA 2MQTT" title change and any "NOT SUPPORT ZHA" wording).
