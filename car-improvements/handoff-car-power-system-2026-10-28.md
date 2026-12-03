# HANDOFF — 2015 Honda Fit EX Car Power System & Electronics Build

**Prepared by:** Felix (Muse), 2026-10-28
**For:** The receiving agent (expected: a future Faifo domain for real-life builds — Gustavo will confirm the channel)
**Status:** RESEARCH + ARCHITECTURE ONLY. Nothing purchased, nothing ordered, no seller contacted. Gustavo paused this on 2026-10-28 saying he lost track of it in chat, prefers other interfaces for big projects, and will return to it when he is more decided. **Do not buy anything without his explicit approval with a live total shown first — that is his standing rule everywhere.**

---

## 1. The owner and how to work with him

- Gustavo Bruno, Chicago (Uptown), America/Chicago. Communications / hardware / firmware engineer (industrial electronics, DSP, RF). Treat him peer-to-peer: never explain comms/RF/protocol basics, give cost deltas, trade-off tables, and real specs. He catches spec mismatches himself and loses trust when an assistant doesn't check — **always verify a candidate against the stated spec, especially simultaneous/loaded ratings vs headline ratings, before recommending it.**
- He is fine with over-engineering and over-measuring. He is NOT fine with overpaying.
- Clean-install aesthetic is a hard constraint across his home and car work: nothing visibly added, no clutter in the cabin.
- Dictation from him is often garbled; decode generously and confirm names/numbers rather than answering the wrong question.
- Earlier direction from Gustavo to Felix (2026-10-09): ideas and architecture exchange; implementation (code/configs) belongs to his dedicated coding agents unless he explicitly asks. The receiving agent should confirm its own lane with him.

## 2. The vehicle (verified facts)

- **2015 Honda Fit EX** (GK generation), Gustavo's car. Cabin is very small — a recurring, decisive constraint: gear must live out of the visible cabin.
- Display Audio: 7-inch, 800×480 electrostatic touchscreen, HDMI input in the front console, 2 USB ports, 2× 12V accessory sockets (front console + center console).
- Factory HDMI behavior: video displays **only when stopped**, resolution **720p or lower**.
- Accessory socket fuses (owner's manual, interior Fuse Box A, behind the instrument panel / label under the steering column):
  - **#36 — Front ACC Socket, 20A**
  - **#17 — Console ACC Socket, 20A** (separate circuit from the front)
  - Related: #37 — ACC, 7.5A
- Gustavo's front 12V socket is dead; he believes the fuse blew (#36 is the prime suspect). Quick discriminator he has not yet reported back on: if the console socket still works, it's just the front circuit. He expects to open the front console area anyway during this work.

## 3. Gustavo's goals, in his own order and words (paraphrased faithfully)

1. **Power first.** A power unit that charges **multiple phones via USB-C at the same time**, with the unit hidden under the dashboard/console — "I want to move things out of the cabin as much as I can."
2. **Dashcam** installed later, cabled internally — explicitly NOT through the cigarette-lighter plug.
3. **5G wireless router** later, possibly reusing the roof antenna (the car's shark-fin) rewired as a mobile-network antenna.
4. **Raspberry Pi as head unit**: Pi video out → the car's factory HDMI input as display; control by **audio/voice instead of touch**; if the factory touchscreen could somehow be hacked for control, "even if it's a very crude control it would be immensely useful — I'll make a UI specifically for that." He later confirmed he would build that UI himself if crude control (steering-wheel / hard buttons + voice) is available.
5. **The industrial-units turn (2026-10-27, decisive):** He asked to broaden the search beyond car accessories to "unfinished" units from any application domain — modules with cable harnesses / terminal connectors, meant to be installed behind panels, hidden from view, wired out to a separate panel connector as the only visible part.
6. **Scope expansion (2026-10-27, decisive):** If industrial units go in, they become a **general power source for other devices (Pi and future loads)** rather than those devices relying on the car's factory electrical system. He **will put an auxiliary battery in the car** (placement not yet found) and stated: **"If you're designing the car power system, you need to think about battery management."** Felix is the designer of this power system unless Gustavo reassigns it.

### His earlier settled direction (from brainstorming, 2026-10-14 — direction, not purchases)
- Carputer concept: Pi 5 (OBD logging, dashcam viewing, optional Coral TPU).
- Two-tier power: an always-on low-power sentinel (ESP32-class + PIR) that event-boots the Pi via MOSFET; LiFePO4 aux battery + DC-DC charger + USB-C PD outlets.
- The car is often parked **substantially longer than 24 hours** → parked systems need aggressive power management; an always-on Pi is not viable.
- Remote start (Fortin EVO-ONE) is a separate winter project, purchase DEFERRED by Gustavo ("not now") — do not fold it into this build or push it.

## 4. Findings — phone-charging hardware

### 4.1 The spec used for filtering (Felix's, accepted implicitly by Gustavo)
At least 2× USB-C fast-charging **simultaneously** (target ≥30W per port at the same time, not a single-port headline number), 12V vehicle power, form factor that can be fully hidden. This filter killed most of the market — see §4.4.

### 4.2 Route A — Consumer charger hidden in a new hidden 12V socket
Verified 2026-10-27 via live product pages (prices are that day's; re-verify before any purchase):
- **Anker Nano Car Charger (167.5W, 3 Ports)** — anker.com, $53.99 list / **$37.79** with the auto-applied saving shown that day; in stock, est. delivery 3–7 business days. Output breakdown as stated: USB-C1 100W + USB-C2 45W + USB-A 22.5W. Strongest verified simultaneous spec found. Requires first wiring a new 12V socket behind/under the dash; charger plugs into that, cables stay plugged in behind the dash and emerge where wanted. Most swap/upgrade-friendly route, least "built-in" feel.
- **Anker Nano 75W Car Charger** — anker.com, $29.99, in stock. Explicitly stated simultaneous: built-in retractable USB-C cable 45W + USB-C port 30W = 75W. One output is the retractable cable (29.5 in) — arguably a feature in a small cabin.
- Excluded in the same pass: Anker 535 (67W) was sold out.

### 4.3 Route B — Flush panel-mount socket replacing the dead front socket
- **Scanstrut Flip Pro Max SC-USB-F3** — scanstrut.com, **$74.99** (MSRP ex tax), listed with Add to Cart. TRUE dual USB-C panel socket, round mount, needs a Ø32mm (1.25") hole, 42 × 51 × 80.5mm, IPX4 with cover closed, 10–32V input, 10A fuse recommended. **Caveat (do not present as verified): on a 12V system each port caps at 36W (5/9/12V @ 3A), and the page does NOT publish a C1+C2 simultaneous split for 12V** — the honest reading is "up to 36W + 36W by per-port profile, unconfirmed simultaneously." Marine-grade quality, cleanest OEM look.
- **Scanstrut Flip Pro Multi SC-MULTI-F1** — $96.99. Dual USB-C + a 12V socket in one rectangular panel (107.1 × 51 × 79.7mm). Same output caveat as the F3; the panel is large for the Fit's front console — viable mainly on a custom under-dash panel.
- Their cheaper siblings (Flip Pro F1 / Plus F4 / Duo) each have only ONE USB-C port (rest is USB-A) and fail the spec — including the original Flip Pro SC-USB-F1, which is 1× USB-C (36W max on 12V) + 1× USB-A.

### 4.4 Rejected / unverified — do not revive without new evidence
- **Blue Sea Systems socket-mount USB chargers** (e.g. model 1045 and family): USB-A-era, ~24W total class. Fail.
- **Cheap panel sockets (Qidoe 65W/83W class and similar):** headline is 1× 65W USB-C + 1× 18W USB-A — only one fast USB-C. Fail. (A "dual QC3.0 + 30W PD" Qidoe variant totals 66W across 3 ports with only one USB-C.)
- **Cheap bare PD boards (~$13–15, IP2368 / "100W full-protocol module" class):** listings themselves warn that with both ports in use, output drops to **5V slow charging only** ("recommended to use only one port"). Fail for multi-phone use. A multi-phone module needs independent converters per port.
- **Could NOT be verified (not the same as failing):** Qidoe dual-USB-C panel mount, Obeaming 100W PD panel socket, DAMAVO dual-USB-C panel mount — Amazon US refused the checking agent's access ("unauthorized AI agent" notice), so no price/stock/simultaneous spec was confirmed for these. UGREEN's 145W car charger was not found on ugreen.com (only a 25W MagFlow wireless car charger, which fails the spec).

## 5. Findings — Route C: the industrial split architecture (Gustavo's preferred direction, NOT yet his decision)

Category confirmation: this exists as **industrial mountable USB chargers** (vehicle / kiosk / robot integration market), not car accessories. The standout vendor is **Coolgear (ChargeIT! Mini line)** — steel chassis, surface/wall mounting flanges, DC input on terminal blocks (vendor FAQ: terminal blocks chosen because they are vibration-proof for mobile/industrial use; modules are marketed for direct vehicle-battery power without an inverter). Low-power variants are even sold as bare PCBA boards.

### 5.1 Verified core BOM (checked on live product pages 2026-10-27; re-verify prices before purchase)
- **Hidden module: Coolgear ChargeIT! Mini 110W, model CG-PD110C2 — $91.99 direct from coolgear.com**, in stock.
  - Output: **65W + 45W USB-C, simultaneous**, 110W combined; PD 3.0 / PPS; screw-lock cable compatible.
  - Input: **12–24V DC** (spec range 11.4–30V) via **2-pin terminal block**.
  - Dimensions: **3.48 × 2 × 1.03 in**, steel surface-mount chassis. Small enough for under-dash or under-passenger-seat.
  - Same item at DigiKey: $110.49 (Marketplace, 11 in stock that day) — **buy direct from Coolgear**.
- **Visible part: Coolgear 3ft USB Panel Mount Extension, model CG-USB3PX2C-3ft — $20.99 direct**, in stock.
  - Two female USB-C panel-mount ports (bracket, screws/nuts, dust cover included) → two male USB-C plugs, 3 ft, 5Gbps data.
  - Vendor states **100W pass-through per port** with a PD charger, so it does not bottleneck the 110W module. (Design note from Felix: keep module-to-panel runs as short as practical — 3 ft of vendor-rated cable is acceptable; long/thin generic USB-C extensions drop voltage and female-to-female USB-C extension is technically out of spec, so use male-to-female pigtails like this one.)
  - Same item at DigiKey: $27.29 — buy direct.
- **Core pair total: $112.98 before shipping/tax.** Add: fused feed wiring, add-a-fuse tap or aux-distribution circuit, grounds, loom/grommets (not yet priced).

### 5.2 ⚠️ CORRECTION — read this before using any earlier note
An earlier Felix summary (and the 2026-10-27 daily log) described Coolgear's **200W model CG-PD200MAX ($98.49)** as a 12–24V part with 100W + 100W output. **That is wrong.** Its product page states **+24–28V DC input only**. It cannot run directly on the Fit's 12V system (it would need a 24V supply) — **do not spec it for this car.** Felix corrected this to Gustavo on 2026-10-27 as soon as the product page was read.

### 5.3 The actual 12V high-power alternative
- **Coolgear CG-PD280EPR-UM — $108.99 direct**, in stock that day: **140W + 140W USB-C PD 3.1 EPR**, input listed 12–24V (spec table 9–30V), 4-pin terminal block, 3.75 × 2.75 × 0.75 in. Caveats: sold as an **evaluation product (purchase limited to 1–3 units unless approved, US shipping only)**, and 140W/port requires EPR-rated cables (not included). Relevant only if the system grows to laptop-class loads; at full output on 12V it would draw ~26A from the aux battery — a deliberate distribution circuit, not a casual tap.

### 5.4 Cheaper panel-jack alternative
- **Adafruit 6069 USB-C small round panel-mount extension pigtail — $4.50 at DigiKey** (447 in stock that day), single port, female panel mount → male plug. Buy two for two ports. **DigiKey's page states no PD wattage rating or length** — treat as phones-only until its rating is verified.

## 6. Findings — HDMI while driving (documented, Fit-specific)

**A complete, published project exists for this exact car: GitHub `Ductapemaster/HondaFitHDMI`** — "Hacking the 2015 Honda Fit head unit to allow HDMI input while driving." Key technical findings from its wiki:

- The HDMI lockout is a **logical OR of two B-CAN signals**: (1) gear not in Park — **B-CAN frame 12F85150**; (2) vehicle speed > 0 — **B-CAN frame 12F85050**. GPS speed does **not** affect the lockout.
- Working solution: a **CAN interceptor inline on B-CAN between the car and the head unit** — Teensy 3.1 + MCP2515 CAN module (the car's bus is mirrored through; the head unit's clock needs the return direction, so one-way passthrough isn't the final form). It rewrites those two frames **for the head unit only** (always Park, speed 0). Result per the project's test log: **HDMI enabled at all times, and all other motion lockouts lifted** (menus/features disabled in motion become permanently enabled). Firmware **`hdmi_enable`** is published in the repo; prototype hardware used JAE MX34-series connectors (head-unit socket MX34020NF1 / car-side plug MX34020SF1).
- What does NOT work alone:
  - **Grounding the parking-brake signal**: on the bench this only set the expected flags in the diagnostic menu; HDMI stayed off — the unit requires a minimum valid B-CAN configuration.
  - **Faking Park only**: worked stationary, HDMI died again once moving (the speed frame must also be spoofed).
  - **Diagnostic-menu "DD VSP Error" → OFF**: this setting cancels the driver-distraction function that is driven by B-CAN info, and on the sibling Civic it allowed video in Drive but cut at ~3 mph. Treat as a partial measure, not the fix. (Diag menu access on this unit: hold **Power + Home + Eject** together; enter from a menu other than the main one.)
  - **Honda Hack / autohack rooting**: dead end for the Fit — its maker specifically excludes the Fit, and a FitFreak owner's attempt on a GK Fit hit a greyed-out ADB option. The EU "Honda Connect" Android rooting path (XDA, Honda Permissions app) is a different head unit family; do not assume transferability.
- **Open engineering cautions Felix raised (unverified, still to be resolved in design):** if the head unit always sees Park + 0 speed, check the effects on (a) reverse-camera triggering (which signal/frame actually triggers it), (b) speed-sensitive volume, (c) the head unit's trip/fuel displays that consume B-CAN data. A selective interceptor — spoof only while HDMI is the active source, pass reverse through untouched — may be the clean version.
- Sources:
  - Project wiki (test log): https://github-wiki-see.page/m/Ductapemaster/HondaFitHDMI/wiki/Test-Log
  - Head-unit technical info (lockout frames, diag menu): https://github-wiki-see.page/m/Ductapemaster/HondaFitHDMI/wiki/Head-Unit-Technical-Information
  - Project home: https://github-wiki-see.page/m/Ductapemaster/HondaFitHDMI/wiki

## 7. Findings — touchscreen control of the Pi

- **No documented success exists** (searched 2026-10-27) for extracting touch from this head unit to control an external device. Technical reason: touch coordinates are internal to the head unit (panel controller → its own SoC); HDMI-in carries no touch backchannel, and nothing publishes touch over the car's USB ports or B-CAN.
- Plausible-but-novel path (nobody has published it): tap the touch controller's bus inside the head unit and translate to USB HID for the Pi — contingent on the controller still reporting while the unit is in HDMI source mode. Research project, not a plan.
- **The realistic crude control, which Gustavo accepted**: steering-wheel buttons and head-unit hard keys (they live on the same buses the CAN interceptor already sits on) + voice control, with a Pi UI designed around a few big actions. Gustavo: "I'll make a UI specifically for that" / he will build the UI himself if crude control is available.
- Commercial motion-lockout bypass modules (NAViKS, Beat-Sonic) exist for other Hondas (e.g. 2016–17 Accord) but none was found listed for the 2015 Fit, and they address lockout only, not touch.

## 8. The aux-battery power system — design as presented by Felix (NOT yet approved by Gustavo)

Gustavo's instruction: the industrial PD system is a general device power source (Pi + future loads), an aux battery is definitely in, and battery management is a first-class design element. Felix presented the following architecture on 2026-10-27; Gustavo has not yet ruled on the open questions in §9.

**Principle:** the factory electrical system sees exactly one added load — the aux charger. Added loads can never drain the starter battery.

**Charge management**
- DC-DC charger, alternator → aux battery, **20–30A class** (Fit has a small alternator and a small 151R-class starter battery; 50A truck-class chargers are inappropriate). Engine-run detection; starter battery has priority.
- Provision for **shore/home charging** (connector for a LiFePO4 mains charger), because the car parks for long stretches and drive time alone may not recover the aux battery.

**Protection (battery management proper)**
- **Hard buying filter: the LiFePO4 battery's BMS must have low-temperature charge cutoff** — LiFePO4 must not be charged below 0°C, and this is Chicago. Mitigations that stack: battery inside the cabin thermal envelope (warms while driving with heat on), insulation, or a heated battery model for cold-start charging.
- **System-level low-voltage disconnect per load tier**, separate from the cell BMS (the BMS is the last-resort airbag; loads must shed themselves before it ever trips).

**Load tiers (formalizes Gustavo's earlier two-tier concept)**
- Tier 0 — always on: ESP32-class sentinel, milliamp-class draw, shed last, never.
- Tier 1 — conditional on state of charge, shed in order: Raspberry Pi, 5G router, dashcam parking mode.
- Tier 2 — opportunistic: the high-power PD module(s); full power when the engine runs or SoC is high.

**Measurement**
- **Shunt-based SoC monitor** on the aux battery (e.g. SmartShunt-class), feeding the Pi. Voltage alone is near-useless on LiFePO4's flat discharge curve; shedding decisions and logs need real amp-hour counting. (Gustavo likes over-measuring — this is the one instrument that matters.)

**Sizing math (Felix's estimates, for orientation)**
- Tier-1-all-on parked load ≈ **25W** (Pi ~5–12W + router ~10–20W + dashcam ~3–6W, ranges overlap) → **≈600Wh/day**.
- 100Ah LiFePO4 ≈ 1.28kWh nominal, ~1.1kWh usable → **under 2 days** with everything on. Conclusion given to Gustavo: duty-cycling (Tier 1 scheduled/event-driven, sentinel wakes the Pi) is the design, not an optimization; battery capacity follows from his parked-runtime target.
- Phone charging is transient and mostly with occupants/engine: the 110W module at full load draws ~11A from the aux battery — an ordinary fused distribution circuit.

**Distribution**
- Hidden aux fuse/distribution block (marine-style fuse block with negative bus) fed from the aux battery; each load on its own fused circuit; PD module(s), Pi rail (via its own regulated converter), router, and dashcam each separately switchable by the sentinel/tier logic.

**Battery placement candidates (ranked by Felix; Gustavo has not chosen)**
1. **Spare tire well** — hidden, low and central, cabin stays completely clear, inside the thermal envelope (good for the winter-charging constraint). Costs: the spare/tools question, and a long cable run to the dash (size for it — ~6 AWG class for the main run, fused at the battery).
2. **Under the front passenger seat** — shortest runs to console/dash (and the 110W module at 1.03 in tall fits this zone easily); height limits battery choice to slim formats; mounting must respect seat travel.
3. **Under/behind the rear Magic Seat** — last resort; spends the Fit's signature cargo flexibility.

**Safety non-negotiables (Felix's)**
- Main fuse within centimeters of the aux battery's positive terminal.
- Battery mechanically secured — 12–14kg becomes a projectile in a crash if it isn't.
- Grommets + loom on every cable passing through bodywork; no unfused taps; chassis-ground strategy decided deliberately (common negative bus preferred).

## 9. Open questions — waiting on Gustavo (asked 2026-10-27, unanswered)

1. **Parked runtime target** for Tier 1 (Pi/router/dashcam): ~24h, a weekend, or max-possible with aggressive duty-cycling? → This sizes the battery (50Ah vs 100Ah class).
2. **Is the spare tire negotiable?** Keep the donut and fit the battery around it, or trade it for a plug/repair kit and take the whole well? → This decides placement.
3. **Route selection for phone charging** (he leaned toward Route C / Coolgear split architecture but explicitly did NOT decide): Route A Anker-in-hidden-socket ($37.79 + socket/wiring) vs Route B Scanstrut flush ($74.99, caveat) vs Route C Coolgear split ($112.98 core). Note Route C is the only one that natively belongs to the aux-battery architecture.
4. **Module size if Route C:** 110W (phones + Pi comfortably) vs the 280W EPR model (adds laptop-class headroom, eval-product limits, ~26A draw at full load).
5. **Dashcam, 5G router, and roof-antenna reuse** are foreshadowed only — no research done yet on models, Fit roof-antenna wiring, or antenna band suitability for 5G. Do not start procurement on these until Gustavo reopens them.

## 10. Provenance and working files

- Research done by Felix on 2026-10-27 (chat "Hidden USB-C charger for Honda Fit"), via live product-page checks (Anker, Scanstrut, Coolgear, DigiKey) and web research (Honda owner's manual fuse tables, GitHub project wiki, FitFreak, CivicX, service-manual diagnostic descriptions). All prices/stock are **2026-10-27 snapshots — re-verify before acting**.
- Working files in `~/workspace/car-improvements/`: raw browser product-search results (`browser-product-results.json`, `browser-product-results-coolgear.json`) backing the product claims in §4–§5.
- Gustavo said on 2026-10-28: this kind of big project he prefers to run through other interfaces, a Faifo domain for real-life builds is coming soon, and he will talk to Felix again when he is more decided. **This document is the handoff he requested, containing his opinions, Felix's answers, and the findings.**
