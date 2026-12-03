# eBay sweep — 2026-09-28 15:27 CDT run

**Discovery method this run:** web search against eBay-indexed listings (browser.open on ebay.com blocked this run with HTTP 500 — do not retry; eBay item pages still 403 from this VM per standing health note). No new item-page verification possible; watch items carried forward where unverifiable.

## Candidates at/below caps

NONE. No new qualifying deal found this run.

## Near-misses / leads (not reported)

- **Keen Home Smart Vent 4x10/4x12 — no live listing found.** Two search attempts surfaced only news/forum pages. Community consensus: Keen Home is defunct (ConnectM acquisition, founders left 2022), so eBay listings are rare and "outrageous prices" (home-assistant.io thread). Stay on active hunt via search snapshots each run.
- **Tuya 24GHz mmWave Zigbee presence, $15.99 BIN** — eBay item 204869049610 (mirror: picclick.com/24GHz-Tuya-ZigBee-Gateway-Hub-APP-Remote-Controller-204869049610.html), seller "coolo" (new seller, 2 items sold), also $18.04 and $16.99 variants. Under the $22 cap BUT model not confirmed as ZY-M100-S and listing copy says "Models differ: some provide motion detection only, while others support static presence detection" — unverifiable stationary-presence claim and new seller → not reportable. Watch as lead.
- **SONOFF SNZB-06P24 (SenseGuard 24GHz)** — eBay item 227494606696, seller respectech (99.8%), ~EUR 36.38 ≈ $39.95. True stationary presence, Zigbee 3.0, HA path — but over the $22 cap. Rejected on price.
- **Xfinity XHS2-UE Zigbee door/window sensors, lot of 10, $39.86 free ship** — eBay item 234910993537, seller in Grand Prairie TX (30k feedback), 129 sold. = $3.99/unit. Zigbee HA path (works in Zigbee2MQTT). No per-unit cap defined; not ~half of new retail → noted only, not reported.
- **RENOGY RSHSRZ02P-US Zigbee smart relay $13.49 + $4.50 ship ($17.99 all-in)** — eBay item 267520076754. Single-channel Zigbee relay, but not a ZEN17 and not ~$17-or-less steal for ZEN17. Noted only.
- **eletechsup ESP32-C3 SuperMini + RS485 board** — eBay item 376537132138 still indexed (exists). Price unverifiable from search snapshot (no price in crawl data). Carry at last-verified values; item-page fetch blocked.

## Watch items re-check (search snapshots only, item pages blocked)

- **U.S. Solid MSV00010 — item 272602802091**: no eBay result surfaced in search this run (item not indexed). Still unverifiable = 6th consecutive blocked run. Carry forward at last-verified $38.68 all-in free ship, Best Offer. NOTE: ussolid.com product pages confirm the 1/2" auto-return lineup (USS-MSV00010 series class); no eBay presence detected.
- **SKOPOS LD2450 — item 397219654094**: listing IS indexed (Akamatis brand, ESP32-C3 + LD2450, WiFi/USB-C, HA-compatible). Price still unverifiable — search crawl is stale (~152 days) and shows no current price. Carry forward; item-page fetch blocked.
- **Akamatis — item 397024377278**: not surfaced in search this run. Remains treated as DELISTED (as last run).

## Rejects noted this run

- POWERSCALE 4x10 smart vent booster fan (eBay 327088896428, $66.65 + $7.52) — corded 120V booster fan, NOT Keen Home, NOT Zigbee. Rejected.
- Atlantic Valves 1/2" NPT stainless auto-return (eBay 292940254723, $74.95 free ship) — correct type (NC auto-return, SS) but 2.1× over the $35 cap. Rejected.
- 220VAC 3-way T-type brass valve (eBay 156690864861, $31.45) — wrong config (3-way, 220VAC, no auto-return). Rejected.
- Generic wired DS18B20 probes (eBay 397463954620, 364903334227, ~$2.55 + $7.96 ship) — probe-only, no Zigbee radio. Rejected per spec.
- 20A Tuya **WiFi** EU power-monitoring plug (eBay 146922732791, $24.99) — WiFi-only (Tuya cloud) + EU + 20A. Rejected on all three.
- RenewAire Breeze BR130 used (eBay 297653300478, $400 + $153.59 ship) — 2.7× over used cap; also HRV not ERV. Rejected.
- Blue by ADT wireless door/window lot (eBay 127675736038, $17.49 + $5.52) — proprietary ADT wireless, no HA path. Rejected.
- 24VAC transformers (various $10.99–$34.99) — no ~half-retail steal found; cheapest $10.99 (wholesalee89) has unspecified shipping. No candidate.

## Method caveats

- eBay search-snapshot route via browser.open was unavailable this run (HTTP 500, blocked by platform rules — not retried). Discovery relied on web-search index of eBay listings; coverage is weaker than a true search snapshot.
- The Faifo structural fix (bot-aggressive sites browsed by Gustavo's local agents, findings posted to the bridge mailbox) remains the blocker for eBay item verification — currently unwired.
- No purchases, no seller messages. Read-only throughout.
