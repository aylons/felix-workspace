# T5 — SKIPPED: baseline input lost

`run_tests.sh` T5 compares the Nov 26 09:59 full frame (`/tmp/lr-day-full.jpg`,
baseline) against the Nov 27 12:11 frame
(`~/workspace/cat-poop-2026-11-27/living_latest_1215.jpg`, current).

The baseline file lived only in `/tmp` and is gone (checked 2026-11-29:
`/tmp` holds nothing from the Nov 27 session, and no copy exists anywhere
in `~/workspace` — the Nov 27 folder keeps only the 12:11 current frame,
four cat snapshots and five segment clips). It cannot be re-fetched:
`living_room/latest.jpg` is live-only, and the Nov 26 09:59 moment is past.

## What this means for the suite

- T5 is NOT re-run. `run_tests.sh` skips it with a clear SKIP line instead
  of evaluating the stale `tests/t5-day-vs-day.json` (Nov 27 output) as if
  it were fresh. That stale file is kept as the Nov 27 record, not as a
  current result.
- T5's expectation is UNCHANGED (ABSTAIN/HOLDs, never SUSPECT — see
  README test table). Only its re-runnability is lost.
- No other test is affected: T1–T4 and T6 use files that survive in
  `~/workspace/cat-poop-2026-11-23-evening/` and `tests/
  events-20261123-evening.json` (the `/tmp/ev-20261123-evening.json`
  source is also gone, but the copy in `tests/` is intact, so T4 runs).

## Lesson (same class as the T7 overlay finding)

Test inputs that live only in `/tmp` die with the VM/session. The Nov 28
cases (T7–T10) deliberately use inputs that live in `~/workspace/`
(`cat-poop-2026-11-28/snaps|frames`, `tests/events-20261128-*.json`) so
this cannot recur for them. If T5 is ever wanted back, its baseline would
have to be rebuilt from a different clean day frame — a NEW test, not a
restoration of this one.
