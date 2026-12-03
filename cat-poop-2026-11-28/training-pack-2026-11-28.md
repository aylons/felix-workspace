# Training pack — Nov 28 front-door incident → cat-id v2.1 + poop-detector cases

Source incident: ~/workspace/cat-poop-2026-11-28/investigation-2026-11-28.md
(verdict Symba, 15:40–15:42 at the front-door ROI; Hiển Anh wiped the corner 15:53).
Labels: training-labels-2026-11-28.json in this folder (18 events, all snapshot-verified by Felix).

## 1. What Nov 28 proved about cat-id v2 (live on saopaulo CT 101, container cat-id)

Score on the 18 verified events: **12 right, 1 ambiguous, 5 wrong**.
All 5 wrong are the same failure mode, already seen Nov 23:

- Symba-under-piano reads as Ada: medians 45, 3, 49 (events …1940, …1967, …2032).
  Re-pulled snapshots prove the cat is white/brown — but the Frigate box is
  loose and mostly black piano, so the inner-60% crop median measures the
  piano, not the cat. Median 3 is literally the piano.
- Hiển Anh bending to wipe reads as Ada: medians 35, 39 (events …2784, …2790).
  Box 0.147×0.207 is cat-sized, so kind=cat; the second event's Frigate label
  was "person" and kind routing ignored it.
- Correct reads cluster where the cat fills its box in open floor
  (Symba medians 70–149, Ada median 12).

No single current feature separates the failures: Symba-under-piano
(median 3, frac_dark 0.84, frac_bright 0.002) is numerically identical to Ada
(median 12, frac_dark 0.87, frac_bright 0.0). The median band is at its limit
in daylight living_room. Also frac_bright (>160) is 0.0 for most daytime
Symba reads — the >160 threshold is too high for this room/light.

## 2. Proposed cat-id v2.1 (build spec for the VPS agent)

Work on a copy; verify offline against Nov 23 + Nov 28 labelled sets
(/data/training_labels.json + training-labels-2026-11-28.json, joined with
/data/features.jsonl) BEFORE redeploying. Never overwrite an existing
sub-label in production without the correction pass below.

1. **Brightest-region feature.** Add p90 (and/or brightest-tile median:
   split the box into a 3×3 grid, take the tile with the highest median).
   Hypothesis to verify on the labelled sets: Symba-under-piano has a white
   patch inside a dark box, so p90 stays high (~120+); Ada fills her box
   with black fur, so p90 stays low (~30–60). If p90 separates, use it as
   the primary cat signal with median as a secondary; if it doesn't, report
   that and do not ship a re-fit.
2. **Visit-level smoothing.** Group events <60 s apart with overlapping
   boxes into one visit; one identity per visit (majority vote of confident
   tags, confident tags propagate to ambiguous neighbours). The 15:38–15:40
   visit got Symba / ambiguous / Ada / Ada for one cat in 90 s — smoothing
   alone fixes that class of error with no new classifier.
3. **Person-kind routing.** Investigate why event …2790 (Frigate label
   "person") got kind=cat. Candidate fix: a Frigate "person" label with a
   tall-ish box should route to the person path even when the box is small;
   bending-person boxes need their own rule or stay untagged rather than
   defaulting to cat. Do not guess — read the v2 kind logic first.
4. **Correction pass.** Rewrite the 5 wrong Frigate sub-labels from this set
   (Symba ×3, Hiển Anh ×2) to the verified values, since the tagger never
   overwrites existing sub-labels. Log the corrections.
5. **Acceptance (offline, before any redeploy):** re-score the full labelled
   set (Nov 23 + Nov 28, both cameras where labelled) with the new code;
   report per-event right/wrong vs v2, and the false-Ada rate on Symba
   events specifically. Ship only if wrong ≤1 on the combined set and no
   Nov 23 regression.

## 3. Poop detector — new test cases (prototype, still NOT live)

Add to ~/workspace/cat-poop-detector/tests/ (see training-labels JSON,
"poop_detector_cases"):

- T7 crouch-signal (positive signal, not a blob): Symba 15:41:56 head-down
  crouch at the ROI edge, clip segs/154156-event-clip.mp4. Design work:
  spec a second trigger — cat in ROI + head-down dwell, then blob-check
  after departure — as the only way to catch occluded-corner deposits.
  This is a spec + test case, not a live alert.
- T8 shadow negative: sofa-arm-edge dark blob at 15:44/15:52, moves with
  light — must stay CLEAN.
- T9 person-wipe negative: Hiển Anh wiping the ROI corner 15:53 — person
  activity in an ROI must never read as cat/poop.
- T10 transit negative: Symba walking across the ROI 15:40:44, no crouch,
  no deposit — cat-in-ROI alone must not alert.

Then re-run the existing 6 tests (T1–T6) to confirm no regression.
No live arming, no cron, no HA/Frigate change in this build.

## 4. What training cannot fix

The deposit corner is occluded by the sofa arm from the living_room camera
in every frame. No threshold or feature fixes that — only Gustavo's planned
camera move over the door can. The crouch signal (T7) is the workaround
until the move; after the move, re-draw ROIs, refresh the baseline, and
re-run T1–T10 before any activation.
