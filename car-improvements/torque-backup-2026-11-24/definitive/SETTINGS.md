# Torque Pro — DEFINITIVE backup: settings, changes, restore

Built 2026-11-24 by Félix (scripted: `build_definitive.py`, in this folder).
**Local only — nothing was uploaded anywhere. Both original backups are untouched.**

- **Definitive file:** `torqueProFullBackup-DEFINITIVE.zip` (1,254,464 bytes)
- **Base:** Gustavo's second backup, `second/torqueProFullBackup_2023-10-27_1430.zip`
  (the tick-everything backup made at the pump, 07:48 CST — 80 logged PIDs)
- **What changed:** exactly 4 of the 67 zip entries. Every other entry is
  byte-for-byte identical to the base, entry names (including the leading `/`
  the first proposal lost) and entry order preserved — verified, see bottom.

Gustavo's steer, applied: he ticked everything once so nothing had to be
guessed; this file keeps the **most efficient widest-coverage measured set**
(44 PIDs) and drops everything derivable afterwards from the kept raw values
+ timestamps, redundant, or junk. Audit rule still applies after the first
full drive on this set: any kept PID that never produces a sensible value
in Home Assistant gets dropped next round.

---

## 1. torqueConf.dat — logging list pruned 80 → 44

Indexes renumbered contiguously 0–43. Every per-index field (pid, mode,
longPID, header, names, unit, min/max, scale, varType, userpid,
rememberState, pidUUID) was carried **unchanged** from the source entry —
verified field-by-field by the build script.

### KEPT (44) — new index · name · why

**ECU core measurements (Mode-01, direct):**
| # | PID | Note |
|---|-----|------|
| 0 | Engine RPM | was missing from logging — the original HA break |
| 1 | Engine Coolant Temperature | was missing from logging — the original HA break |
| 2 | Engine Load | |
| 3 | Engine Load (Absolute) | |
| 4 | Throttle Position (Manifold) | |
| 5 | Relative Throttle Position | |
| 6 | Absolute Throttle Position B | |
| 7 | Accelerator Pedal Position D | pedal track E dropped (same pedal, redundant) |
| 8 | Intake Manifold Pressure | also covers vacuum on this NA car |
| 9 | Mass Air Flow Rate | input to any later VE / economy derivation |
| 10 | Intake Air Temperature | |
| 11 | Timing Advance | |
| 12 | Barometric pressure (from vehicle) | Android barometer dropped |
| 13 | Run time since engine start | |
| 14 | Voltage (Control Module) | battery/alternator early warning |
| 15 | Voltage (OBD Adapter) | adapter-side cross-check of #14 |
| 16 | EGR Commanded | |
| 17 | EGR Error | **KEPT but flagged — see note below** |
| 18 | Evap System Vapour Pressure | answered in HA (−39.75) |
| 19 | Fuel Rail Pressure | answered in HA (3470 kPa) |
| 20 | Distance travelled since codes cleared | |
| 21 | Distance travelled with MIL/CEL lit | |
| 22 | Speed (OBD) | |

**Fuel:**
| # | PID | Note |
|---|-----|------|
| 23 | Fuel Level (From Engine ECU) | the verified one: 16.86% pre-fill → 92.94% post-fill, matched HA exactly |
| 24 | Fuel flow rate/hour | raw input for every economy derivation |
| 25 | Fuel used (trip) | Torque-internal — code captured from the tick-everything backup |
| 26 | Fuel Remaining (Calculated from vehicle profile) | becomes meaningful once the profile tank is fixed (§2) |
| 27 | Distance to empty (Estimated) | same — was reading ~811 mi / 1299 km on the broken profile |
| 28 | Trip Distance | Torque-internal integrator; the distance denominator for trip economy |

**Fuel trim / O2 / lambda — all confirmed answering in HA on 2026-11-24:**
| # | PID | Evidence |
|---|-----|----------|
| 29 | Fuel Trim Bank 1 Short Term | HA live −25.0 at idle sample |
| 30 | Fuel Trim Bank 1 Long Term | HA live −21.875 |
| 31 | Fuel trim {O2L:2} | HA `pid_0x15` = −1.5625 — matches the video's Sensor-2 trim of −1.56% exactly |
| 32 | O2 Sensor1 Wide Range Current | HA `pid_0x34` live |
| 33 | O2 {O2L:1} Wide Range Equivalence Ratio | HA `pid_0xff1240` live |
| 34 | Commanded Equivalence Ratio (lambda) | HA `pid_0x44` = 0.994 |
| 35 | Catalyst Temperature (Bank 1, Sensor 1) | real data twice: 862.7 °F in the pump video, HA `pid_0x3c` live |
| 36 | Air Fuel Ratio (Measured) | direct ECU measurement, cheap — kept. Commanded AFR **dropped**: it is derivable from the kept commanded lambda (#34), so logging both buys nothing |

**GPS (phone-side, zero OBD polling cost):**
| # | PID |
|---|-----|
| 37 | GPS Latitude |
| 38 | GPS Longitude |
| 39 | GPS Altitude |
| 40 | GPS Bearing |
| 41 | Speed (GPS) |
| 42 | GPS Satellites |
| 43 | GPS Accuracy |

> **EGR Error (#17) — kept, flagged suspect-at-idle.** In Gustavo's pump
> video it read **99.22% while EGR Commanded was 0%** — with nothing
> commanded, the error percentage is a divide-by-zero artefact and means
> nothing at idle. It is kept because it can be informative *while EGR is
> actually commanded* on a drive; read it only alongside #16, and the
> post-drive audit should drop it if it never behaves.

### DROPPED (36) — and why

- **Derivable afterwards from kept raw + timestamps (all the economy
  readouts):** MPG (Instant), MPG (Long Term Average), Trip average MPG,
  Kilometers Per Litre (Instant), KPL (Long Term Average), Trip average KPL,
  Litres Per 100 km (Long Term Average), Trip average L/100 km — all are
  fuel-flow/fuel-used ÷ speed/distance, both kept. Fuel flow rate/minute
  (duplicate of rate/hour, unit conversion only). Cost per mile/km
  (Instant), Cost per mile/km (Trip), Fuel cost (trip) — fuel used × the
  profile price, kept as data. Average trip speed — Trip Distance ÷ time.
  Trip Time (journey), Trip time (whilst moving), Trip time (whilst
  stationary) — the log/HA timestamps already carry these.
- **Derived performance junk:** Horsepower (at the wheels), Engine kW
  (at the wheels), Torque (at the wheels), Positive Kinetic Energy,
  Volumetric Efficiency (Calculated — recomputable from kept MAF + RPM +
  the corrected 1.5 L displacement).
- **Redundant:** Accelerator Pedal Position E (second track of the same
  pedal; D kept), Air Fuel Ratio (Commanded) (see #36 note), O2 {O2L:2}
  Voltage (it did answer in HA, 0.88 V — but it is the same post-cat sensor
  whose fuel trim is kept at #31, alongside the full lambda set; not worth
  a polling slot), Trip distance (stored in vehicle profile) (duplicate of
  Trip Distance #28), GPS vs OBD Speed difference (derivable from the two
  kept speeds), Barometer (on Android device) (phone sensor; vehicle's own
  barometric kept at #12).
- **Phone/junk, not vehicle data:** Acceleration Sensor (Total), (X axis),
  (Y axis), (Z axis) — G-sensor logging is also switched off in §3;
  Android device Battery Level.
- **Not applicable to this car:** Turbo Boost & Vacuum Gauge — the Fit is
  naturally aspirated; manifold pressure (#8) already covers vacuum.
- **Derived classifications:** Percentage of City / Highway / Idle driving.

### Not in the set — unsupported on this ECU (NOT gaps)

Gustavo's pump video (scrolling the Add-sensor list) shows these as
**"No data received"** — the 2015 Fit's ECU does not expose them, which is
why they were never in the 80:

- **Ambient Air Temperature** and **Engine Oil Temperature** — no data;
  *not* missing wishes, do not add. (Intake Air Temperature #10 is kept and
  is the usable ambient proxy at startup.)
- Also shown dead, and correctly absent: DPF temperatures/pressures
  (diesel), Ethanol / Alcohol Fuel %, exhaust gas temps B1S2/S3 + B2,
  exhaust pressures, Fuel Pressure (non-rail), Fuel Rate direct-from-ECU,
  Fuel Trim Bank 2 LT/ST, fuel trims Sensors 3–8, the Hybrid/EV battery
  set, MAF sensor B, the O2 Bank-2 set, Odometer (from ECU), Charge Air
  Cooler Temp, Boost Pressure Sensors A/B, Catalyst Temp B1S2 + B2S1,
  Accelerator Pedal Position F, driver's-demand / reference torque.

No keep-list item had to be invented: every kept PID exists in the second
backup with its real code/UUID, carried over by the script.

---

## 2. vehicles/1791456691380.tdv — vehicle profile fixes

| Field | Was | Now | Why |
|---|---|---|---|
| `tankCapacity` | 246.0517657 | **40.0** | Torque stores litres. UI showed 65 US gal (= 246.05 L); the 2015 Fit's tank is 40 L, so the UI will now show **10.6 US gal**. This was the root cause of Fuel Remaining (calc) stuck at ~43–47% and Distance-to-empty ~811 mi |
| `displacement` | 1.6 | **1.5** | 2015 Fit is 1.5 L (UI showed 1.6) |
| `fuelCost` | 0.3566322764983525 | **0.9403** | Storage is **per litre** — proven from the original: UI showed $1.35/gal and 1.35 ÷ 3.78541 = 0.356632, the exact stored value. New value = the $3.559/gal Gustavo paid 2026-11-24 at Speedway, Darien (3.559 ÷ 3.78541 = 0.94019; set to 0.9403, a 0.01% rounding with no practical effect). UI will show ≈ $3.56/gal |
| `name` | *(blank)* | **Fit 2015** | the field is plainly the profile-name field (UI "Profile name" was blank) |

**Untouched, deliberately:**
- `vehicleType=4` (UI "Cabriolet") — a cosmetic label no calculation uses;
  the numeric enum's other values aren't known, so blind-changing it risks
  landing on a wrong type. Fix in-app if it bothers, where the choices are
  visible.
- `weight=1400.0` — only feeds the HP/torque calculations, which are
  dropped from logging.
- `mpgAdjust=1.0` — already the neutral/correct value.
- `lastMPG`, `lastMPGCount`, `tankUsed`, `fuelUsed`, `fuelDistance`,
  `odoMeter` — Torque's own accumulated bookkeeping. `lastMPG` holds a
  garbage value (576695…), but it is internal state that real driving
  overwrites; hand-editing accumulated counters risks corrupting Torque's
  averages, so they were left exactly as found.

**"Current fuel level" slider (43% in the UI) — NOT changed, flagged:**
the slider's storage was hunted across every config file in the backup
(torqueConf.dat, torqueDial.dat, sharedPreferences, the .tdv, the trip
profile.properties files). **No explicit field exists.** The only candidate
is `.tdv tankUsed=106.607…`: its ratio to the old capacity is 43.33%,
suspiciously close to the slider's 43% and the calculated remaining of
43.39–43.49% in the logs — but the field is labelled a cumulative "used"
counter and the match is not exact, so the encoding is **not unambiguous
and was not guessed at**.
→ **10-second in-app fix for Gustavo after restore:** Vehicle Profile →
set the **Current fuel level** slider to **93%** (the post-fill ECU reading
was 92.94%). With the tank now correctly 40 L, the calculated Fuel
Remaining / Distance-to-empty will then start from truth.

---

## 3. sharedPreferences — one line

- `logGSesnsors` : `true` → **`false`** (G-sensor logging off; matches the
  dropped acceleration PIDs). Exactly one line differs from the base —
  verified. Nothing else in the file was touched, and no value from this
  file is reproduced here (it contains a credential — **do not share the
  backup zips publicly**).

## 4. torqueDial.dat — dashboard, position swaps only

Screen 1 already carried Revs (dial1), Speed (dial3) and Coolant (dial5).
The only swap needed:

- **dial17 (Fuel, PID 47)** ↔ **dial0 (Accel)** positions (x/y):
  Fuel moves to **x=26, y=130 — screen 1, top-left**; Accel takes Fuel's
  old spot on a later screen. Exactly 4 lines differ (x0, y0, x17, y17) —
  verified. No dial entries were fabricated.

Screen 1 is now: **Fuel · Revs · Throttle · Speed · Boost · Coolant.**

**Not on any screen — do not exist as dials:** there is **no Fuel Flow
dial and no economy/MPG dial anywhere in torqueDial.dat** (existing dial
PIDs are only Accel, Revs, Throttle, Speed, Boost, Coolant, the
0–60 / 0–100 / ¼-mi / ⅛-mi timers, HP, and Fuel).
→ **In-app adds after restore (optional, ~30 s each):** long-press an empty
dashboard slot → add a dial for **Fuel flow rate/hour**, and one for
**Fuel Remaining (Calculated)** or **Distance to empty** as the economy
readout. The Boost dial on screen 1 is dead weight on this NA car and is
the natural slot to replace.

---

## 5. Restore + rollback

**Before restoring:** the two original zips are your rollback — the second
backup is in Dropbox (GNB/Technical) and locally at
`../second/torqueProFullBackup_2023-10-27_1430.zip`; the first is at
`../original/torqueProFullBackup.zip`. Keep at least one copy off the phone.

**Restore (Gustavo, parked, ~2 min):**
1. Copy `torqueProFullBackup-DEFINITIVE.zip` to the phone.
2. In Torque, use the same Backup/Restore function that produced these
   backups and restore from the DEFINITIVE zip; then fully restart Torque.
   *(Menu wording varies by Torque version — use whichever restore entry
   points at a backup zip file; don't unzip it by hand into app folders.)*
3. Reconnect to the OBD adapter and check:
   - Settings → Data Logging & Upload → Select what to log shows **44**
     items, starting with Engine RPM / Coolant;
   - Vehicle Profile shows **Fit 2015**, tank **10.6 US gal**, 1.5 L,
     fuel cost ≈ $3.56/gal;
   - Dashboard screen 1 shows **Fuel top-left**, with Revs / Speed / Coolant.
4. Do the two in-app follow-ups from §2/§4: fuel-level slider → **93%**;
   optionally swap the Boost dial for Fuel Flow.

**Rollback:** restore `torqueProFullBackup_2023-10-27_1430.zip` (the
tick-everything state) or the original backup the same way. Nothing in this
process touches the car's ECU — Torque settings only.

**Honest status:** restore-ability of an edited zip is still **unproven**
until this restore is actually done on the phone — the format is plain
text with no checksum found, and the packaging now preserves the original
entry names/order exactly, but only the phone settles it. That's why the
rollback copies matter.

---

## 6. Verification (all run 2026-11-24, output in `verification.txt`)

```
built torqueProFullBackup-DEFINITIVE.zip (1254464 bytes)
entries: base=67 definitive=67
entry names + order: IDENTICAL (incl. leading '/')
entries differing from base: ['/vehicles/1791456691380.tdv', '/torqueConf.dat',
                              '/torqueDial.dat', '/sharedPreferences']
definitive PID count: 44
keep-list names: EXACT match with intended list
duplicate (pid,mode) pairs: none
per-index field sets + values: carried unchanged from source entries
tdv tankCapacity = 40.0 / displacement = 1.5 / fuelCost = 0.9403 / name = Fit 2015
sharedPreferences differing lines: 1 (logGSesnsors true->false)
torqueDial differing lines: ['x0', 'x17', 'y0', 'y17']
VERIFICATION: ALL CHECKS PASSED
```

Plus an independent fresh-unzip pass: `unzip -l` name lists identical
between base and definitive; the extracted definitive re-parsed clean —
indexes 0–43 contiguous, profile values as above, Fuel dial at screen-1
position, G-sensor logging false.
