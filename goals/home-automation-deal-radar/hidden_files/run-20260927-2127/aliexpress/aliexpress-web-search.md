# AliExpress/Temu web-search leg — run 2026-09-27 21:27 CDT

Read-only search via browser_search; no login, no purchase. NOTE: AliExpress shows
personalized pricing for Gustavo's account; all prices below are public/displayed
listings as indexed by third-party crawlers or search snippets (NOT his account
pricing). Prices will drift and must be re-verified at checkout. Direct
browser_open fetches of aliexpress.com item pages FAILED this run (upstream fetch
timeout) — per-run constraint, not retried. Price/stock claims marked STALE where
the source cache is old.

## 1. TS0222 Zigbee 0–100,000 lux illuminance sensor (max $12)

### Candidate A — Tuya Zigbee Light Sensor, model TS0222 / _TZ3000_hy6ncvmw
- URL: https://www.aliexpress.com/item/1005008235484533.html
- Price/stock: NOT VERIFIABLE this run (page fetch failed). Listing TITLE (quoted in
  Koenkk zigbee2mqtt device-request issue #1320, authored from the listing) explicitly
  states "0-100000 LUX".
- ZHA/Z2M path: Z2M ships converters for TS0222 and TS0222_light (zigbee-herdsman-converters);
  the GitHub issue is a *successful* device-support request for this exact fingerprint,
  so Z2M support is verified. ZHA: works as generic TS0222; quirk status unknown.
- Verdict: **PROMISING BUT UNVERIFIED** — the first listing seen this hunt with the
  0–100k range explicitly stated AND a confirmed Z2M integration path. Price and any
  "Tuya gateway only / Z2MQTT nonsupport" disclaimer must be verified on the listing
  (or via Gustavo's account) before reporting as a buyable qualifier. NOT reportable yet.

### Candidate B — Tuya Zigbee Light Sensor, model TS0222 / _TZ3000_do6txrcw
- URL: https://www.aliexpress.com/item/1005007877339487.html
- Price/stock: NOT VERIFIABLE this run (page fetch failed).
- ZHA/Z2M path: a user successfully paired this exact fingerprint with Z2M (needed an
  external definition at Z2M 1.42.0, late 2024; likely built-in now). Range NOT stated
  in available evidence.
- Verdict: **PROMISING BUT UNVERIFIED** — confirmed Z2M pairing precedent, but the
  0–100,000 lux range requirement is not confirmed from the listing. Needs range + price
  verification. NOT reportable yet.

### Notes
- vdbrink's smart-home buy guide (updated 2026-09-23) lists the Moes TS0222
  (ZSS-ZK-THL, Z2M: TS0222_light) and generic Tuya TS0222 as the cheap lux-sensor
  picks, but their AliExpress links are affiliate short-links (unresolvable here).
- Do NOT touch: Moes ZSS-ZK-THL e-ink thermometer — known design flaw (temp sensor
  reads 0°C due to resets, "next to unusable"); also reported to need a Tuya gateway
  first. REJECT.

## 2. Zigbee DS18B20 probe (head + ≥1m lead), ZHA/Z2M, max $10

- Lead: https://de.aliexpress.com/item/1005008108312985.html — Zigbee temp probe with
  external probe + built-in relay, 5V USB powerable. HA community user confirms it works
  with ZHA *with a custom quirk*. Price ≈ €11.22 ≈ $13 → OVER the $10 cap; also has a
  relay (not a clean DS18B20 head) and needs a quirk.
- Verdict: **REJECT** (over cap, quirk-dependent, not a clean DS18B20 probe).
- No Tuya-gateway-only or new under-cap DS18B20 probe found this run. Previous
  Tuya-gateway-only candidates remain rejected.

## 3. SP3485 / MAX3485 3.3V TTL-to-RS485 module (for ESP32-C3)

- Watch item stays best: item 3256806645317623 @ $1.88, 7 left (from earlier run; not
  re-fetched this run).
- "TTL Serial Port To RS485 Converter Board Module Hardware Automatic Control
  Converter Module For Arduino Microcontroller" — $1.63, -50%, 4.9★, 4000+ sold
  (AliExpress wholesale search page, crawled ~18 days ago). Chip NOT confirmed as
  SP3485/MAX3485 in the snippet; "automatic" direction control may mean no DE/RE —
  unusable without verification. Verdict: **do not buy unverified; not better than watch item.**
- R411A01_3V3 3.3V Auto RS485↔TTL232 board (SP3485, "MAX3485 for FPGA/ESP8266") —
  $1.80–2.30 but MIN ORDER 5 pcs (Shenzhen Kwm Electronics); aliradar copy $1.85 now
  "no longer for sale". Verdict: **reject** (MOQ 5).
- WAVGAT MAX3485 module (WAVGAT authorization store) — $2.37 (aliradar, 151 days old,
  STALE). Worse than watch item.
- Electropeak SP3485 breakout $1.25 (US seller; shipping likely kills it for a single).
- Verdict: **no cheaper verifiable 3.3V SP3485/MAX3485 single-unit option this run.**
  Watch item ($1.88) stands.

## 4. Under-cap alternatives

### TS011F Zigbee US power-monitoring plug (max $10)
- Item 1005002344798281 (haozee official store, TS011F metering) referenced in kkossev's
  TS011F driver README; price not captured this run. Community (2024) paid ~£6/unit
  on AliExpress. No new buyable price verified. **No new qualifier.**

### TS0201 temp/humidity puck ($4–7)
- Reference listings: 1005003401903108 / 1005004744650232 / 1005002525279564 (TS0201
  fingerprints _TZ3000_bguser20 etc., confirmed ZHA/Z2M). No current price captured
  this run. Note: TS0201 (_TZ3000_bguser20/xr3htd96) reporting period is hardcoded to
  5 min, non-configurable; mixed Z2M interview reports — flag at buy time. **No new qualifier.**

### SNZB-06P mmWave (max $22)
- Item 1005006252241967 (imall cache, 84 days old — STALE): **$14.90**, ships from China.
- Under the $22 cap and under the earlier-seen $21.89 all-in — BUT the SNZB-06P plan is
  DEAD per 2026-09-27 decision (superseded by the tiered presence-sensor hunt with
  wenzhi M100 5.8G Wall ZigBee at $12.14). **Informational only; not a qualifier.**
- Item 1005007403398344: $17.09 (STALE, 169 days old). Same status.

### 1/2" NPT motorized ball valve (max $35, NPT only)
- No under-cap AliExpress buyable found. Alibaba/wholesale signals: CR02 1/2"-2" 12V DC
  brass ball valves $6.50–9.00 at MOQ 100; CWX-15 1" stainless $33.84 (wrong size, DN25);
  Shenzhen Toyi 1/2"–1" motorized ball valve $9.88–11.98 MOQ 1 SET (accio, 22-day crawl,
  manufacturer — unconfirmed NPT + import/ship unknowns). Nothing verifiably potable,
  NPT, single-unit, all-in under $35 this run. The eBay leg carries this item.
  **No new qualifier.**

### ESP32-C3 / ESP32 modules
- Already purchased on AliExpress (Processing, 2026-09-26). No action.

## 5. Passive radar / genuine steals
- Nothing found at ~half retail on HA-compatible gear this run.

## Fetch failures (gaps to retry next run)
- browser_open of aliexpress.com/item/1005008235484533 and /1005007877339487 both
  failed with upstream fetch timeout (not a policy denial); constrained not to retry
  this run. Re-fetch next run to confirm Candidate A/B price + range + gateway
  disclaimer.
