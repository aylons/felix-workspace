# Fit Unified Spec — Reconciliation & Spec-Check (Felix, 2026-10-29)

Source spec: `unified-spec-2026-10-29.md` (received from Gustavo 2026-10-29)
Prior state: `handoff-car-power-system-2026-10-28.md`

## What the spec settles (was open in the handoff §9)

1. **Spare tire: KEEPS the donut.** Placement is decided — flipped face-down in the well, battery in the donut's internal cavity + corner voids. Under-seat is ruled out for the battery (fuel-tank hump, 2.25–3.0" only) and reserved for flat modules.
2. **Phone charging: Route C is decided.** Coolgear CG-PD110C2 (110W, 65+45W), flush console pass-through ports, retractable reels. Not the 280W EPR model — laptop-class headroom dropped.
3. **Battery class: 30Ah–50Ah mini LiFePO4** (384–640Wh nominal) — i.e. NOT the 100Ah class. Combined with the Tier-0 sentinel duty-cycling the Pi/router, this implicitly answers the parked-runtime question: runtime comes from duty-cycling, not capacity. All-on Tier-1 (~25W) would still drain 50Ah in ~a day — the spec's architecture accepts that by design.
4. **Router: LTE Cat-4/Cat-6 (GL.iNet class), not 5G** — supersedes the "5G router" foreshadow from 2026-10-27. Consistent with the 200–550 MB/mo telemetry budget. Shark-fin stays untouched (also supersedes the earlier "reuse the roof antenna" idea) — MIMO blades at the rear bumper / A-pillar instead.
5. **Shore power is in:** 5–10A LiFePO4 smart charger, magnetic breakaway or SB50 bumper port.
6. **Winter charging is solved in architecture, not just a BMS filter:** heater pad (15–30W) pre-warms to +5°C on cell thermistors before the DC-DC enable line flips. Low-temp BMS cutoff remains the backstop.
7. **Touch question is closed:** no factory touch integration. Voice + steering-wheel gateway is the control plane, as accepted in the handoff §7.
8. **CAN gateway and power sentinel are one ESP32-S3 board** (TWAI + MCP2515 = the two independent buses the interceptor topology needs), not two devices.

## Spec-check — issues to resolve before any BOM is frozen

### A. Port-count accounting on the Coolgear 110W (real conflict)
The CG-PD110C2 has exactly **two** outputs (65W + 45W). The spec feeds three endpoint groups from it:
- flush dual USB-C console ports (via the panel pass-through),
- retractable reels in the console tray,
- a dedicated rear-seat USB-C outlet on its own 14 AWG circuit.

The flush ports and the reels can be the same two endpoints (reel cable terminates at/through the flush port). The rear outlet cannot be a third output of the same module. Either: (1) rear outlet is a second, smaller PD module on that 14 AWG run, or (2) rear shares the 45W port via the pass-through and the "dedicated circuit" is just its feed wiring. Needs a ruling — it changes the BOM.

### B. Battery fit in the donut cavity is the tightest number in the spec
Cavity ≈ Ø13" × 4.5–5" deep. A pack must fit *inside a circle* and under ~4.5" thick lying flat, terminals and heater pad + insulation included. Most retail "mini" 50Ah packs are ~6–7" on their smallest axis — on their side they exceed the depth. Realistic expectation: **~30Ah fits, 50Ah likely requires a flat/custom pack format**, not a standard mini brick. Verify any candidate pack's three dimensions against Ø13" × 4.5" (with pad + insulation allowance) before shortlisting. Do not trust "mini" marketing.

### C. Heater power path (chicken-and-egg detail)
The spec says the ESP32 "dumps alternator power into the heating pad first, then flips the DC-DC enable." The heater therefore cannot be fed from the aux bus through the DC-DC charger — it needs its own engine-run-interlocked circuit from the vehicle/starter side, fused, so a parked car can never drain the starter battery into the pad. The sentinel itself can stay on the aux battery (discharge to −20°C is fine). Worth drawing explicitly in the power diagram.

### D. Permanent Park/0-speed spoof vs. reverse camera (carried over from handoff §6, still unaddressed)
The spec makes the HDMI spoof permanent for the head unit. If the head unit uses the B-CAN gear frame (12F85150) to trigger the reverse-camera display, permanent "Park" will kill auto reverse-cam. Same family of questions for speed-sensitive volume and the head unit's trip/fuel data. Clean mitigation, if testing confirms the conflict: selective spoof — pass Reverse through untouched, spoof only when HDMI is the active source. Bench-test item #1 for the interceptor, before it's built for permanent install. Also: the interceptor should fail-safe to pass-through if the ESP32 dies mid-drive.

### E. A-pillar antenna placement vs. curtain airbag
GK Fit has curtain airbags deploying along the A-pillar/roof rail. An adhesive MIMO blade *inside A-pillar trim* sits on a deployment path. Prefer the rear bumper cover (watch detuning from the metal bumper beam behind the plastic — keep the blade off the beam and test RSSI/throughput) or rear quarter glass / D-pillar area. 

### F. GPS source is missing from the spec
Pothole logging and ETA geofencing both need GPS coordinates, but no receiver appears anywhere: the Pi, the Coral, and a Cat-4/6 modem don't guarantee one (some GL.iNet modems expose GPS, many don't). Add an explicit GPS source (USB u-blox on the Pi is the obvious fit) to the BOM.

### G. Smaller notes
- **Fuse #36 as ACC sense:** fine — but note #36 is also the dead socket being replaced. If the flush ports are aux-fed, #36 becomes sense-only (mA draw), which is clean. Keep it that way; don't re-load #36.
- **Orion-Tr Smart fit:** the 12/12-18 model is exactly the 15–20A class specified, and its remote on/off terminal can serve as the ESP32's charger-enable line — the spec's "enable line" maps to a real pin. Its built-in engine-detection should be disabled/informed by the ACC sense, per the spec's ELD reasoning.
- **MagCode vs SB50 for shore power:** at 5–10A either works electrically. MagCode is flush and breakaway but not weather-sealed; on an exterior bumper in Chicago salt/winter, SB50 (bulkier, better sealed with a boot) ages better. If the port can live somewhere sheltered, MagCode's breakaway wins on the "forgot to unplug" failure mode.
- **Under-seat stack height:** Pi 5 + M.2 HAT+ (Coral) stack can exceed the 1.5" flat-module budget, and under-seat clearance is dynamic (seat travel). Measure at full fore/aft travel; the Coral may need to live as the USB variant on a short lead instead of the HAT stack.
- **Headrest exciters:** DAEX25 (~10W class) on a MAX98357A (3W) is underpowered on paper but the load is near-field inside headrest foam — plausibly deliberate and fine for chimes/prompts, not for music. Headrests carry no airbag on the GK (seatback does), but the exciter wiring must cross the seatback/headrest posts without chafing or affecting head-restraint function.
- **OBD/F-CAN dropped:** the unified spec gets speed + brake from B-CAN and drops the earlier OBD-logging idea. Fine as a scope cut — just noting it's a cut, not an oversight in this review.

## Bottom line
The spec resolves every open question the handoff was parked on. Three things genuinely need Gustavo's input or a bench check before a BOM freeze: **(A)** rear-outlet port accounting, **(B)** whether 50Ah survives the cavity measurement or the design accepts 30Ah / a flat custom pack, **(D)** reverse-camera behaviour under permanent spoof. Nothing here authorizes a purchase.
