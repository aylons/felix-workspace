# Run 2026-09-29 21:27 CDT — sweep summary (FB + eBay + AliExpress)

## FB Marketplace (41.8781,-87.6298, 60 mi), 13 rotated queries (set B + door/window sensor; ERV rotation: "Panasonic ERV")

Raw JSON per query in `fb/`.

Zero-result queries (genuine empty `data[]`, not errors): Panasonic ERV, Broan ERV, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug, Zigbee DS18B20 probe, Zooz ZEN17, 1/2" motorized ball valve NPT, ESP32-C3, Zigbee door window sensor.

Single hit, rejected:
- Tuya temp/humidity ($7 cap, 1): Wood Clock with Alarm/Temp/Humidity/Backlight $5 Chicago 5 mi (1610920027198122) — desk clock with temp display, not a Zigbee puck — keyword noise, no detail fetch needed.

No Keen vents listed (no Howeall FP this run). No detail-verification candidates.

## eBay — delegated subagent (web-search index; item pages still bot-walled)

**NEW QUALIFYING FINDS: none.** Raw findings in `ebay/ebay-findings.md`.
- 12 queries (5 watch re-checks + 7 target sweeps).
- Watch: MSV00010 (272602802091) 15th consecutive unverifiable run (item-ID search only unrelated items) — carried at $38.68 new/Best Offer; SKOPOS 397219654094 back in index after one absent run, price still unverifiable; lead 204869049610 (coolo Tuya 24GHz mmWave) absent 6th consecutive run — kept as lead; Akamatis 397024377278 still DELISTED (absence confirmed); lead 146261711152 CONFIRMED STILL DEAD ($54.75 = $13.69/unit, out of stock, seller away until Oct 24, ships Sri Lanka with import fees — over $10 cap anyway).
- Sweeps: Keen vents — no buyable listings (POWERSCALE booster only, not Keen/Zigbee); TS0601/TS0222 lux — zero site results; probes — bare cables only, no Zigbee head; pucks — cheapest $8.43–$9.99 with protocol ambiguous, nothing at $4–7 with verified Zigbee; SNZB-06P 3-pack 296606508772 at $54.99 (~$18.33/unit) — already reported/superseded; Aqara FP2 open box $63.95 all-in (over cap); Aqara FP300 surfaced, price unverifiable; Atlantic SS valve still $74.95 (over cap).
- ERV rotation this run ("Panasonic ERV"): zero site results; only eBay-indexed Panasonic is a bath fan (157667537091, $112.35 all-in — reject). Retail baselines: WhisperComfort FV-06VE1 $636.99, Broan ONE PC $929. **Next run rotates to "heat recovery ventilator".**

## AliExpress — single probe

- curl aliexpress.us item 3256807569576186 (Tuya Zigbee US plug, watch-carried at $9.41 all-in) → HTTP 302, 0 bytes, redirect to login.aliexpress.com/sync_cookie_read.htm = cookie/bot wall. Per protocol: carried at last-verified values, no further attempts.
- Watch carried: Tuya plug $9.41; SP3485 module $1.88; ESP32-C3 $3.70; puck $5.41; MAX485 $1.22; probe $9.54.

## Run verdict

**No new qualifiers this run.** Seen list: appended FB + AliExpress note (`appended_20260929_2127`) and eBay note (`appended_20260929_2127_ebay`). Watch carried forward unchanged. Tracking entry logged on the goal; staying silent per mode rules. Next ERV rotation: **"heat recovery ventilator"**; next query set: **A**.
