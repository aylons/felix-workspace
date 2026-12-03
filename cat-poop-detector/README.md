# Cat-poop detector — prototype (read-only, NOT live)

Built 2026-11-27 for Gustavo's ask: "automate as far as you can… anything
that detects the poop so we can be alerted. I know we will not be 100% but
any alert will be helpful."

Status: **prototype scored and tested. No live alerting enabled, no Home
Assistant / Frigate config changed, no notification sent.** Activation needs
Gustavo's go — exact step at the bottom.

## How it works

Frigate has no "poop" class, so the detector does not look for poop as an
object. It watches the three floor spots where poop has actually landed and
flags a **small, dark, compact, persistent new blob** on the light wood
floor, comparing the live frame against a known-clean baseline:

1. Poll `living_room/latest.jpg` (live frame, always available) + the last
   20 min of Frigate events for that camera.
2. For each ROI, count pixels much darker than the baseline (≤ −35 gray).
   A poop is a tight cluster: **80–2,000 px, bbox ≤ 90×45 px, median gray
   ≤ 105 and ≥ 30 darker than the baseline patch**, under 5% of the ROI.
3. Gate out the known confusers instead of alerting on them:
   - any recent Frigate event (any label) overlapping the ROI → HOLD
     (a cat/person was just there — re-check next poll);
   - a change too big for a poop → HOLD (animal sitting there, stool/bag
     moved);
   - whole-frame lighting shift or 2+ ROIs changing at once → ABSTAIN
     (room rearranged — e.g. the Thanksgiving table — re-baseline).
4. A SUSPECT only becomes an ALERT on the **2nd consecutive** poll
   (state file), so a one-frame glitch never alerts.

## The three ROIs (full-frame normalized coords, `rois.json`)

| ROI | Coords [x0,y0,x1,y1] | Incident |
|---|---|---|
| `gate_post` | [0.00, 0.74, 0.16, 0.92] | Nov 23 overnight, by the stair-gate post under the piano (frame ~x0.09, y0.78) |
| `piano_pedals_right` | [0.09, 0.58, 0.26, 0.82] | **Nov 27, PROVISIONAL** — "a bit further than the stair-gate, right side of the piano pedals"; Gustavo was crouched ~(0.13, 0.60) cleaning it in the 12:11 frame. Needs his confirmation of the exact spot. |
| `front_door_purifier` | [0.54, 0.48, 0.69, 0.60] | Nov 23 evening, floor in front of the air purifier by the front door. Validated: Symba's 22:54:37 event box [0.637, 0.487, 0.059, 0.11] falls inside it. |

Anything outside these three spots is **not** detected. The shoe-cabinet
blind strip (where Symba went 22:53:47 Nov 23) is not visible to the camera
at all.

## What exists underneath (inventory, verified 2026-11-27)

- **Frigate 0.18** on saopaulo CT 101, healthy; API reachable from inside
  the CT at `http://127.0.0.1:5000/api` (auth on, but localhost curl works).
  Cameras: `living_room` (1920×1080), `kitchen_cam`, `laundry`.
- **Recording: motion mode only**, alerts/detections retained **7 days**
  (`record.retain.days: 7, mode: motion`). No continuous archive.
  Measured Nov 27: living_room segments per UTC hour — 00:00–03:00 dense
  (189–360/hr), 04:00–06:00 sparse (28–48/hr), **08:00–11:00 UTC
  (02:00–05:00 CST) almost nothing (0–4/hr)**. Retrospective segment
  review misses acts in quiet hours — the live `latest.jpg` poll is what
  makes this detector possible, not the recordings.
- **Snapshots enabled** (fixed Nov 23); cat-id tagger v2 live and tagging
  today (Ada tagged 12:11 CST Nov 27).
- **Labels/sub-labels are unreliable — never use them as the trigger.**
  Nov 23 evening pull: a person at the door tagged `dog / Hien-Anh`, a
  person tagged `dog: 93%` was Gustavo cleaning, Symba's 22:52 event was
  tagged `Ada`. The events gate therefore uses **any** event box
  overlapping an ROI, regardless of label.
- **Notification path already live:** felix-notify on bruno-home
  (systemd, T2 = phone + watch via HA `mobile_app`, bypass-DND "Felix
  Important"; ACK button needs an HA rest_command that still needs
  Gustavo's OK; CLI ack works). Proposed v1 alert is plain Muse chat
  (Tier 1), not felix-notify — see activation.
- This VM has Pillow 10.2 + numpy 1.26, ffmpeg. No OpenCV.

## Test results (all in `tests/`, run with `bash run_tests.sh` — 6/6 pass)

Evidence: the three saved Nov 23 evening frames
(`~/workspace/cat-poop-2026-11-23-evening/` — IR night crops, 1800×1000),
real Nov 23 evening Frigate events (13 events, 22:40–23:15), and the two
full frames Nov 26 09:59 (day) vs Nov 27 12:11 (day, Thanksgiving table in).

| Test | Input | Result |
|---|---|---|
| T1 positive | before 22:54:15 vs after 23:09, tight ROI | **SUSPECT**: 321 dark px (0.98% of ROI), largest cluster **288 px, 32×12 px box, median gray 74 vs 129 baseline**. Control ROI: 0 px. |
| T2 same frame | before vs itself | CLEAN, 0 px everywhere. |
| T3 cat in ROI | before vs Symba crouch 22:54:27 | **HOLD, no alert**: 4,708 dark px (14.4%), cluster 4,320 px — 15× the poop. The size gate is what saves this. |
| T4 events gate | same frame + real Nov 23 events, now=22:55 | `front_door_purifier` **HOLD** citing the 22:54:37 dog event (0.4 min old) + 3 older overlaps; `piano_pedals_right` HOLD (22:48 Symba box clips it); `gate_post` CLEAN. Overall CLEAN — no false suspect. |
| T5 room changed | Nov 26 day vs Nov 27 day (table appeared) | **ABSTAIN, all 3 ROIs HOLD, no alert**: gate_post 16% dark (piano stool moved in, cluster 7,936 px); piano_pedals_right 37% dark (Gustavo cleaning, cluster 27,184 px); front_door 9.1% dark (Tidy Cats bag/slippers shifted, cluster 512 px — inside the suspect size band, caught only by the >5% fraction gate). Global median shift only 8 — the per-ROI gates did the work, not the lighting gate. |
| T6 confirmation | T1 twice with state file | Run 1 WATCH (exit 0), run 2 **ALERT** (exit 1). |

Honest limits of the test: **n = 1 verified positive** (the Nov 23 evening
poop, IR night). Thresholds are fitted to it. Daytime detection is
**untested** — no verified daytime positive exists; sunlight/shadows are
the main daytime risk. The Nov 27 incident itself has no verified
before/after frame pair yet (main agent's investigation is still running);
when its frames land, re-run T1-style scoring on them and re-fit if needed.

## False positives to expect

- **Black cat sitting in an ROI (Ada).** The biggest one: Ada in IR is a
  dark blob the same shape family as a poop, only ~15× bigger. Mitigated
  by the size/fraction gates + the events gate. Residual risk: a cat
  half-out of the ROI, or a still cat that Frigate stops re-detecting
  (events age out after 20 min while the cat is still sitting there).
  The 2-consecutive rule does NOT help here — a sitting cat persists.
  Mitigation if it bites: require the blob to be present in a frame
  taken *after* the last event in the ROI has ended (i.e. cat left), not
  just 20 min after it started.
- **Moved objects at an ROI edge.** T5's bag edge (512 px) is the live
  example — caught by the 5% fraction gate this time, but a smaller shift
  could pass. The Tidy Cats bag and slippers live at the front-door ROI
  edge; the piano stool moves through the gate-post ROI and occludes the
  spot while it sits there.
- **Shadows / sun patches** (daytime, untested), Leo's toys left on the
  floor, a dark sock. All are "small dark compact blob" shaped. The
  persistence rule helps with shadows (they move with the sun); it does
  not help with a sock.
- **Baseline staleness.** Any furniture move (table, stool, bag) makes
  the baseline wrong until re-baselined; the detector answers ABSTAIN
  rather than crying poop, which is the safe failure — but it also means
  no detection until someone re-baselines.

## Alternatives evaluated (and why they lost)

- **Cat-event-only alerting: rejected as a trigger.** 81 living_room
  cat/dog events in 18 h (18:00 Nov 26–12:00 Nov 27), 76 of them tagged
  Ada — mostly one cat sitting still in one spot (18:00–19:35, same box
  every ~1 min) and a 01:03–01:39 active spell. Alerting on cat events
  would spam nightly. Events are a *gate* (suppress while an animal is
  in the ROI), not a trigger.
- **Dwell/crouch from event `path_data`:** boxes are ~0.1 of frame with
  no posture; a cat sleeping in a spot dwells longer than a pooping cat.
  Not discriminative. Not built.
- **Litter-box sensing** (load cell / door sensor / box camera): can only
  say "a cat did not use the box" by absence, needs per-cat ID plus a
  time window, still cannot say *where* it went, and needs new hardware.
  A possible complement later, not a substitute.
- **Eufy / Frigate+ cloud AI:** no poop class on either. Not viable.

## Activation — the exact step Gustavo needs to approve

Nothing below has been created. One approval turns the prototype into a
live watch:

> **Approve: a read-only poller cron on this VM, every 15 min,
> 06:30–21:30, plus a 07:00 morning catch-up for overnight hits.**
> Each run: fetch `living_room/latest.jpg` + last-20-min events from
> Frigate (read-only, via the existing tailnet SSH to saopaulo, exactly
> as `fetch_latest.sh` shows), score with `poop_check.py` against the
> stored clean baseline, keep state in `state.json`. On ALERT (exit 1)
> the cron reports to the main agent, which sends Gustavo **one Muse
> chat message (Tier 1) naming the ROI, first-seen time, and a cropped
> snapshot of the spot**. Overnight hits are held and delivered at 07:00,
> not at 03:00. On ABSTAIN the run logs and stays silent; the baseline is
> refreshed at 06:30 only if that check is all-CLEAN, otherwise it is
> kept and flagged "baseline stale" for Felix to re-baseline after
> Gustavo confirms the floor is clean.

What that approval does **not** cover (separate decisions): felix-notify
T2 phone/watch push for poop alerts (v1 is chat-only); the HA ACK-button
rest_command (already pending Gustavo's OK for other alerts); any Frigate
or HA config change (none is needed); camera repositioning (open since
Nov 23 — re-aiming the living-room camera would put the piano spots
out of the frame edge and cut occlusion; still awaiting his vetoes).

Build note (orchestration doctrine): the scorer above is a small
prototype, hand-written here. The production wrapper — SSH fetch, cron,
baseline refresh, state handling, snapshot cropping — is a VPS-side
service and should be built by a VPS coding agent (agy/opencode under
user aylons on bruno-home) from this spec, not hand-built here; Felix
verifies acceptance live. Estimated: one short spec + one build pass.

## Decisions needed from Gustavo (besides activation)

1. Activate the cron as above? And: overnight hits at 07:00, or immediate
   chat (they would sit unread until morning anyway)?
2. Confirm the exact Nov 27 spot so `piano_pedals_right` stops being
   provisional (floor where he was crouched at 12:11, or further toward
   the bench/stairs?).
3. First-week tuning: alerts go live from day one as he asked, and Felix
   reviews the log of WATCH/HOLD/ABSTAIN runs after a week and reports
   the real false-positive rate with a threshold tune if needed.

## Files

- `poop_check.py` — the scorer (Pillow + numpy, no network, no writes
  except the optional `--state` file; exit 0 clean/watch, 1 alert,
  2 abstain, 3 error).
- `rois.json` — ROI definitions (full-frame + crop-test sets).
- `fetch_latest.sh` — reference fetch fragment for the deployment wrapper.
- `run_tests.sh` + `tests/` — test battery and outputs (incl. the real
  Nov 23 evening events dump used by T4).

## Status 2026-11-27 ~14:05 CST (Gustavo)
- ROIs frozen as-is: do NOT refine the current boxes. The table and toy box inside
  boxes 2/3 move around anyway (Gustavo's words), and he is preparing to move the
  living_room camera to over the door, which changes the angle entirely.
- After the camera move: re-draw the ROI overlay on a fresh frame from the new angle,
  re-verify all three spots with Gustavo (piano_pedals_right still unconfirmed),
  refresh the clean baseline, then re-run the 6 tests before any activation.
