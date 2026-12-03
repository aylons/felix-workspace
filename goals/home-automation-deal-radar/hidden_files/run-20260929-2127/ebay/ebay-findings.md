# eBay leg — run 2026-09-29 21:27 CDT

Method: web-search index discovery (site:ebay.com queries); eBay item pages remain 403/bot-walled from the VM, browser.open also blocked. 12 queries: 5 watch-item re-checks + 7 target sweeps. Gustavo pays no eBay sales tax, so all-in = price + shipping.

## Result: NO QUALIFIERS

## Watch-item re-checks

- **MSV00010 272602802091 (U.S. Solid 1/2" NPT auto-return NC valve)** — item-ID search returned only unrelated items (USS flat washers, coins, solenoid valves). **15th consecutive unverifiable run.** Carried at $38.68 new/Best Offer (over $35 cap), seller machining_is_art. No evidence the listing moved.
- **SKOPOS 397219654094 (Akamatis LD2450 + ESP32-C3 presence, WiFi/ESPHome = valid HA path)** — back in index this run (crawl ~153d, updated ~272d ago), but the snapshot still carries no price. Price remains unverifiable. Seller akamatis (joined Jun 2025, 209 feedback, 32 on this item).
- **Lead 204869049610 (coolo Tuya 24GHz mmWave Zigbee, $15.99–$18.04 BIN, model unconfirmed, some variants motion-only)** — **absent 6th consecutive run** (item-ID search returned only unrelated items). Kept as lead, not reportable.
- **Lead 146261711152 (unbranded Zigbee 4-pack w/ energy monitoring) — CONFIRMED STILL DEAD**: $54.75 = $13.69/unit, out of stock, seller away until Oct 24, 2026, ships Sri Lanka with US import fees due prior to delivery. Over the $10/unit cap anyway. Dead lead.
- **Akamatis 397024377278 — treated as DELISTED; absence CONFIRMED**: item-ID search surfaced only the seller's sibling listings (SKOPOS 397219654094 and PLAKA 397000184128), not this ID. No sign it returned.

## Target sweeps (all prices all-in = price + shipping)

1. **Keen Home Smart Vent 4x10/4x12 (Zigbee)** — `site:ebay.com "Keen Home" smart vent SV01 Zigbee`: zero results. Broader `Keen vent 4x10/4x12`: only the POWERSCALE 4x10 booster fan (item 327088896428, ~$49.99, not Keen, not Zigbee, corded 110V) and generic vent category noise. No buyable Keen listings.
2. **Tuya TS0601/TS0222 illuminance (0–100k lux)** — site query: zero results.
3. **Zigbee DS18B20 probe (≥1 m lead)** — only bare waterproof cable probes, no Zigbee head: item 397463954620 ($2.55 + ~$7.96 ship, Shenzhen) and 364903334227. Excluded per spec.
4. **Temp/humidity puck TS0201 / SNZB-02D ($4–7)** — nothing at $4–7 with a verified Zigbee protocol. Cheapest hits on the Tuya sensor shop snapshot: $8.43–$14.99 US (haroon767), $8.73 + $5.79 ship (moes_official), $8.99–$9.99 free ship US (fami_store) — protocol not stated in snapshot, and all above the $7 ceiling. New Sonoff AirGuard TH SNZB-02DR2 (LCD model, item 406469732477) has no price in snapshot and is not the target model.
5. **mmWave presence ($22 cap)** — SNZB-06P 3-pack 296606508772: $54.99 ≈ $18.33/unit free 2–4d ship, 93 avail / 97 sold (seller in Whippany NJ) — already reported 2026-09-26 and superseded by the Wenzhi M100 tiered hunt; not re-reported. Single 406125834553 retired at $22.99 all-in (over cap, plan superseded). Aqara FP2 open box (267757199032): $58.00 + $5.95 ship = $63.95 all-in — over cap. Aqara FP300 Presence Multi Sensor (Matter/Zigbee, battery, item 127665844851) surfaced with no price in snapshot — unverifiable, not reportable.
6. **Power-monitoring plugs 15A US ($10 cap)** — no buyable under-cap listings: ThirdReality 820116914094 is a no-wiring wireless SWITCH, not a plug; Sercomm 5-pack 365724352049 ($32.99 or Best Offer, Louisville KY) is on/off-only, no energy monitoring; Lot 5 SZ-ESW02 326899069713 ($18.99 = $3.80/unit, Chino CA) shows no energy monitoring — all excluded.
7. **Motorized ball valve 1/2" NPT auto-return NC ($35 cap)** — Atlantic Valves 1/2" SS NC auto-return (292940254723): $74.95 free ship, Centereach NY — over cap (already known). ISLY-IVA DN10 3/8" DC5V brass (387605978245): $38.99 — wrong size, excluded. Belimo actuator 396184645862 is non-spring-return — excluded.
8. **ERV rotation: "Panasonic ERV"** — site query: zero results. Broader query: the only eBay-indexed Panasonic unit is 157667537091, a Panasonic FV-0511VF1 **bath ventilation fan** (not an ERV), open box $88.19 or Best Offer + $24.16 ship = $112.35 all-in, seller with no feedback — reject. Retail baselines observed: Panasonic WhisperComfort FV-06VE1 60 CFM $636.99 (HVACDirect), Broan ONE BLP150E75NS-PC $929 — confirms a ~$300 new deal would be a genuine steal; none on eBay this run.
9. **Passive steals (~half retail)** — SONOFF ZBDongle-P/E (275910956739): no price in snapshot, unverifiable. SONOFF Zigbee Dongle Max (406222024554): $42.99 free ship — retail, not a steal. Aqara Motion Sensor P1 (298570846235): $19.99/ea or $15.99 in 4+ — ~27% under retail, not half. No qualifying steals.

## Notes for next run
- Next ERV rotation query: heat recovery ventilator (per prior append rotation order).
- MSV00010 re-check count: 15 consecutive unverifiable runs.
- Lead 204869049610 absent 6 consecutive runs; Akamatis 397024377278 still delisted.
- Consider item-ID probing the Sonoff ZBDongle-P/E (275910956739) if prices surface in future snapshots.
