# eBay sweep — 2026-09-28 18:27 CDT run

**Discovery method this run:** web search against eBay-indexed listings (browser.open on ebay.com blocked with HTTP 500 — do not retry; eBay item pages still 403 from this VM per standing health note). No new item-page verification possible; watch items carried forward where unverifiable.

## Candidates at/below caps

NONE. No new qualifying deal found this run.

## Near-misses / leads (not reported)

- **SNZB-06P 3-pack, $54.99 ≈ $18.33/unit, free 2–4d ship (Whippany NJ)** — eBay item 296606508772, seller mnxk5939 (8,739 feedback, 5/5 ratings, 97 sold, 30-day returns). 3-pack selected; bulk "buy 4+ at $50.59/pack" → $16.86/unit. Model confirmed SONOFF SNZB-06P (5.8 GHz FMCW, true stationary presence incl. breathing/heartbeat, USB 5V, Zigbee 3.0). Under the $22/unit cap with a verifiable HA path (Z2M/ZHA). **NOT re-reported: item already in `reported_ids` (ebay:296606508772) from the 2026-09-26 first sweep, and the SNZB-06P plan is superseded by the Wenzhi M100 hunt ($12.14/unit, decided 2026-09-27).** Kept as reference lead only.
- **Keen Home Smart Vent 4x10/4x12 — still no live Keen listing.** Only hit was the POWERSCALE 4x10 booster fan (eBay 327088896428, corded 110V, not Zigbee) — repeat reject. Community thread consensus (home-assistant.io) stands: Keen Home defunct, eBay listings rare and overpriced.
- **Tuya 24GHz mmWave Zigbee presence, $15.99–$18.04 BIN variants** — eBay lead 204869049610 (picclick mirror live; "5 days for sale, 0 sold, 2 available"), seller "coolo" (2 items sold, new). Still under the $22 cap BUT model not confirmed as ZY-M100-S; listing copy still says "some provide motion detection only". Not reportable. Watch as lead.
- **Xfinity XHS2-UE Zigbee door/window sensors, lot of 10, $39.86 free ship** — eBay item 234910993537 (Grand Prairie TX, 30k feedback, 129 sold) = $3.99/unit. Z2M-compatible, but same as the 15:27 run — not ~half of new retail → noted only, not reported.
- **SONOFF Zigbee Presence Sensor, 24GHz mmWave, "Supports Home Assistant", $24.90 BIN** (picclick/eBay, 1d 17h) — likely the SenseGuard SNZB-06P24; over the $22 cap. Noted only.
- **eletechsup ESP32-C3 SuperMini + RS485 board** — eBay item 376537132138 still indexed, listing live (1 watcher). Price still unverifiable from search snapshot. Carry at last-verified; item-page fetch blocked.
- **ESP32-S3 RS485 programmable controller box, $??** — eBay item 376526332419. Different product (boxed DIN controller with 4–20mA/0–10V I/O), not the SuperMini+RS485 set. Not a target; noted to avoid confusion.

## Watch items re-check (search snapshots only, item pages blocked)

- **U.S. Solid MSV00010 — item 272602802091**: not surfaced in any search this run (item not indexed). Still unverifiable = **7th consecutive blocked run**. Carry forward at last-verified $38.68 all-in free 2–4d ship, Best Offer live. Reminder: Best Offer room exists ($35 target → $3.68 gap). Useful new context from manuals.plus crawls: the USS-MSV000 1/2" series manuals confirm 2-wire auto-return (2 Wire Auto Return = NC: energized opens, de-energized returns closed... note MSSV00077 variant is NO; MSV00010 must be verified as NC with the seller before any buy) and NPT threading. U.S. Solid also sells via Amazon (manual PDF hosted on m.media-amazon.com) — Amazon route still pending Gustavo's VPS access.
- **SKOPOS LD2450 — item 397219654094**: listing IS indexed (Akamatis brand, LD2450 + Tenstar ESP32-C3 SuperMini, WiFi/USB-C, ESPHome pre-flashed, HA-compatible; 209 seller feedback). Price still unverifiable — crawl is 152 days stale, no current price. Carry forward; item-page fetch blocked.
- **Akamatis — item 397024377278**: not surfaced. Remains treated as DELISTED.

## ERV rotation (this run: "Panasonic ERV")

No Panasonic ERV units on eBay. Only eBay hits were exhaust-only fans: FV-0511VF1 (open box $88.19 + $24.16 ship, item 157667537091 — exhaust fan, not ERV; reject) and FV-0510VSC1 (out of stock). Market intel from crawl data: Panasonic discontinued the FV-10VE2 and FV-10VE2H Intelli-Balance 100 ERVs (July/Aug 2026), replaced by the FV-11ES1 Intelli-Balance 110 Elite — discontinued-model used listings (FV-10VE2/H, FV-06VE1 WhisperComfort) are worth watching for clearance pricing. No qualifying ERV hit this run. Next rotation query: "energy recovery ventilator".

## Rejects noted this run

- POWERSCALE 4x10 smart vent booster fan (eBay 327088896428) — corded 110V booster, NOT Keen Home, NOT Zigbee. Rejected.
- Atlantic Valves 1/2" NPT SS auto-return (eBay 292940254723, $74.95 free ship) — correct type but 2.1× over $35 cap. Rejected.
- 1/2" pneumatic single-acting valve (eBay 366603603568) — air-actuated, not electric. Rejected.
- Manual 1/2" ball valves (eBay 395722314713 $9.99 etc.) — no actuator. Rejected.
- Generic DS18B20 wired probes (eBay 397463954620, 364903334227, ~$2.55 + $7.96 ship) — probe-only, no Zigbee. Rejected per spec.
- Lot of 5 Sercomm Zigbee plugs $32.99 free ship (eBay 365724352049, Louisville KY, 69 sold) — $6.60/unit BUT item specifics list features "On/Off Switch, Power Indicator Light" only — no energy monitoring → not a monitoring plug. Rejected.
- Greenlife 3-pack WiFi plugs $19.95 + $7.22 (eBay 358587982850) — WiFi-only. Rejected.
- Unbranded "Zigbee Smart Plug 4 Pack with Real-Time Energy Monitoring, 15A" $54.75 (eBay 146261711152) — over $10/unit cap (and out of stock, Sri Lanka). Rejected.
- ThirdReality Zigbee smart SWITCH 4-pack (eBay 820116914094) — toggle/rocker switch, not a plug. Rejected.
- Tuya Smart WIFI temp/humidity puck (eBay 187721697789) — WiFi, cloud-dependent. Rejected.
- Blue by ADT door/window lot (eBay 127675736038, $17.49 + $5.83) — proprietary ADT wireless, no HA path. Rejected.
- Ecobee 2-pack door/window sensors $39.95 + $15.45 ship (eBay 178351907409, used/open box) — WiFi/cloud, ~$27.70/unit. Not a steal, wrong protocol. Rejected.
- MOES ZigBee door/window sensor $17.09/ea (eBay 286077613326) — not steal pricing. Noted only.
- SONOFF SNZB-04PR2 4-pack (eBay 297982205880) — no price in crawl; new SenseGuard Gen2. Noted only.

## Method caveats

- Discovery relied on the web-search index of eBay listings; coverage is weaker than a true search snapshot, and all prices are crawl snapshots, not live-verified.
- eBay item pages remain 403/bot-mitigated from this VM; browser.open on ebay.com returns HTTP 500 (not retried). The Faifo structural fix (local-agent browsing, findings to the bridge mailbox) remains the blocker for eBay item verification — currently unwired.
- Price-per-unit math on the SNZB-06P 3-pack ($54.99/ea with 3-pack selected) rests on ambiguous crawl text; treat as snapshot, not live.
- No purchases, no seller messages. Read-only throughout.
