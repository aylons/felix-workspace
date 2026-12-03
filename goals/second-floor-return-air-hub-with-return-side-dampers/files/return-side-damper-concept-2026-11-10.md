# Return-side damper concept — house duct layout and evaluation notes

Captured from Gustavo's voice walkthrough, Tuesday Nov 10, 2026. Items he stated as
beliefs or uncertainties are marked as such — nothing here is measured yet.

## The house duct layout, as described

**Supply, out of the plenum (pantry utility area):**

1. **Second-floor riser** — one duct, Gustavo believes 4″, maybe 6″, runs to the
   core of the second floor (a hub/distribution point up there).
2. **Basement drop** — a duct very close to the plenum goes straight down to the
   basement. It has a **manual damper — the only damper in the house** — and is
   very accessible (easy to install something in). It serves a **single vent in
   the ceiling of the main basement room**. Gustavo closes/blocks it in summer
   because it dumps cold air down there; he calls the vent practically worthless.
3. **Main rectangular trunk** — a large rectangular duct runs through the pantry
   along its **north wall**, a few centimeters below the first-floor ceiling,
   practically flush with the ceiling drywall at the north wall; visible/exposed
   in the pantry.
   - A **living room vent comes straight off this trunk** before it reaches the
     north wall (Gustavo is sure this exists).
   - At the north wall it splits into **east and west branches**, and those
     branches run **inside a rectangular drywall bump/soffit** where the ceiling
     meets the north wall — concealed, not accessible without opening drywall.
   - **East branch is shared**: kitchen + yellow room (2nd floor) + bathroom
     (2nd floor) + bathroom (1st floor). One damper there would move all four
     together.
   - **West branch**: goes to the **blue room (2nd floor)**. Uncertain whether
     that branch has one vent (blue room only) or two (blue room + a vent near
     the **west wall of the living room**).

**Return:**

- **There is exactly one return in the house: in the hall next to the pantry.**
- No room returns, no transfer grilles, no escape vents from rooms to the core.
- **Gustavo's diagnosis (held for a while):** with doors closed, the second-floor
  rooms pressurize because the air has no way back, and that back-pressure
  essentially blocks the supply flow to those rooms.

## The concept (Gustavo's)

Instead of cutting the soffit to put dampers on the supply branches:

- Add a **ceiling vent in each second-floor room**, connected to a **hub at the
  core of the second floor**.
- Put the **dampers on the return lines** (room → hub) and control who gets what
  by throttling returns — a room whose return is open depressurizes and receives
  its supply air; a room whose return is throttled gets less.
- A **motorized fan/damper unit at the hub** is part of the picture (active
  recirculation), and the hub would eventually run **straight to the main
  return**, with or without an **ERV** in the path (the ERV is a separate
  standing plan).
- **Phased build:** Phase 1 can be just the second-floor loop — ceiling vents +
  hub, shuffling air around the second floor for comfort — before any return
  duct down to the first floor exists. Automation comes after the passive win.
- The **TrueZONE-style dampers** (e.g. the Nov 10 Facebook kit: HZ311 + ARD
  12/10/8/8 dampers, $200) fit this plan on the *return* branches: since the
  return ducts would be newly built, their sizes can be chosen to match dampers
  on hand. The HZ311 panel itself stays unnecessary — the ARD actuators are
  24 VAC spring-return (power to close, spring open), directly relay-drivable.

## Felix's first-pass evaluation (to be tested, not settled)

**Why the idea is sound:**

- It attacks the measured problem, not the symptom. Pressurized closed rooms
  are a textbook failure of single-central-return houses; building science
  guidance is to keep door-closed room pressure under roughly 3 Pa, above
  which supply flow into the room drops off sharply. Dedicated returns /
  transfer paths are the standard fix.
- Return throttling genuinely redistributes supply: a room's delivered airflow
  is set by the pressure difference across its supply register, and its return
  path is what sets the room side of that difference.
- The passive phase (vents + hub, dampers open) captures most of the benefit
  before any control exists — the dampers then add per-room trim.
- It avoids the soffit entirely and everything is built new, so duct sizes can
  match available dampers instead of the other way round.

**Limits and risks to design around:**

- Return-side control is *redistributive only*: it can starve a room, never
  boost it past what its supply branch delivers. The east branch being shared
  (kitchen/yellow/both baths) still can't be split from the return side either.
- Throttling a return pushes that room's air out through door undercuts and
  leaks — fine within limits, but a fully closed return damper ≈ today's
  problem recreated for that room. Dampers should be trimmed, not slammed.
- The **total** return path to the air handler must never be throttled: the hub
  phase that ties into the main return must keep the hall return's capacity
  intact and add to it, never substitute a smaller path.
- A shared hub is an **acoustic cross-talk path** between bedrooms (sound
  travels duct-to-duct). Lined duct, offset takeoffs, or baffles at the hub
  belong in the design from the start, not as a retrofit.
- Ceiling returns pull the warmest air in heating season (good for mixing,
  slightly against stratification in cooling) — acceptable, but worth noting
  for the ERV/recirculation balance.

**Cheap tests before any design (Gustavo's call on when):**

1. Door open vs closed: compare each second-floor room's temperature swing and
   supply-register airflow (even a handheld anemometer or ribbon test) with
   doors open, then closed, during one heating call. If flow collapses with
   doors closed, the diagnosis is confirmed in numbers.
2. A differential-pressure reading room-vs-hall with doors closed during a
   call (an inexpensive manometer reads the Pascals directly).
3. Temporary transfer path (door undercut check / a cracked door as the
   control) to see whether room comfort equalizes — predicts the hub's win.

## Open questions

- Exact size of the second-floor riser (4″ vs 6″) and what the "core hub"
  physically is today.
- West branch: one vent or two (blue room ± living-room west wall)?
- Where would the hub live, and what is the route from the hub down to the
  hall return when that phase comes?
- Fan at the hub: needed for the recirculation/ERV phase, or does the main
  blower's draw suffice for the return function?
- Does the TrueZONE damper kit ($200, St John IN) get bought as the damper
  stock for this build, or does the radar keep watching?
