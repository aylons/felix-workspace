# Torque Pro Bluetooth connect diagnosis — 2026-12-03

Symptom (Gustavo, 2026-12-03 ~07:42 CST): Torque only connects to the Bluetooth OBD
dongle after he physically unplugs and replugs the dongle while the car is running.
HA received nothing on the morning drive until 07:08:59 CST, then a burst of
38 fuel points in ~11 s plus live speed/RPM/coolant — i.e. the dongle became
connectable only at the replug (~07:09), and Torque uploaded on connect.
Fuel received: 43.53%.

Setup: 2015 Honda Fit · Pixel 11 Pro · Torque Pro 1.12.108 · generic ELM327-class
Bluetooth dongle (model not recorded).

## Imported sharedPreferences (re-extracted 2026-12-03 from definitive-v2 backup)

- connection=Bluetooth
- bluetoothAddress=01:23:45:67:89:BA
- automaticBluetooth=true
- startOnBootPref=false, delayedStart=false
- bluetoothBugWorkaroundb=Automatic
- forceConnection=off
- obdSleep=false, allowSleep=false, powerSave=false  ← Torque is NOT putting the adapter to sleep

## Ranked root-cause analysis

### 1. Dongle-side sleep with no wake (MOST LIKELY — the dongle, not Torque, not the phone)
Cheap ELM327 clones are powered from OBD pin 16 (always-on 12 V), but their clone
firmware drops the Bluetooth module into a low-power state after ignition-off /
bus silence and does not resume page-scanning on ignition or CAN activity.
A connection attempt from the phone then has nothing to connect to. Unplug/replug
is a cold boot: the module boots, advertises, accepts the RFCOMM connection.
Evidence:
- Replug (a pure power cycle — nothing on the phone changed) is the only thing
  that worked this morning. Torque was open in the foreground beforehand
  (settings were being changed) and still could not connect until ~07:09.
- Torque-side sleep settings are all off (above), so Torque isn't causing it.
- OBD-AUS (ELM327 Bluetooth seller): "This device may need to be replugged on
  and off a vehicle's OBD2 port to wake it up if it goes into low power mode
  and if it does not connect automatically. This is standard for our OBD2
  ELM327 Bluetooth device."
  https://picclick.com.au/OBD2-Car-Scan-Tool-Bluetooth-Diagnostic-Car-Scanner-317674866582.html
- AutoScanHQ, "OBD2 Adapter Sleep Mode Explained": "Many adapters fail to
  auto-wake when the CAN bus sleeps and require an explicit reconnect";
  unplug/re-insert is the standard wake for a stuck device.
  https://autoscanhq.com/obd2-adapter-sleep-mode-explained/

### 2. Torque/Pixel background auto-connect not firing (contributing, not sufficient alone)
Torque's auto-connect is a background process; the Torque admin's standard
questions for "connects only sometimes" are whether the screen was on and
whether the OS is killing Torque in the background (forum: "random bluetooth
connect", torque-bhp.com). This plausibly explains the missing Nov 24 evening
leg. It does NOT explain this morning: Torque was foreground and still failed
until the replug. Fix for this leg: exempt Torque from battery optimisation
(Pixel: Settings → Apps → Torque Pro → App battery usage → Unrestricted).
https://torque-bhp.com/community/main-forum/random-bluetooth-connect/

### 3. The placeholder-looking MAC 01:23:45:67:89:BA — EXONERATED
bluetoothAddress is the stored value of Settings → OBD2 Adapter Settings →
Choose Bluetooth Device (Torque wiki Getting Started: "select 'Choose Bluetooth
Device' and select the adapter you paired with earlier"; Torque admin: "you
have to select this in the app so it knows what to talk to").
https://wiki.torque-bhp.com/mediawiki/index.php?title=Getting_Started&oldid=118
But 01:23:45:67:89:BA is not a Torque placeholder — it is the actual Bluetooth
address the cheap clone modules ship with, shared across the clone family.
Independent evidence: a Hybrid Assistant report from an unrelated user lists
"MAC Address 01:23:45:67:89:BA, Name ELM327 v2.1, Manufacturer OBDII to RS232
Interpreter" (the AT@1 default string is itself the clone signature).
https://attachments.priuschat.com/attachment-files/2026/05/290969_Report_2026-05-17_19-26-20.pdf
So Torque is very likely pointing at the dongle's real (only) address.
Decisive logic: if Torque were trying to reach a wrong address, replugging the
dongle could not have fixed anything — the replug worked, so the address path
is fine; the dongle simply wasn't accepting connections until it cold-booted.
Still worth a 10-second visual check (see Fix) that Choose Bluetooth Device
shows the OBDII/ELM327 entry selected.

### 4. Pixel BT stack "requires the dongle to advertise first" — mechanism, not a separate cause
For Bluetooth Classic SPP the phone is the initiator, but it can only connect
to a device that is page-scanning/connectable. A sleeping clone is not. This is
cause 1 seen from the phone side; no Pixel fault implied.

### 5. Bluetooth bug workaround / force-connection mode — not implicated
bluetoothBugWorkaroundb=Automatic is Torque's "Hang fix for HTC/Samsung
devices" (General Settings), applied automatically when triggered; Pixel stock
ROM is not its target. forceConnection=off is the Torque admin's recommended
default ("you should leave it to 'off'"). No evidence either is involved; do
not change them as a primary fix.
https://torque-bhp.com/community/main-forum/problems-connecting-to-ecu/

## Fix identifiable now (settings, no purchase)
1. Torque → Settings → OBD2 Adapter Settings → Choose Bluetooth Device:
   confirm the OBDII/ELM327 dongle is the selected device. (Expected already
   correct — stored MAC matches the clone family address.)
2. Pixel → Settings → Apps → Torque Pro → App battery usage → Unrestricted,
   so Torque's background auto-connect survives Doze. Helps cause 2 only.
3. The cause-1 behaviour itself has no Torque setting: a clone that won't wake
   can't be configured out of it. Hardware swap (below) is the real fix.

## Parked-car test (one test, <2 min, discriminates cause 1 vs cause 2)
Precondition: car has sat ignition-off for at least ~15 min with the dongle
left plugged in (its normal asleep state). Driver's seat, phone in hand.
1. Start the engine. Do NOT touch the dongle. Open Torque and watch the
   adapter icon for 60 seconds.
   → Connects: dongle wakes on ignition fine; the problem is Torque's
     background auto-start (cause 2). Battery exemption + opening Torque
     before driving is the whole fix.
2. If not connected: toggle the phone's Bluetooth off and back on, return to
   Torque, wait 30 seconds. (Resets the phone stack and forces a fresh
   connection attempt at a dongle that has had power and bus activity the
   whole time.)
   → Connects now, dongle untouched: phone/Torque trigger side (cause 2).
3. If still not connected: unplug the dongle, plug it back in.
   → Connects within ~15 s (expected): dongle-side sleep confirmed
     (cause 1) — only a power cycle made it connectable, after both the app
     attempt and a full Bluetooth-stack reset failed against it.
Report which step number connected.

## Would a better dongle eliminate this class of problem? Yes.
The failure class is "clone firmware sleeps and never wakes." Branded adapters
implement documented auto-sleep AND auto-wake (on OBD bus activity / voltage
change), which is exactly the missing behaviour.
- Vgate vLinker MC+ (BT3.0/BLE4.0) — ~US$40–69 (US price history: current
  $68.99, average $58.23, low $44.79; some importers list BT4.0 at $39.99).
  Auto sleep (~3 mA) with up to 5 wake sources incl. OBD bus activity and
  "automatic remote wake-up", firmware updates, Torque explicitly supported.
  This is the value pick for a 2015 Fit fuel logger.
  https://pricehistory.app/p/vgate-vlinker-mc-bt3-0-ble4-0-or7uQumb
  https://www.obdhelper.com/products/vgate-vlinker-mc-elm327-v2-2-bluetooth-4-0-obd2-scanner-obd-2-wifi-bimmercode-forscan-auto-car-diagnostic-tools-elm-327-v-1-5
- OBDLink MX+ — US$139.95. Automatic sleep/wake, BatterySaver 2 mA sleep,
  faster PID rates, Ford MS-CAN / GM SW-CAN (irrelevant on a Honda),
  3-year warranty. Eliminates the same problem but at 2–3.5× the price;
  the premium buys networks and speed this car/use-case doesn't need.
  https://obdscannerguide.com/guides/bluetooth-obd2-scanner/
No purchase authorised — run the parked test first; if cause 1 confirms,
the MC+ class of adapter is the fix.

## Still open
- Return leg today (~15:00–16:00 CST) HA check: GET
  https://home.aylons.com/api/states/sensor.car_fuel_level — if data only
  appears after another replug, that is a second datapoint for cause 1.
