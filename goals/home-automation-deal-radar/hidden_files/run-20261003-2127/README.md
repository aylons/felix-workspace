# Run 2026-10-03 21:27 CDT — sweep summary (FB + AliExpress + eBay; Mercari/OfferUp SKIPPED)

## FB Marketplace (41.8781,-87.6298, 60 mi), 12 queries (set B; ERV rotation: "Fantech ERV")

Raw JSON per query in `fb/`. All 12 queries exit=0, no errors.

Genuine zero-result queries (empty `data[]`, not errors): Fantech ERV, Keen Home Smart Vent,
Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US,
Zigbee DS18B20 probe, Tuya temp/humidity Zigbee.

Hits, all rejected (IDs already known/rejected, cross-checked):
- 1/2" ball valve query: Lot of plumbing materials $105 Joliet (1774084917133119, known noise);
  Apollo 3" manual ball valve $500 Elk Grove Village (2160366424510445, known FP — manual, wrong size, over cap).
- ESP32-C3: 3pc ESP32-C3 super mini $10 DeKalb (1057950963744796, already rejected — no MAX485, ~retail/board).
- Zigbee door/window sensor: Shelly Door/Window 2 $18 Milwaukee (1803540160821682, already rejected — WiFi)
  + 3 car listings (keyword noise).
- Zooz ZEN17: Le Creuset Zen Kettle $80 Arlington Heights (4389579254688359, known FP).

No Keen vents listed. No Fantech ERVs. No detail-verification candidates — nothing near qualifying.

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in)
  → HTTP 302, 0 bytes, redirect loop (3 redirects followed), ~4.6s — cookie/bot wall.
  Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41;
  MAX485 $1.22; probe $9.54.

## eBay — delegated subagent (web-search index; item pages still 403-blocked)

15 index queries (5 watch re-checks + 9 target sweeps + Fantech ERV rotation). **No qualifiers.**
- MSV00010 (272602802091): **30th consecutive unverifiable run** — no index price surfaced; carried at $38.68/Best Offer (over $35 cap).
- Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee): no index result; model unconfirmed as ZY-M100-S, motion-only variants admitted — kept as lead, not reportable.
- Lead 146261711152 (unbranded Zigbee 4-pack): CONFIRMED STILL DEAD (out of stock, seller away until Oct 24, $54.75 = $13.69/unit, Sri Lanka + import fees, over $10 cap).
- Akamatis 397024377278: still delisted; sisters 397268541121 / 397000184128 no index results (WiFi LD2450+ESP32-C3, not Zigbee targets anyway).
- T6 Pro Z-Wave watch (127509625229, used $36.99 + $6.03): no evidence of restock (stale 254–485d snapshots); carried out-of-stock. Restock would be reportable.
- Target sweeps: no Keen vents; no 0–100k lux TS0601/TS0222; no ZY-M100-S; Zigbee probes = bare cables; plugs = only non-qualifiers (SZ-ESW02 5-pack $18.99 no-monitoring, Sercomm on/off-only, S40ZBTPB Lite $12.99 on/off-only, ThirdReality 4-pack $56.99–$59.98 over cap); SNZB-06P 406125834553 $17.99+$5 = $22.99 all-in (coupon ~$21.91) — double-excluded (USB-powered, spec-rejected; plan superseded by Wenzhi M100); SNZB-02D 4-pack ~$14.75/ea + SNZB-02P $12.99/ea over $4–7 target; valve: Atlantic SS 292940254723 $74.95 over cap; eletechsup ESP32-C3 relay combo 376537132138 $27.52 all-in over cap.
- Standing exclusions reconfirmed: HSH-Flo brass CR-04 $33.01 (no lead-free/NSF-61); U.S. Solid JFMSV brass $31.99 (contains lead — disqualified); USS-MSV00007 stainless $35.99 (just over cap).
- Fantech ERV rotation: no qualifying deals (only POWERSCALE booster FP, ended unbranded mini-ERV).
- Passive radar: nothing near the ~half-retail steal threshold.

## Mercari/OfferUp — SKIPPED this run

First daily sweep already ran 2026-10-03 18:27 CDT (3 OfferUp qualifiers reported; Mercari Cloudflare-blocked).
Per the once/day rule, no Mercari/OfferUp sweep this run. Next attempt 2026-10-04.

## Run verdict

**No new qualifiers on any platform.** Staying silent per mode rules.
Next ERV rotation query: "heat recovery ventilator"; next query set: A.
