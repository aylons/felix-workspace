# T7 — Crouch-signal spec (PROPOSED second trigger, NOT implemented)

Status: spec + test case only. `poop_check.py` has NO crouch/dwell signal;
it only scores frame-diff blobs. Nothing here changes the scorer, and no
live alerting is implied. See `t7-case.json` for the test that pins the
current scorer's behaviour on the crouch frame.

## The evidence (Sat 2026-11-28, living_room, front_door_purifier ROI)

Symba's visit to the front-door spot, from
`~/workspace/cat-poop-2026-11-28/investigation-2026-11-28.md` (all boxes
snapshot-verified as the WHITE cat; Frigate sub-labels ignored):

| Time (CST) | Event | Box [x,y,w,h] | What the frame shows |
|---|---|---|---|
| 15:40:44 | 1795902044.925472-76vq3l, cat/Symba | [0.589, 0.477, 0.083, 0.071] | walking across the door floor, sniffing |
| 15:41:24 | 1795902084.340113-7ojjvz, cat/Symba | [0.676, 0.526, 0.027, 0.072] | sitting at the ROI's right edge, facing camera |
| 15:41:56 | 1795902116.92853-f4r03s, cat/Symba | [0.625, 0.518, 0.070, 0.081] | **head-down crouch at the sofa-arm corner**, then walks away |
| 15:42:01 | 1795902121.744039-xmrxvr, dog/Symba | [0.438, 0.644, 0.103, 0.144] | leaving toward the piano floor |

Visit span in the ROI: 15:40:44 → ~15:42:00, about 75 s. Clip:
`~/workspace/cat-poop-2026-11-28/segs/154156-event-clip.mp4` (6 s, crouch);
clean clip frame: `frames/154156_f004.jpg` (15:41:53, no Frigate overlay).

The deposit itself was NEVER visible: the crouch spot is occluded by the
sofa arm from this camera angle in every frame, and the open ROI floor
looks clean afterwards (15:44:56, 15:52:05, 17:39:28, 18:00:27). Gustavo
found the poop there on return at 18:08. The crouch is therefore the ONLY
camera evidence for this deposit — a blob-only detector cannot catch it,
then or now. (Same blind-spot limit as the Nov 23/27 cases; only the
planned camera move over the door fixes the occlusion.)

## What the current scorer does on the crouch frame (measured, not assumed)

Baseline 15:38:39 snapshot (Symba at the piano, ROI empty) vs current
clip frame 154156_f004 (crouch, overlay-free) — run 2026-11-29, see
`t7-case.json` for the numbers:

- `front_door_purifier`: CLEAN — 61 dark px, largest cluster 16 px.
  The crouching white cat is BRIGHTER than the floor, so frame-diff sees
  almost no dark change. A crouch is not poop-shaped to the blob scorer,
  in either direction.
- `piano_pedals_right`: HOLD — 4,894 dark px. This is the white cat
  LEAVING the piano between the two frames: where bright fur was, the
  dark piano/floor is revealed, i.e. a dark change caused by a bright
  object departing. Same phenomenon, smaller, in T10's baseline.
- Overall: CLEAN, exit 0. No SUSPECT anywhere.

Contrast — the naive snapshot-vs-snapshot version of this test (baseline
15:38:39 snapshot vs current 15:41:56 event snapshot) returns overall
WATCH with `front_door_purifier` SUSPECT (192-px cluster). That cluster
is the Frigate overlay itself: the orange "cat: 80% 11658" label bar and
box outline drawn on the snapshot (verified by annotating the ROI diff —
the dark pixels are the overlay text/box edges, not the cat or the floor).
**Lesson, recorded here so it is not re-learned: event snapshots must
never be scorer inputs.** The live poller uses `latest.jpg`, which has no
overlay; tests must use overlay-free frames (recording clips / extracted
clip frames). T7–T10 all use clip frames or snapshots whose overlay lies
outside the ROI under test — see each case file.

## Proposed second trigger (for the v2 build, not this prototype)

Trigger on the EVENT STREAM, not on frames:

1. A cat-sized event box enters an ROI (any label; labels are unreliable).
2. The cat STAYS in/around that ROI for a dwell of >= 30 s (first ROI
   entry to last ROI event; Nov 28 measured ~75 s; Nov 23 evening
   22:52 → 22:54:37 is ~2.5 min of ROI presence before the crouch frame).
3. The cat LEAVES (no ROI event for >= 5 min, or a later event shows it
   elsewhere).
4. On departure, run the blob check on the next clean frame. WATCH only
   if the blob check SUSPECTs; ALERT only on the 2nd consecutive SUSPECT,
   same as today.

What it would have done on Nov 28: at ~15:47 it would have raised at most
a WATCH ("Symba crouched at the front door 15:41, check the corner") —
the post-departure blob check sees clean open floor, because the deposit
is behind the sofa arm. So even this trigger does NOT produce a confirmed
poop alert for Nov 28; it produces a check-the-corner prompt. That is the
honest ceiling until the camera moves.

## Open design questions (do not guess — decide at build time)

- Dwell threshold: 30 s is a starting guess from n=2 visits. A cat
  SLEEPING in an ROI dwells far longer than a pooping cat (README:
  "a cat sleeping in a spot dwells longer than a pooping cat"), so dwell
  alone must never alert — it only arms the post-departure blob check.
- Posture proxy: event boxes carry no posture. Candidate proxies to test
  against the Nov 23 + Nov 28 clips: box height shrinking / bottom edge
  dropping toward the floor during the dwell; box narrowing (sitting at
  the ROI edge, 15:41:24 box is 0.027 wide). None is validated yet.
- Transit vs dwell: T10 is the negative control — one ROI event, no
  dwell, no deposit. Any trigger must stay silent on it.
- Cat identity: the trigger should name the cat from cat-id v2.1 when it
  is confident, else say "a cat". Nov 28's ROI visit was Symba; the
  tagger got the 15:41:56 event right (median 120) but mis-tagged three
  events in the same visit as Ada — identity in the trigger is only as
  good as the tagger.

## Acceptance for the v2 build

- Replays Nov 23 evening + Nov 28 afternoon event streams and produces:
  WATCH-or-better on both deposit visits (22:54 Nov 23, 15:41 Nov 28),
  silence on T10 transit, silence on the Nov 27 overnight Ada-only
  visit to the piano ROI (no deposit there that night — control).
- No change to the blob thresholds in `poop_check.py` as part of this
  trigger; the blob check is reused as-is.
