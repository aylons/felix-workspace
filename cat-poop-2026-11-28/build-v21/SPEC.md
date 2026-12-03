# Build: cat-id v2.1 — brightest-region cat ID + visit smoothing + person-routing fix

You are working in `/home/aylons/work-cat-id-v21/` on bruno-home, as user aylons.
This is a BUILD task (write code + verify offline). It is NOT a deploy task.

## Hard constraints (do not violate)

- **No live changes of any kind.** Do NOT touch the running cat-id container on
  saopaulo CT 101, do NOT restart it, do NOT POST sub-labels to Frigate, do NOT
  modify Home Assistant or Frigate config, do NOT write to /data on CT 101.
- You MAY read from saopaulo CT 101 over the tailnet (Frigate API, container
  files) if reachable — read-only. If you cannot reach it, work from the
  packaged data in this directory and say so in your report. Never invent
  reachability.
- Work only inside this work directory. All outputs land here.
- Never overwrite an existing Frigate sub-label in any script you write —
  the correction pass below only GENERATES a corrections file and a dry-run
  script; it must not execute live.

## Context

Frigate's detector outputs only class labels (cat/dog/person) and mixes them up
indoors. cat-id v2 (source: `cat_id_v2.py` in this dir, live on saopaulo CT 101)
tags each event with the actual cat/person by measuring luminance of the inner
60% of the event box: per-camera median bands (living_room Ada <=50,
Symba >=70). It logs every measurement to features.jsonl.

On 2026-11-28 it scored 12 right / 1 ambiguous / 5 wrong on 18
snapshot-verified events (see `training-labels-2026-11-28.json`). All 5 wrong
are one failure mode: when the cat is small inside a loose box, the inner-crop
median measures the BACKGROUND, not the cat. Symba (white) under the black
piano measured median 3/45/49 and was tagged Ada; Hien Anh bending to wipe a
floor measured median 35/39 and was tagged Ada. No current feature separates
these: Symba-under-piano (median 3, frac_dark 0.84, frac_bright 0.002) is
numerically identical to Ada (median 12, frac_dark 0.87, frac_bright 0.0).

## Inputs in this directory

- `cat_id_v2.py` — live v2 source (341 lines). Your starting point.
- `training_labels_nov23.json` — 19 visually verified labels from 2026-11-23.
- `training-labels-2026-11-28.json` — 18 visually verified labels from
  2026-11-28, each with the tagger's decision, correctness, and v2 features.
  Also contains the poop-detector cases T7–T10 (NOT your scope — another
  builder handles those; do not touch them).
- `features.jsonl` — all logged v2 measurements (7,297 lines).
- `frigate-1128-living.json` — raw Frigate living_room events 2026-11-28
  (boxes + times for the labelled events).
- `snaps/*.jpg` — full-frame (1920x1080) Frigate snapshots for the Nov 28
  labelled events, including 4 re-pulled under-piano cases.
- `training-pack-2026-11-28.md` — full diagnosis (read it first).

## Tasks

### 1. Brightest-region feature + re-fit

Add a brightest-region measurement to the scorer and test whether it separates
the failures:

- Candidate A: p90 (90th percentile) luminance of the inner crop.
- Candidate B: brightest-tile median — split the box into a 3x3 grid, take the
  tile with the highest median luminance.
- Hypothesis: Symba-under-piano still has a white patch inside a dark box, so
  p90 / brightest-tile stays high (~120+); Ada fills her box with black fur,
  so it stays low (~30-60). VERIFY this on the labelled sets using the packaged
  snapshots (compute the new features for every labelled event from its
  snapshot + box). If neither candidate separates, report that honestly and do
  NOT ship a re-fit — say what would be needed instead.
- If a candidate separates: re-fit the cat classifier (new feature primary,
  median secondary) and report the new bands/thresholds with the per-event
  evidence. Keep per-camera bands where the data supports them; say where
  the data is too thin (laundry has no labelled samples — leave it alone).

### 2. Visit-level smoothing

Group events <60 s apart with overlapping boxes into one visit; assign one
identity per visit (majority vote of confident tags; confident tags propagate
to ambiguous neighbours in the same visit). The 2026-11-28 15:38-15:40 visit
got Symba / ambiguous / Ada / Ada for ONE cat in 90 seconds — smoothing must
fix that. Implement it as a post-processing step that works on the event
stream (stateful, but must not change already-written sub-labels). Verify on
the labelled visits.

### 3. Person-kind routing

Investigate why event 1795902790.35721-5ru6yd (Frigate label "person",
box 0.131x0.237) was routed kind=cat and tagged Ada. Read `is_person_shape`
(box_h_frac >= 0.34, or >= 0.26 with width >= 0.10) and the surrounding logic.
Propose and implement the smallest fix that keeps cats labelled "person" on
the cat path (Frigate does label cats "person" often) while routing a bending
person to the person path — or, if no safe rule exists, make such events stay
untagged rather than defaulting to a cat tag. Verify against ALL labelled
person events (Nov 23 + Nov 28); no new person false-tags allowed.

### 4. Correction pass (generate only — DO NOT run live)

Produce `corrections.json`: the 5 wrong Frigate sub-labels from Nov 28 with
event id, current (wrong) sub-label, verified correct value, and evidence
(snapshot file). Plus a `correct_labels.py` dry-run script that, when a human
later approves and runs it, POSTs the corrections one by one with verification
reads. The script itself must refuse to run without an explicit
`--i-understand-this-rewrites-frigate-sub-labels` flag AND a second
confirmation env var; default behaviour is to print what it WOULD do.

### 5. Offline acceptance (required before anyone deploys)

Write `ACCEPTANCE.md` plus a runnable `offline_score.py` that:

- Replays the new scorer + smoothing over the COMBINED labelled set
  (Nov 23 19 labels + Nov 28 18 labels) using packaged snapshots/features
  (no live Frigate calls needed; if you use live calls, mark those results
  as live-verified vs offline).
- Prints a per-event table: event, true who, v2 decision, v2.1 decision,
  right/wrong.
- Reports: total right/wrong/ambiguous for v2 vs v2.1, false-Ada rate on
  Symba events specifically, and any Nov 23 regression.
- SHIP CRITERIA (decide honestly, do not fudge): v2.1 wrong <= 1 on the
  combined set AND no Nov 23 regression AND no new person false-tags.
  State PASS or FAIL plainly. If FAIL, say what is still missing.

## Deliverables (all in this work directory)

1. `cat_id_v2.1.py` — full new source, self-contained, same CLI/env interface
   as v2 (same env vars, same /data paths, --once flag, DRY_RUN support).
   Keep the module docstring honest about what changed and what is still
   unproven.
2. `offline_score.py` — the acceptance scorer from task 5.
3. `ACCEPTANCE.md` — per-event table, v2 vs v2.1, PASS/FAIL per the criteria.
4. `corrections.json` + `correct_labels.py` — task 4 (generate only).
5. `CHANGES.md` — short list of what changed vs v2 and why, with file/line
   references, plus anything you deliberately did NOT change and why.

Do not deploy, do not restart any container, do not contact Gustavo. Felix
reviews your output and carries the deploy decision to him.
