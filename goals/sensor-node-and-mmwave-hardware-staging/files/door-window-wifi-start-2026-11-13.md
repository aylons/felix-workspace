# Door / window sensors — WiFi start plan
Date: 2026-11-13
Gustavo decision this turn: begin with the WiFi ESP32s (the ESP32-C3 fleet in hand, 18 boards from Temu order PO-211-18926820629111842) that will handle other stuff in the same nodes. Zigbee (C6/H2) remains the long-term fleet doctrine, but is NOT the starting blocker for doors/windows.

## Design that has NOT changed (2026-10-05, greenlit 2026-10-17)
- DIY mechanical only: plunger / lever microswitch hidden in the jamb
- Passive 2-wire back to the shared ESP32, nothing on the moving door/window
- Rejected, still rejected: packaged Zigbee contact sensors, Hall / KY-003, reed switches — all need visible magnets, spouse-approval fail
- Wiring: white 22/2 alarm wire in jambs, flat paintable ghost wire on visible runs
- Fail-safe wiring: use COM + NC, COM to GND, NC to GPIO with INPUT_PULLUP.
  Closed door/window = switch pressed = NC circuit closed = GPIO LOW = "closed" in HA.
  Wire cut / node fault = shows open, like a supervised alarm loop.

## Why WiFi is a reasonable start for THIS traffic (vs. the Zigbee argument)
The Oct Zigbee-only argument was about many small *frequent* transmitters
(lux / temp reporting on intervals) degrading the Deco 2.4 GHz mesh.
Door/window is different:
- Event-only: a handful of transitions per opening per day, no periodic chatter
  except ESPHome API keepalive, which the node already pays for its other jobs
  (lux VEML7700, DS18B20, mmWave, etc.)
- Mains-powered nodes: no deep-sleep wake/re-associate delay. The node is
  already associated when the contact changes.
- State sync on reconnect: if WiFi is down at the exact moment of a transition,
  ESPHome reports the *current* GPIO state on reconnect — HA ends up correct,
  just delayed. It does not permanently lose the final state.
Real risks to mitigate in config (below): Deco roaming / reboot, power-save
sleeping through a transition, contact bounce.

Mitigations baked into the template:
- wifi: power_save_mode: none, fast_connect: true
- binary_sensor filters: delayed_on / delayed_off 50ms (debounce, no missed
  intentional opens — doors/windows don't cycle at 50ms)
- device_class: door / window so HA treats inverted logic correctly

## Switch types — you need two, not one
1. **Pin plunger — for hinged doors**
   Omron SS-5 form factor (pin plunger variant, SPDT 5A, 1.47N).
   Drill / recess in jamb on the hinge or strike side, plunger faces the
   door edge. Cleanest hidden install, no lever to bend/snag.
   Clone equivalent on AliExpress: SS-5 / V-15 pin-plunger clones.

2. **Hinge lever / roller lever — for windows**
   Omron SS-5GL (hinge lever, 0.49N) or KW12-3 (roller lever).
   Lever tolerates the sliding / slightly misaligned motion of double-hung
   and sliding sashes; roller prevents scraping. Lever can be bent to fit
   the track — a pin plunger in a window track will shear or miss.
   Do NOT try to cover windows with plungers alone.

Premium alternative for the 2-3 exterior doors only, if you want a part
designed for exactly this hole: GRI TS-20 / Edwards 3008-W recessed
plunger — 3/8" drill, adjustable travel, ~$14-17 each in the US.
Not worth it at $14+ for every window; worth considering for front/back
where the jamb drilling is most visible / weather-exposed.

## Count —search report
Searched: MEMORY.md, shopping profile, sensor-node goal + BOM correction.
Found: the standing requirement recorded Oct 4 was **11 sensing points**.
No full house inventory (every door + every window sash, by room/floor)
exists in memory/files — that 11 was the scoped first set, not a verified
"all openings" count.
Gap: "all doors and windows" is almost certainly >11 once 2F windows are
counted sash-by-sash.
Implication for buying: microswitches are $0.40-1.50 in bulk — overbuying
is the cheap move (your over-engineer / don't overpay rule). Buying
30 lever + 15 plunger covers 11, covers a plausible 25-30 all-openings
count, and leaves bench spares / failures, for less than 5x GRI switches.
Confirm / correct the inventory before drilling, not before buying switches.

Proposed buy (bulk, before logged-in AliExpress price verification):
- 30x SS-5GL hinge lever (or split: 20x lever + 10x roller-lever KW12-3)
- 15x SS-5 pin plunger
- Total at US retail anchors checked 2026-11-13: DFRobot SS-5GL $1.50 ea,
  KW12-3 10-pack $9.98. AliExpress clones should be well under that —
  MUST quote your logged-in AliExpress price, not guest, per your 2026-11-13 rule.
  Do not checkout on a guest price.

Wire / consumables to confirm you already have before ordering more:
- White 22/2 alarm wire spool, ghost wire for visible runs, heat-shrink,
  2-pin JST / solder joints at the switch (switches are solder-tab).

## ESPHome template — one node, multiple openings

```yaml
wifi:
  ssid: !secret wifi_ssid
  password: !secret wifi_password
  power_save_mode: none
  fast_connect: true

binary_sensor:
  - platform: gpio
    name: "Front Door"
    device_class: door
    pin:
      number: GPIO4          # change per opening, avoid strapping pins
      mode:
        input: true
        pullup: true
      inverted: true         # NC wiring: LOW = closed, inverted -> HA closed
    filters:
      - delayed_on: 50ms
      - delayed_off: 50ms

  - platform: gpio
    name: "Living Room Window"
    device_class: window
    pin:
      number: GPIO5
      mode:
        input: true
        pullup: true
      inverted: true
    filters:
      - delayed_on: 50ms
      - delayed_off: 50ms
# Repeat per GPIO. C3 SuperMini practical limit: ~6 binary sensors per node
# once I2C (lux), 1-Wire (DS18B20) and UART (mmWave) pins are reserved on
# the same node — plan node placement by cluster, not one node per house.
```

## Skill needed — doors vs. vinyl windows are different jobs

### Wood doors: low-moderate skill, forgiving
- Tools Gustavo already has: 12V DeWalt drill, Dremel, chisel, pull saw.
- Work: drill a wire hole, Dremel/chisel a 20 x 11 x 7 mm pocket in the
  jamb edge / behind the stop, set depth so the plunger/lever is pressed
  with ~1-2 mm overtravel at full close, fill/paint if you miss.
- Mistakes are reversible: wood filler + paint makes a bad pocket invisible.
- Time: first door 45-60 min (learning + test cycles), then 15-20 min each.
- Skill is patience/alignment, not tool mastery.

### Vinyl windows: do NOT use the door method
Added 2026-11-13: the house windows are vinyl.
- Vinyl extrusion is hollow, brittle (worse in Chicago cold), and
  unpatchable — a routed pocket in wood is a fillable mistake, a cut in
  vinyl is a permanent scar / crack risk.
- Drilling a recessed sensor into a vinyl frame can void the window
  warranty. The sill is a drainage tray with weep paths — never drill it.
  The side jambs hide the sash balances / springs — a deep drill there
  can hit a balance and turn a $1 sensor into a window repair.
- So "nicely" on vinyl = no cutting/drilling the vinyl at all.

### Vinyl double-hung tilt-in — CORRECTED method (2026-11-13)
Gustavo confirmed: double-hung, sashes slide up/down AND tilt in.
CORRECTION to the first vinyl draft in this file: the side track is NOT
free space. It carries, along its full travel: the sash stile, the
tilt-latch tongues (top of sash, press into the side channels), the
pivot shoes (in the jamb channel; the sash's bottom pivot bars rotate
in them when tilting), and the balances behind the jamb liner. Low in
the track is the worst spot — that is where the pivot shoe sits when
the sash is closed. A carrier wedged in the track would collide with
the shoe / latch / stile, add drag, and can break tilt. Do not do it.

Two no-cut points remain. Prototype BOTH, tape-only, on one window:

**Point A — bottom corner, in the wood stool (senses CLOSED)**
- Switch (pin plunger or lever) in a small pocket in the interior wood
  stool / casing at one bottom corner, actuated by the lower sash's
  bottom rail in its final ~5 mm of landing.
- Only wood is cut — patchable, paintable, in the corner shadow.
- Tilt-safe: a tilt-in sash must first be raised 6–8" to clear the sill
  and engage the pivot locks, so the sensor reads OPEN before any tilt
  happens; the bottom pivot itself never leaves the corner.
- Open geometry question: distance from sash front/bottom face to the
  stool surface varies by install — tape-test settles it per house.

**Point B — meeting-rail lock piggyback (senses LOCKED)**
- Thin carrier plate under the cam lock, using the lock's EXISTING
  screws (no new holes anywhere). It positions a small lever switch
  (SS-5GL) beside the lock so the lock lever sweeps it as it locks.
- Senses locked, not just closed — arguably the more useful signal,
  and the alarm-industry trick for lock status on sliding/tilt units.
- Cost: a ~20 mm switch sits hardware-adjacent at the lock, the one
  place a window already has visible hardware. Not zero-visible.
- One switch per lock; wide windows with two locks need only one sensed.

Wire (both points): run 22/2 behind the interior wood casing / in the
wall below the sill to the node — never through vinyl, never through
the sill drainage chamber, never inside the jamb-liner channel with
the balances.

Acceptance tests (both points, before fixing anything down):
- Sash locks FULLY, weatherstrip compresses, no new drag or scrape
- Raise / lower / tilt-in / tilt-back / remove-and-reseat sash all work
- 20 cycles toggle cleanly in HA every time

Skill/time, revised: Point A is door-level skill (wood pocket).
Point B is fiddly-small work (carrier plate, lock-screw torque, lever
sweep adjustment). First window still 1–2 h, but now most of it is the
A-vs-B tape test, not track fitting.

BUY IMPLICATION: do not bulk-buy KW12-3 rollers for windows yet — they
were the track design's switch. Prototype kit first: a few each of
SS-5 pin plunger, SS-5GL lever, and KW12-3 roller (<$10 total), test
Points A and B on one window, THEN bulk-buy the winner's type.

## Migration path (why starting on WiFi doesn't trap you)
The switch + 2-wire run is radio-agnostic. Moving a cluster to an
ESP32-H2 / C6 Zigbee node later is: move the same two wires to the new
node's GPIOs, change the ESPHome platform block. No new holes, no new
switches. The 10x H2 SuperMinis ordered 2026-11-13 (delivery est.
Nov 21-26) can take over the farthest / weakest-WiFi clusters first.
