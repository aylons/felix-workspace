# ha-deal-radar sweep — 2026-10-04 21:27 CDT

## FB Marketplace (facebook-cli, Chicago 41.8781,-87.6298, 60mi) — set A + "Panasonic ERV" ERV rotation
12/12 queries exit=0, no errors. Raw JSON per query in `fb/`.
Genuine zero-result queries (9/12): Panasonic ERV, Keen Home Smart Vent, Tuya Zigbee illuminance, SNZB-06P, mmWave Zigbee, Zigbee power monitoring plug 15A US, Zigbee DS18B20 probe, Tuya temp humidity Zigbee, Zooz ZEN17.
Rejected (known FPs/noise, cross-checked against seen list):
- Valve query (15 hits): all manual/plumbing — NIBCO bronze 1-1/2" $95 Des Plaines (1993700634670903, known), Joliet plumbing lot $105 (1774084917133119, known), gate valves, mixing valve, fittings. No motorized auto-return 1/2" unit.
- ESP32-C3 (1 hit): 3pc super mini $10 DeKalb (1057950963744796, already rejected — no MAX485, ~retail).
- Door/window (8 hits): Smart Door/Window Sensors $15 Tinley Park (1598024418459409 — detail-verified and REJECTED at 15:27 run on Gustavo's DIY-Hall-sensor veto); Shelly Door/Window 2 $18 Milwaukee (1803540160821682, already rejected, WiFi); 4 car listings (noise).
No Keen vents. No residential Panasonic ERV. No new IDs added.

## AliExpress
Single probe (3256807569576186, Tuya Zigbee US plug) → HTTP 302 redirect loop (50 redirects maxed), 0 bytes, 14.4s — bot wall. Per protocol: single probe, no further attempts. Watch carried at last-verified values (plug $9.41, SP3485 $1.88, ESP32-C3 $3.70, puck $5.41, MAX485 $1.22, probe $9.54).

## eBay
Leg done (subagent, 14 web-search index snapshots; item pages still 403-blocked, no fetches): **ZERO qualifiers**.
- Keen vents: zero listings (ST forum threads only). TS0601 lux: zero product listings. Zigbee DS18B20 probes: bare cables only ($2.22–$2.52, excluded). Puck: SNZB-02D €19.84/£14.52 — over $4–7. ZY-M100-S: zero listings. ThirdReality 3RSP02028BZ: zero listings (snapklik retail $59.98). ESP32-C3+MAX485: eletechsup 376537132138 $27.52 all-in (relay module, over cap, known non-qualifier). ZEN17: zero listings (retail $36.99–$38.95).
- Panasonic ERV rotation: dead China mini-ERV 375557167096 still ended; Panasonic BalancedHome 130-Elite Plus is a Bidding Kings auction (not eBay, no price); Shoppok Aprilaire/RenewAire $350–$900 over caps.
Watch: MSV00010 (272602802091) 43rd consecutive unverifiable run — carried $38.68/Best Offer, informational (valve bought direct $41.35 landed); coolo mmWave 204869049610 still live $16.99–$18.04 BIN, 0 sold, 2 avail ($15.99 variant gone from mirror; motion-only variants still admitted, ZY-M100-S unconfirmed) — lead only; plug 4-pack 146261711152 CONFIRMED STILL DEAD (JSON-LD OutOfStock $54.75); Akamatis 397024377278 stays DELISTED; T6 alt 187754544771 page live, no price; priuschat 127509625229 still OOS $36.99 (861 sold), no restock.
Passive radar: nothing at ~half retail or better. No steals.

## Mercari/OfferUp
SKIPPED: daily sweep already ran 00:27 CDT (once/calendar-day rule).

## Verdict
**ZERO qualifiers on all legs.** Stayed silent per body. No deal-log entries (nothing reported). Goal check logged via tracking.create_entry on goal_a1cf5515062a.

## Next run
Query set B; ERV rotation "Broan ERV".
