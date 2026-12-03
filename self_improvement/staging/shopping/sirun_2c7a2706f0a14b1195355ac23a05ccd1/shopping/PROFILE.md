# Shopping Profile

## Value and buying habits
- Budget-conscious: prefers deals and low prices over premium brands; rejected premium-priced projector screens in favor of cheaper alternatives.
- Open to used/open-box and Facebook Marketplace finds for home goods.
- Lives in Chicago, IL — local pickup around Chicagoland is fine.
- When monitoring deals, include an early-morning sweep (~6 AM): his workday starts around 7 AM and he wants to see new deals before work so he can plan pickup.
- OK with over-engineering and over-measuring (more sensors), not OK with overpaying; welcomes proactive suggestions for cheap sensing/measurement additions.
- Ruthless with AliExpress/Temu returns: cancels or returns whenever a better deal appears; sunk cost is never a reason to keep something.
- Tends to pick the exact-fit product over cheaper substitutes when spec or feel differs; show alternatives with trade-offs (5V MAX485 declined 2026-09-27; Shrimp chosen over generics 2026-10-04).
- Deal prices are shipping-inclusive delivered totals only — a low item price with heavy shipping is not a deal (2026-10-05).
- Technical tools (e.g. a USB-C soldering iron) are better bought on AliExpress or Banggood, not Temu (2026-10-05).
- Open-source hardware exception: for open-source tools like the Pinecil V2 soldering iron, he buys direct from the project rather than AliExpress/Banggood (2026-10-08).
- Daycare-class groceries: bulk at Aldi or Jewel-Osco; Costco rarely works (package sizes too big); odd items via Walmart/Amazon delivery (2026-10-05).
- Holiday/seasonal decor (Halloween etc.) isn't something he shops proactively — only when he asks (2026-10-05).

## Ordering and checkout discipline
- On AliExpress and Temu, verify the exact product-page variant (single vs multi-pack, shipping option) before checkout.
- For every checkout on Temu or AliExpress, cross-check the same items on the other platform: run the cross-check beforehand to save effort, then re-verify prices at checkout time since they drift.
- Always use his wife's zero-sales-tax eBay account for eBay purchases — his own account gets charged sales tax.
- First touch with a seller on a good-fit listing goes immediately, no approval needed; bids, purchases, and checkouts always need his explicit approval (2026-10-02).
- Observed 2026-10-05: Temu coupon tiers ($16 off $80, $20 off $100, $26 off $130, $40 off $200, $60 off $300) are a flat 20% ladder — never buy filler to reach a higher tier.
- Observed 2026-10-05: Temu seller-shipped (local-warehouse) items don't count toward cross-border coupon thresholds — only Temu-shipped items qualify.
- Observed 2026-10-08: re-issued Temu coupons are usually weak; better coupons tend to arrive after a purchase gap or when Temu made a mistake.
- On Temu, free shipping needs every item from the same seller — compares sellers' full sets and picks the one covering the most wanted items; prefers a useful returnable extra over junk filler.
- Observed 2026-10-09: Temu free shipping is a per-seller $30 threshold (AideeMaster) — verify the live threshold at checkout; tooling had misreported $20.

## Projector screen hunt (Sep 2026)
- Hunt closed: bought a used 110" Homegear motorized 16:9 screen for $60 on 2026-09-25 (Glenview pickup); motor confirmed working 2026-10-01.
- Hard cap of $100 for used/deal listings on the motorized screen; above $100 he would rather wait or buy new.
- Wants ~100" 16:9 motorized (about 88" viewing width); 108–110" also fine, has room for slightly bigger.
- Rejects shipping-inflated listings: shipping over ~$30 or more than half the total is a deal-breaker, even if the total is under $100 (rejected a $0.99 + $73.13 shipping eBay auction on Sep 24, 2026).
- Amazon is out of the projector-screen search: nothing at ~100" under about $100–$120 even on deal.

## Apple TV hunt (Oct 2026)
- Cheap used Apple TV hunt (HD A1625 or 4K 1st gen) for HA integration with his wife's iPhone and a projector client; underpowered OK. Avoid the 2012 3rd gen (no tvOS, poor HA support).
- Passed on the $68 Glenview A1625 on 2026-10-09 — top-of-market price and the trip was too far; hunt continues.

## Plastic welder hunt
- Plastic welder hunt: 100W cordless hot-stapler gun with USB-C charging and two-prong electrodes; won't pay more than ~$5 over a wired kit (2026-09-27).

## Smart home shopping
- Smart-home devices should work with Home Assistant over WiFi, Zigbee, Bluetooth, or Z-Wave.
- Any RF bridge he buys must be local-only, with no reliance on a third-party cloud.
- Smart thermostat: Z-Wave with local Z-Wave JS; wants heat-source visibility + internal operation params for HVAC modeling (T6 Pro favored for writable staging); budget $100 total (2026-10-02).
- Presence sensors: premium 24G mmWave (living, blue, garage); budget 5.8G Zigbee like wenzhi M100 elsewhere; cheap pet-immune PIR for the rest; 4x SNZB-06P plan rejected as overpriced.
- Watching for a residential-sized ERV/HRV deal; commercial-sized units are out.
- For the water-heater serial bridge, wants 3.3V-native RS485 modules (MAX3485/SP3485-based); declined 5V MAX485 modules to avoid level-shifting hacks.
- Lux sensors: needs wide range (~90k lux or more); chose the wired route — VEML7700 modules on ESP32 nodes via ESPHome; 1k-clamp Zigbee pucks rejected.
- CO2 sensing is a definite requirement for his air purifier projects (2026-09-28).
- Already owns a Zigbee IR blaster — projector on/off via IR is covered, no new IR hardware needed.
- Door/window sensing (2026-10-05): DIY wired — hidden plunger/lever microswitch in the jamb, nothing on the door/window; reed, Hall modules, and Zigbee sensors rejected (ugly magnets).
- DIY ESP32 sensor nodes may also host flux, air-quality, and temperature sensors (2026-09-28).
- For ESP32 nodes, compares on price per board; wants the smallest (SuperMini) first for hidden placements, but larger boards are fine for unconstrained spots if cheaper per board (2026-10-09).
- Sensor-node power: prefers in-wall USB power (cover-plate chargers or in-box wired modules that keep the tamper-resistant receptacles intact) over USB wall warts occupying outlets (2026-10-05).
- May eventually put in-wall USB power in every outlet, starting with three for the first nodes (2026-10-08).
- Home-automation installs must look clean — nothing visible: no wall warts on outlets, no magnets on doors/windows, sensor nodes hidden (spouse-approval is a real constraint; 2026-10-05).
- For temperature/humidity sensing, performance beats price: prefers the better sensor (SHT30 over BME280, 2026-10-09).
- BLE/phone-based presence won't cover his wife — she carries no devices; plan token-based identity (e.g. a smart-lock code) for her.
- DIY voice-satellite project to eventually replace Alexa: INMP441 I2S mic 4-pack bought 2026-10-09; plans more mics than speakers, possibly on separate controllers.

## Selling on marketplaces
- Observed 2026-09-28: eBay required the seller to personally confirm ID details and accept the Payments Terms of Use before a first listing could go live.
- On Mercari, he raises list prices to cover the platform's fees so sales net his target amounts; "if the higher price doesn't sell, that's the platform's problem" (2026-10-02).

## Keyboard parts vendors
- Observed 2026-10-04: Milktooth offers free shipping on orders over $49; guest checkout supported.
