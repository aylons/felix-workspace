# Window track reed array — multi-position sensing (Gustavo's direction, 2026-11-13)

Gustavo: small magnet + corresponding switch in the track, just wired.
If they look nice enough, a few per window to sense how much the window
is open. This supersedes the mechanical-only plan FOR WINDOWS. Doors
stay mechanical jamb switches.

## Why this placement is the nice-looking one
- The magnet goes on the sash's SIDE EDGE — the narrow face that lives
  inside the track. In normal view you never see that face; the track
  covers it. It is not a magnet stuck on the front of the window.
- The reeds go BEHIND the jamb liner / in the track wall, sensing
  through the vinyl (vinyl is non-ferrous; field passes). Nothing
  visible from the room at all.
- If any part does end up visible, the alarm pill sets are white
  plastic, 3/8" (9.5 mm) diameter — they read as window hardware.
- Tilt still works: magnet is flush in/on the sash edge (no protrusion
  into the sash channel), reeds are behind the liner, not in the
  channel the pivot shoe / tilt latch travel. Tilting reads "open",
  which is true.

## Parts (sizes verified 2026-11-13)
- Bare glass reed: ~2 mm dia x 10–15 mm long. Cheapest (~$0.20–0.50 in
  bulk on AliExpress at logged-in prices), solder + heat-shrink or pot
  in silicone. Fragile — strain-relieve.
- Pill sets (switch + matched magnet, white, pre-wired 12" leads):
  Seco-Larm SM-4103-LQ/W stubby rare-earth, switch 14.5 x 11 x 9 mm,
  $3.24 catalog (10-pack listing); GRI 20RS-T-W, 0.93" long, $5.97;
  GRI 20RS "shortie" is 5/8" (15.9 mm) long. Magnet in the set is the
  thing that goes on the sash.
- Flat magnets: GE Mini-Max style 3/8" dia x 1/8" thick — the thin
  shape for a sash-edge glue-on when drilling the sash is unwanted.
- Magnet alone (DIY): neodymium disc 6x3 mm or bar 10x3x2 mm.
  A 10x3 mm neodymium disc operates a common reed from ~10–20 mm —
  that range is the resolution limit (see spacing below).

## Position array design (per lower sash)
Magnet fixed on the lower sash side edge, near its BOTTOM corner
(above the pivot bar). Reeds fixed along the track at heights =
magnet height when closed + desired opening checkpoints:

  R0  closed      +0"
  R1  vent        +4"   (~100 mm — night-vent height)
  R2  half-ish    +10"  (~250 mm)
  R3  wide        +18"  (optional; sash travel permitting)

HA reads: exactly one reed active = at that checkpoint; none active =
between checkpoints (last checkpoint + moving = estimate). That gives
Closed / Cracked / Vent / Open / Wide as a stepped template sensor —
"a sense of how much", not a ruler.

Spacing rule: keep reeds >= ~75–100 mm apart. Reed pull-in / drop-out
has hysteresis (a reed closing at 15 mm may not open until ~20 mm), so
reeds 20–30 mm apart would overlap and blur. 4" spacing is clean.

Upper sash: same array mirrored if wanted; lower sash is the one that
actually gets opened — start with lower only.

## Wiring — one pair per window, not one per reed
Resistor ladder on a single ADC input per window:
- Common wire: GND along the track (thin multi-conductor flat cable
  laid behind the jamb liner, drops out the bottom behind the casing).
- Each reed connects the signal line to GND through a DISTINCT
  resistor (R0 = 0 ohm, R1 = 1k, R2 = 2.2k, R3 = 4.7k).
- ESP32 ADC + pull-up reads the divider voltage -> identifies which
  reed (or none) is closed. One GPIO/ADC per window regardless of
  reed count; 4 windows = 4 pins on one C3 node.
- ESPHome: adc sensor + template with voltage windows per position,
  on_value_range bands. Fail-safe: wire break reads as "none active"
  = not closed = treated as open, same as the door NC logic.
Alternative (more digital, more pins): MCP23017 I2C expander, 16
inputs — only if the ADC ladder proves noisy on long runs. Start with
the ladder; runs here are short (window to node in same room).

## Prototype sequence (one window)
1. Pop / inspect ONE jamb liner: is there room behind it for a 2 mm
   reed + flat cable? (Construction varies — this is the unknown.)
2. Glue magnet on sash side edge first (no sash drilling). Cycle the
   sash: no drag, no scrape, tilt-in and back clean.
3. Tape 3 reeds at R0/R1/R2 behind the liner (or in the track wall),
   wire the ladder on the bench, watch HA while opening in steps.
4. Tune: reed orientation parallel to magnet axis gives one clean
   closure; rotate reed 90 degrees if double-triggers appear.
5. Only then recess the magnet flush if the glue-on drags, and bulk-buy.

## Staging results (2026-11-13, all verified live)
- STAGED, AliExpress cart (signed-in prices, free shipping, est.
  delivery Nov 21–26): 50x glass reeds 2x14mm $5.15; 50x magnets
  6x3mm $3.52; 50x magnets 10x3mm $4.09. Cart estimated total $12.69
  (IL tax may appear at checkout, as on the H2 order). NOT purchased.
- STAGED, Protec Controls cart: 10x Seco-Larm SM-4103-LQ/W at $3.24
  EACH (catalog "Pack of 10" title was wrong — sold individually),
  subtotal $32.40; shipping/tax only revealed at checkout. NOT purchased.
- eBay (checked, nothing carted): Seco-Larm exact model — single
  $13.70 delivered (shipping kills it); 5-pack $21.99 delivered
  ($4.40/ea, only 1 lot, est. Nov 17–23). Glass reeds US: 40-pack
  $12.19 ($0.30/ea) — 3x AliExpress per-piece, but faster (Nov 17–21).
  Magnets: 6x3 100-pack $9.99 ($0.10/ea, N50); 10x3 50-pack $12.99
  ($0.26/ea) — AliExpress wins both.
- Alibaba (researched, no seller contacted): NOT viable at this
  scale. Glass reeds $0.25/ea to 1,499 pcs (AliExpress is $0.10/ea
  delivered); pill sets MOQ 1,000 at $0.66 ($660); 6x3 magnets land
  $0.10/ea at MOQ 1,000 + $60 shipping. Freight is ocean/negotiated.
  Exception: GPS-14A plastic-encapsulated reed $0.05/ea from 10 pcs,
  shipping "to be negotiated" — the bulk route if glass proves fragile.
- Verdict: AliExpress for reeds + magnets; Protec for the Seco-Larm
  sets if its checkout shipping is sane; eBay 5-pack = fast fallback.

## Buy implications
- Prototype: one 10-pack pill sets (Seco-Larm SM-4103-LQ/W, ~$3.24
  catalog ea / pack listing) gives matched magnets + spare reeds for
  two+ windows of prototyping; PLUS bare reeds + small neodymium discs
  from AliExpress (logged-in prices) for the behind-liner variant.
- Do NOT bulk-buy KW12 rollers for windows (track-mechanical design is
  superseded). Door buy (lever + plunger microswitches) unchanged.
