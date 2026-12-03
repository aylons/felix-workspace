# Torque → Home Assistant — diagnostic note
Date: Tue 2026-11-17, ~08:03–08:20 CST (side chat, diagnosis-first; NO config changed)

## Setup
- Torque (Pro) on Pixel 11 Pro + Bluetooth OBD dongle, 2015 Honda Fit
- Home Assistant 2026.11.1 (Pi 4), externally reachable at https://home.aylons.com (verified: GET /api/ → "API running." via both normal egress and tailnet 100.90.175.98:8123)
- Core (built-in) Torque integration — NOT MQTT, NOT a config entry. It is a YAML
  sensor platform that registers a receiver view at GET /api/torque:
    sensor:
      - platform: torque
        name: car          # entities sensor.car_*
        email: <must exactly match Torque app's "User Email Address" (field `eml`)>
  Torque app must send: Upload to web-server ON, Web-server URL
  https://home.aylons.com/api/torque, "Send HTTPS: Bearer token" ON with a
  HA Long-Lived Access Token, PIDs selected under "Select what to log".

## Brief's findings (08:02–08:05, confirmed again 08:15)
- sensor.car_vehicle_speed / car_engine_rpm / car_engine_coolant_temperature:
  all "unavailable", last_changed 2026-11-15T14:23:44Z (Sun Nov 15 08:23 CST)
- Recorder history Nov 10–17 (retention window): zero real values, only
  "unavailable" stamps (Nov 10 window-start, Nov 10 14:03Z, Nov 15 14:23Z)
- No Torque/OBD notes in memory or in the canonical reference on bruno-home
  (re-checked 2026-11-17: only unrelated OBD/4G-dongle line in network reference)

## NEW findings 2026-11-17 ~08:15 CST — these correct the brief's conclusion
1. **The Torque receiver is NOT running in HA.**
   - GET https://home.aylons.com/api/torque (with valid HA auth) → **404 Not Found**.
     A loaded core Torque view would not 404 (it would process/error on the
     missing `eml` field, not disappear).
   - `torque` is absent from HA's loaded components list (379 components checked).
   - No torque config entry — expected for the YAML platform, so the YAML entry
     is the thing to check: it is missing, not included, or failed to load.
2. **All car entities are orphans.** Every sensor.car_* state carries
   `"restored": true` — restored from state cache at the Nov 15 restart, not
   provided by a live platform.
3. **It is more than the 3 named sensors** — 14+ entities exist, all restored /
   unavailable with the identical Nov 15 stamp:
   car_vehicle_speed, car_engine_rpm, car_engine_coolant_temperature,
   car_fuel_level, car_gps_speed, car_gps_longitude, car_gps_latitude,
   car_gps_bearing, car_gps_altitude, car_pid_0xff1249, car_pid_0xff126a,
   car_pid_0xff126b, car_pid_0xff124d, car_pid_0xff123b
   → It DID work at some point (a rich PID + GPS set was received and created
   these), but last real data predates the recorder retention window
   (≤ ~Nov 7–10). No synthetic test data was left behind: a probe with a dummy
   PID returned 404 and created no entity (verified).
4. Correction to the main-chat remark on Nov 17: this path is **not MQTT**
   (Mosquitto is loaded in HA, but Torque core does not use it).

## Revised conclusion
The brief said "HA side exists and is waiting; break is phone → HA."
That is only half right. **There are (at least) two breaks in series:**
- **Break A (HA side, proven):** Torque platform not loaded → /api/torque 404s.
  Even a perfect phone would lose every upload today.
- **Break B (phone side, unproven, still to check parked):** whether Torque is
  running/connected/uploading at all during drives. Cannot be assessed until
  Break A is fixed, because there is currently nowhere for uploads to land.

## Parked work session — in this order (Gustavo present, no changes without him)
### 1. HA side first (computer only, no phone needed)
- [ ] Open HA configuration.yaml / sensors.yaml (File Editor / Studio Code /
      Samba — whichever is installed) and find whether a `platform: torque`
      entry with `name: car` exists; note the exact `email:` value (do not
      paste it into chat/logs unnecessarily).
- [ ] Check HA startup logs around Sun Nov 15 08:23 CST for torque / sensor
      setup errors (Settings → System → Logs; /api/error_log returns 404 on
      2026.11.1, so use the UI / supervisor log).
- [ ] If the entry is missing: re-add it (Gustavo approval required — config
      change), restart HA, then verify GET /api/torque no longer 404s and
      `torque` appears in loaded components.
### 2. Phone side (parked, phone in hand)
- [ ] Torque → Settings → Data Logging & Upload → Realtime Web Upload:
      Upload to web-server ON; Web-server URL exactly
      `https://home.aylons.com/api/torque`; Send HTTPS Bearer token ON,
      Bearer = a HA Long-Lived Access Token; User Email Address exactly
      matching the YAML `email:` (this email match IS the identity check —
      core Torque has no separate device ID).
- [ ] Logging Preferences → Select what to log: confirm the PIDs behind the
      14 existing entities are still selected.
- [ ] Web Logging Interval: 2 s default is heavy for the recorder — propose
      10–20 s (Gustavo's call). "Only when OBD connected" ON.
- [ ] Is Torque actually running + BT-connected to the dongle on drives?
      Auto-start on BT connection? Android: Apps → Torque → Battery =
      Unrestricted (battery optimisation is a known killer for this).
- [ ] Reachability from the road is solved by home.aylons.com (public HTTPS) —
      no LAN address, no Tailscale-on-phone requirement, IF that URL above is
      what's configured. Confirm no 192.168.x URL is in there.
### 3. Acceptance (one drive)
- [ ] During/after one drive: sensor.car_* go live (not restored), and
      recorder history accumulates real speed/RPM/coolant values.
- [ ] Once confirmed, write the working setup (URL form, email-match rule,
      interval, battery setting — no token value) to the canonical reference
      on bruno-home so this is never re-diagnosed from scratch.

## RESOLVED 2026-11-20 (evening session, Gustavo present by phone from the car)
- HA side: the `platform: torque` entry was ABSENT from all YAML (grep = zero
  hits). Re-added under the top-level `sensor:` block with
  email aylons@Gmail.com (exact value read from the Torque app; the custom
  platform compares case-insensitively). Backup:
  /config/configuration.yaml.bak-2026-11-20-torque on the Pi.
  API check_config = valid; HA restarted via API service call.
- Discovery: HA runs a CUSTOM fork (custom_components/torque, "Torque OBD"
  v1.1.0, Oct 8) of the core platform — same YAML shape, same /api/torque
  path, resilient variant. The old Félix LLAT was dead (401) — tokens had
  been rotated; Gustavo created a fresh LLAT during the session.
- Phone side: URL was already correct; Upload ON; Only-when-OBD ON;
  Bearer toggle was OFF -> Gustavo turned it ON and set the new token.
- Verification: /api/torque 404 -> 200; eml probe -> "OK!". Live drive-home
  data: sensor.car_vehicle_speed 64.0, GPS speed + latitude streaming to
  Uptown. rpm/coolant "unavailable" and fuel 0.0 in the first data — PID
  selection watch item for the next drive.
- Working setup written to the canonical reference:
  bruno-home /home/aylons/projects/toam/reference/home/torque-obd.org
- Access path that worked: bruno-home -> aylons key -> root@100.90.175.98
  (Pi), /config/. (felix's own key is NOT authorized on the Pi.)

## PID selection + fuel planning — Gustavo's steer (2026-11-20 evening)
- Gustavo: not worried about storage; mild concern battery/data, but plenty of
  data and low driving volume — do NOT under-select. Include potentially-useful
  PIDs; exclude only definitely-useless or redundant ones. Felix to specify the
  set (he does not want to do the cost math himself).
- Felix's cost answer: the binding constraint is NOT storage/data/battery —
  at a 10 s web-upload interval ~25 fields ≈ 2 KB/upload ≈ 0.7 MB per driving
  hour (≈10 MB/month at his volume); CSV storage a few MB/month; battery a
  non-issue while plugged in in the car. The real cost of logging everything
  is OBD polling dilution: the ELM327/BT link reads PIDs serially, so every
  added PID slows the refresh of all others, and unsupported PIDs return junk
  zeros / time out. Curated set ≈ 30 items, 10 s interval.
- Audit rule: after one full drive, any enabled PID that never produced a
  sensible value in HA gets switched off.
- Evidence check 2026-11-20 evening: rpm + coolant got ZERO real values all
  day (not selected for logging, most likely); fuel_level got exactly ONE
  sample, 0.0 at 17:30 CST, while speed/GPS streamed — PID 0x2F support on
  this ECU is in doubt.
- FUEL TEST (pending, 30 s, engine on, parked): put a Fuel Level gauge on the
  Torque dashboard, compare against the tank Gustavo knows he has.
  - Torque shows a plausible % but HA shows 0.0 → fork/mapping issue, Felix's side.
  - Torque also shows 0 / no data → ECU does not expose 0x2F; fall back to
    Torque's calculated Fuel Remaining (needs vehicle profile tank capacity —
    2015 Fit = 40 L — and a known-full starting point at a fill-up).
- DESIRED AUTOMATION (Gustavo, 2026-11-20): pre-departure fuel planning,
  fully behind the scenes — fuel level + estimated range (recent MPG from HA
  history) vs the day's planned drives; recommend where to stop for gas,
  whether a detour is worth it (his ~$1 saved per minute rule), or warn before
  leaving if he cannot safely reach the cheaper station. Build only once the
  fuel reading is verified trustworthy + a few drives of history exist.

## Design decision — in-car Pi gets a WIRED OBD link (Gustavo, 2026-11-20)
- Stated in this thread right after the Bluetooth polling/battery/data
  discussion: "For a rpi in the car, wired then." Registered as: when the
  carputer Pi (Oct unified spec) takes over car data logging, its OBD
  connection is wired (USB ELM-class adapter or CAN HAT), NOT Bluetooth,
  and NOT dependent on the phone/Torque.
- Consequences:
  - Removes the phone from the chain (no Torque, no phone battery/data,
    no Bearer-token/LLAT failure mode like the Nov 20 break).
  - Wired USB polling is several times faster than BT ELM — the PID
    polling-dilution constraint relaxes; local store-and-forward logging
    replaces live upload (sync to HA on garage Wi-Fi / LTE-Tailscale,
    as the Oct spec already plans for video/logs).
  - A Pi can enumerate the ECU's supported-PID bitmasks directly
    (Mode 01 PIDs 00/20/40) — this settles definitively whether the Fit
    exposes fuel level (0x2F), RPM (0x0C) and coolant (0x05), instead of
    inferring from Torque's behaviour.
  - Does NOT by itself fix a PID the ECU doesn't expose; the fuel-level
    question is identical on wired.
  - OBD port pin 16 is always-on 12 V: the wired adapter + Pi must ride
    the Oct spec's two-tier power design (Tier-0 sentinel, ignition-aware
    boot/sleep on the aux battery), never a permanently-live Pi on the
    starter battery.
  - Relationship to the Oct 29 unified spec: that spec had CUT OBD
    logging (speed/brake from B-CAN via the ESP32 gateway instead).
    This decision reinstates wired OBD as the diagnostics/fuel/logging
    path; B-CAN interception (head-unit spoofing, steering buttons) is
    unaffected — the two coexist.

## ESP32 options for the wired OBD path (asked 2026-11-20, Felix's survey)
1. DIY — already inside the Oct unified spec: ESP32-S3 (TWAI controller
   built in; only a transceiver is needed — SN65HVD230/TJA1050 class,
   ~$1.38 boards from the Oct hunt; MCP2515 only for a second bus) +
   OBD pigtail on F-CAN 500k. Direct Mode 01 request/response + passive
   sniffing. The spec's gateway already has two CAN channels (native TWAI
   + MCP2515): one serves the B-CAN interceptor, the other can serve OBD
   diagnostics/logging. ESP32 = always-on logger + Tier-0 sentinel
   (deep-sleep sub-mA class vs Pi ~watts), logs to SD/flash, pushes to HA
   via the car LTE router or garage Wi-Fi; Pi demotes to cameras/Coral,
   booted on demand. Cost: custom firmware (Mode 01 decoding is standard;
   PID-support enumeration included). Coding routes to the VPS agents per
   Gustavo's orchestration doctrine.
2. Off-the-shelf dongle — MeatPi WiCAN Pro ($89, meatpi.com, checked
   2026-11-20): ESP32-S3 + dedicated OBD interpreter chip (all legislated
   OBD-II protocols), microSD logging (SQLite/CSV/JSON + raw CAN), native
   Home Assistant integration with no broker and no app, MQTT/HTTPS/
   WireGuard, wake-on-motion IMU, USB host port for GPS/LTE (ESPNetLink).
   Original WiCAN is $42 (no SD, HTTP/MQTT only). Fastest ESP32 logging
   without building hardware; also works with Torque/Car Scanner as an
   ELM-class adapter. Plugs into the OBD port (wired to the car; uplink
   is Wi-Fi to the car router / home network).
3. All-in-one telematics — Freematics ONE+ Model B: classic ESP32,
   Arduino-programmable, OBD + internal u-blox GNSS + LTE CAT-1 +
   microSD + motion sensor in one dongle. Most complete standalone unit;
   more money and a more opinionated platform.
4. Middle path: ESP32 + serial OBD interpreter board (SparkFun OBD-II
   UART / STN1110 class, or Freematics UART adapter) — keeps ELM-style
   AT commands, wired serial, no direct-CAN firmware work.
- Felix's recommendation (not a Gustavo decision): the spec's own S3
  gateway for the unified build; WiCAN Pro only if standalone ESP32
  logging is wanted before that build, or as a reference unit.
