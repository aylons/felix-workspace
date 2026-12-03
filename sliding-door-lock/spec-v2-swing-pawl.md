# Kitchen slider — automated lock, spec v2 (swing pawl at meeting stile)
Date: 2026-11-21. Status: concept validated from photos, awaiting 3 measurements to freeze geometry.

## Door (from Gustavo's photos, 2026-11-21)
- Pella white vinyl sliding patio door, kitchen to yard.
- Moving panel on the interior track, handle/jamb on the right (inside view), slides LEFT to open.
- Fixed panel on the exterior track, left side.
- Handle: Pella D-pull with integrated latch lever in the middle of the pull.
  No separate thumb-turn — motorizing the existing latch is a dead end.
- Existing wireless contact sensor at top center (meeting stile) — proves closed in HA,
  but is not used as the safety interlock (wired switch still required).
- Photo 1 (top of meeting stile, door closed): moving stile overlaps the fixed panel;
  there is a pocket behind (exterior side of) the moving stile, in the fixed panel's plane.
  Two factory holes on the stile end face — do not use.

## Gustavo's concept (adopted)
- A swinging blocker at the back of the moving panel at the meeting stile, fully closed.
- Everything custom is on the fixed side (fixed panel / head jamb / frame) —
  zero work on, and zero wiring to, the moving panel.
- Load direction (panel sliding open, horizontal) is orthogonal to the unlock
  motion (pawl rotating up/out) — so panel pressure does not bind the unlock,
  and the trapping problem is largely solved by geometry, not by electronics.
  Relieve any residual friction by pushing the panel closed a mm before rotating.

## Refined design
- Location: top of the meeting stile, in the head-jamb channel. High = Leo-proof, hidden.
- Pawl: flat steel bar, ~6-8 mm thick (must fit the inter-panel pocket — measure),
  rotating ~90 deg in the vertical plane parallel to the glass:
  down = in the sliding path of the moving panel's top corner; up = stowed in head channel.
- Load path: panel force goes pawl -> fixed STOP BLOCK screwed to the head jamb (steel, strong).
  The motor/servo only *positions* the pawl; it never bears the sliding load.
- Anisotropic release (Gustavo's "purposefully weak mount", engineered):
  strong in the sliding direction (pawl against stop block, pivot pin in double shear),
  weak in the manual-release direction only — a spring/magnetic detent holds the pawl
  in the stop; a pull tab toward the room snaps it past the detent and lets it swing clear
  by hand if the motor is dead. Do NOT weaken the bracket in the load direction.
- Manual lever: small tab protruding just below the head jamb at the meeting stile,
  reachable by an adult standing inside, even with electronics dead.
- Actuator: rotary now, not linear.
  Prototype: high-torque metal-gear servo (20-25 kg.cm class), ESPHome PWM.
  Final candidate: small worm DC gearmotor + crank + 2 limit microswitches
  (worm = self-locking; load is on the stop block anyway).
- Controller/power: unchanged from v1 — ESP32-C3 / ESPHome, local interlocks on-device,
  fused tap off the nearby LED supply (voltage + always-on vs switched still to confirm),
  DRV driver only if gearmotor route is chosen.
- Interlocks (on-device): engage only if wired closed-switch at the meeting stile is true;
  drive timeout + fault if end position not reached; inside hardwired button = retract.

## Measurements needed — definitions AS DRAWN in the diagrams (2026-11-22)
Diagrams: diagram-plan.png (plan view), diagram-front.png (front view), diagram-photo.png (annotated photo).
Same colours/names in all three. Axes: X = sliding direction, Y = thickness (kitchen<->yard), Z = up.
- M1 (plan, green, at the pocket): pocket depth = Y gap between the two panels at the top of the
  meeting stile — front face of fixed panel to back face of moving panel. Sets max hook thickness.
- M2 (plan, green, at moving panel): moving stile thickness, Y, kitchen face to yard face.
- M3 (plan, green, top): stile overlap when closed, X — the X range where the two stiles coexist:
  fixed stile's opening-side edge to moving stile's jamb-side edge.
- M4 (front, green, at head jamb): clearance above the top rail inside the head channel, Z —
  top of the moving panel's top rail to the roof of the channel above it. Sets motor/hook stow height.
- M5 (front, green, right): top rail height, Z — top of panel down to where the glass starts.
Plus: P1 = photo of the LED power-supply label (voltage / watts / switched or always-on).
P2 = photo looking up into the head channel at the meeting point with the door open ~15 cm.

## Prototype order
1. Printed/manual flip pawl clamped at the top meeting stile — prove blocking + hand release.
2. Servo drive on the bench prototype; test jam fault and detent release under load.
3. Only then drill: stop block + pivot into the head jamb (fixed side only).
