# AliExpress half — raw evidence, run 2026-09-26 18:27 CDT
Method: browser.search (text) + browser.open on canonical aliexpress.us/item/<id>.html URLs. AliExpress item pages returned empty/error upstream; prices verified only via search snippets/mirrors — treat as indicative.

## 1. Illuminance — TS0222 0–100000 lux (carry-forward leads)
- 3256807897091013 (~$7.79) and 3256812346952783 (~$10.29): aliexpress.us/item pages fetched empty; no live price/range confirmation this run.
- Z2M device page (fetched live): TS0222 exposes illuminance in lx (illuminance_calibration, illuminance_precision, illuminance_raw options) — but NO documented max range on the page.
- Tuya ZXHZD-01 docs (a TS0222-family device) state 0–2000 lux — that variant fails the 0–100000 requirement; the outdoor TS0222 variants claiming 0–100000 lux cannot be distinguished from listing snippets, and neither candidate listing states the range.
- VERDICT: NEAR-MISS — keep hunting a TS0222 listing that explicitly states "100000lux"/"0-100000"; do not buy either candidate until range confirmed.

## 2. Plenum probe — complete Zigbee DS18B20 (controller head + ≥1m lead)
- No complete Zigbee probe sensor found. All results are probe-only (MOKCUM red digital probe $1.99, Aideepen DS18B20 probes $1.08) — REJECTED per spec (no Zigbee head). LoRaWAN Dragino LSN50v2-D20 is LoRa not Zigbee — REJECT.
- VERDICT: none found on AliExpress/web this run.

## 3. mmWave — SNZB-06P cheaper alternative (vs reported $21.89 all-in, 2255801069049654)
- imall mirror: aliexpress item 1005006252241967 at $14.90 (crawled 83 days ago — stale). Live page fetch failed (RECV_TIMEOUT, instructed not to retry). Shipping unknown; even at $14.90 + Choice free shipping it would beat $21.89, but unverifiable.
- Alibaba: SNZB-06P $7.60–10.12 with MOQ 10 pieces — not a retail single unit; also B2B, reject for this purpose.
- VERDICT: NEAR-MISS — re-check 1005006252241967 next run with working page access. The reported $21.89 TOP-Smart-Home Store unit (2255801069049654, in seen list) remains the best VERIFIED price.

## 4. Ball valve — CR02/CR03-family DN15 1/2" on AliExpress
- Stale mirrors only (crawls 80–200+ days old): CWX-15 DN15 brass CR01–CR05 ~$20.46 (satyh, L&Y Store, free shipping claimed), imall sku 1005003942099226 $26.55, stainless DN25 $28.73 (wrong size DN25=1").
- No live price or shipping confirmed; variant selection (CR02 auto-return NC vs CR01/CR05) can't be verified from snippets.
- VERDICT: NEAR-MISS — DN15 brass CR02 auto-return ~$20s on AliExpress looks plausible under the $35 cap, but no verified listing this run.

## Net verdict
- NEW qualifying finds: NONE.
- Everything either failed a hard gate (range unverifiable, WiFi/no-monitoring, over cap, wrong size, stale mirrors only) or was already reported.
