# 2015 Honda Fit EX (GK5) Electronics, Power & Compute Architecture
**Owner:** Gustavo Bruno (Chicago / Uptown)
**Date:** October 2026
**Status:** Unified System Specification & Ideas Summary

*Received from Gustavo 2026-10-29 in side chat. Saved verbatim as the current unified spec, superseding the open-question state in the 2026-10-28 handoff where it makes a decision.*

---

## 1. Physical Envelope & Packaging Boundaries

* **Under Front Seats:** The 10.6-gal center fuel tank hump leaves only ~2.25–3.0" clearance beneath seat rails. No standard LiFePO4 battery fits here. Zone reserved exclusively for flat modules (<1.5" tall): Coolgear 110W PD, Raspberry Pi 5, GL.iNet router.
* **Trunk Spare Tire Well:** The T135/80D15 spare donut remains. OEM styrofoam tool insert removed and replaced with a compact canvas tool roll in the corner pocket. Flipping the donut face-down creates an internal cavity (~13" dia x 4.5–5" deep) plus peripheral corner voids for a 12V 30Ah–50Ah mini LiFePO4 pack.
* **Front Console & Dead 12V Socket:** Front 12V accessory socket (#36, 20A) to be replaced by flush-mount dual USB-C ports (Coolgear pass-through), backed by internal spring-loaded retractable flat-ribbon USB-C cables emerging from the console tray.

---

## 2. Power Subsystem Architecture

* **Shore Power / Garage Maintenance:** Overnight float via garage wall-mounted 5A–10A LiFePO4 smart charger (NOCO/Victron). Connected via a low-profile magnetic breakaway or flush bumper port (e.g., MagCode or Anderson SB50) to keep the aux battery maintained without cabin cable routing.
* **Winter Thermal Management:** LiFePO4 safely discharges down to -20°C while parked. Charging below 0°C is locked out. An adhesive 12V 15W–30W silicone heating pad is wrapped around the insulated battery. On cold starts (<2°C), the ESP32 dumps alternator power into the heating pad first until cell thermistors report +5°C, then flips the DC-DC charger enable line.
* **Driving Alternator Recovery:** 15A–20A DC-DC charger (Victron Orion-Tr Smart or equivalent). Must use an ignition/ACC sense wire (tapped from interior Fuse #36 or #17) to force charging and prevent cycling caused by Honda's Electronic Load Detector (ELD) dropping system voltage to ~12.5V.
* **Phone Charging:** Route C architecture. Coolgear ChargeIT! Mini 110W (CG-PD110C2) providing simultaneous 65W + 45W PD. Feeds console retractable reels and flush ports. Dedicated 14 AWG circuit to rear-seat passenger USB-C outlet.

---

## 3. Microcontroller & Vehicle Gateway (Unified ESP32-S3)

Consolidates CAN spoofing and low-power power management into a single board:
* **Hardware:** ESP32-S3 (native TWAI/CAN controller) + standalone SPI MCP2515 CAN controller (2 independent buses).
* **B-CAN Interceptor:** Sits inline on the factory Display Audio MX34 harness. Spoofs frame `12F85150` (gear in Park) and `12F85050` (speed 0) strictly for the head unit to lift HDMI-in-motion lockouts permanently.
* **Tier-0 Power Sentinel:** Sub-milliamp sleep draw. Monitors battery shunt/voltage, ignition state, and vehicle wake events (key fob presence, door unlock frames). Controls high-side MOSFETs to wake/sleep the Pi 5 and cellular router.
* **Steering Wheel Button Gateway:** Sniffs steering wheel buttons (Volume, Seek, Voice, Mode) from B-CAN and sends them over USB HID / UART to the Pi 5.

---

## 4. In-Cabin Audio/Video & "Carputer" (Pi 5)

* **Display:** Pi 5 micro-HDMI out -> factory 7" electrostatic screen via console HDMI port. Resolution 720p or 800x480.
* **Control:** 100% voice (Whisper / local LiteLLM) and steering-wheel controls. No factory touch integration required.
* **Dual-Zone Audio Matrix (PipeWire):**
  * *Cabin Stream (Sink 1):* Pi HDMI PCM audio -> Honda Head Unit -> Car speakers. Plays family music (Spotify/media) uninterrupted.
  * *Driver Private Channel (Sink 2):* USB DAC / I2S Class-D amp (MAX98357A) -> Dayton Audio DAEX25 sound exciters embedded inside driver headrest foam. Carries navigation turn-by-turn, private podcasts, voice prompts, and safety chimes without disturbing passengers.
  * *FM Compromise:* Stream WBEZ Chicago (91.5 FM) or radio streams online over cellular rather than toggling head unit inputs.

---

## 5. Communications & Antennas

* **Router:** 12V OpenWrt router (e.g., GL.iNet) with an LTE Cat-4/Cat-6 modem running Tailscale (`tag:car`). Keeps data footprint around 200–550 MB/mo for telemetry and API calls.
* **Antenna Placement:** Retain OEM roof shark-fin untouched (avoids headliner drop and coax mismatch). Mount low-profile adhesive 4G/5G MIMO blade antennas behind the plastic rear bumper cover or front A-pillar interior trim.
* **Home Wi-Fi Offload:** Automatically connects to home Wi-Fi when parked in the Uptown garage, offloading large video buffers and logs to the home server at zero cellular cost.

---

## 6. Vision, Security & Advanced Automation

* **Dashcam Allocation & DVR:**
  * Dedicated 2-channel commercial dashcam (e.g., Viofo) for independent accident logging and standard parking surveillance.
  * Secondary forward-facing camera (or RTSP sub-stream) feeding the Pi 5 + Google Coral TPU (USB or M.2 HAT+).
  * *Voice-Triggered Buffer:* Ffmpeg circular ring buffer in RAM (`/dev/shm`, last 3 minutes). Saying "Save that" or pressing steering-wheel button dumps the buffer to an MP4 and auto-syncs to home server upon garage Wi-Fi connection.
* **Driver Assistance (Pi 5 + Coral + CAN Fusion):**
  * *Time-to-Collision:* Forward camera expansion rate + CAN speed (`12F85050`) + brake pedal status. Chimes driver headrest if a fast closure is detected without braking.
  * *Lead Car Departed:* Chimes headrest at red lights if lead car departs and brake is held >2.5s.
* **Key / Phone Leave-Behind Warnings:**
  * ESP32 correlates ignition OFF + driver door cycle with BLE RSSI (phone inside) or B-CAN key fob state to chirp a warning if a phone or key is left behind.
  * BLE beacon on keychain checked against house garage ESP32 nodes to alert if driver heads to the garage without keys.
* **Smart Pothole & Navigation Logging:**
  * ESP32/Pi IMU detects vertical accelerations (>2.5g) and logs GPS coordinates. Pre-warns driver via headrest on subsequent approaches.
  * Geofenced ETA updates published to MQTT (`toam/car/eta_minutes`) to pre-condition home HVAC before arrival.
