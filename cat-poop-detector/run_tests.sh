#!/bin/bash
# Test battery for poop_check.py. All read-only; writes only tests/*.json.
# Expected outcomes are in README.md. Exit 0 if every expectation holds.
cd "$(dirname "$0")" || exit 3
EV=~/workspace/cat-poop-2026-11-23-evening
pass=0; fail=0
check() { # check <name> <expected-overall> <json-file>
  got=$(python3 -c "import json;print(json.load(open('$2'))['overall'])")
  if [ "$got" = "$1" ]; then echo "PASS $3: $got"; pass=$((pass+1));
  else echo "FAIL $3: got $got, want $1"; fail=$((fail+1)); fi
}
P=python3
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/03-after-2309-poop-visible.jpg \
  --roi-set crop_test_1800x1000 > tests/t1-after.json; echo "T1 exit=$?"
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/01-before-225415-clean.jpg \
  --roi-set crop_test_1800x1000 > tests/t2-same.json; echo "T2 exit=$?"
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/02-symba-crouch-225427.jpg \
  --roi-set crop_test_1800x1000 > tests/t3-crouch.json; echo "T3 exit=$?"
# T4: events gate in isolation — same frame (no diff), full-frame ROIs,
# now = 22:55 Nov 23, real Nov 23 evening events. The 22:54:37 dog event
# (box x0.637 y0.487) overlaps front_door_purifier and must HOLD it.
NOW4=$(TZ=America/Chicago date -d '2026-11-23 22:55:00' +%s)
cp /tmp/ev-20261123-evening.json tests/events-20261123-evening.json 2>/dev/null || true
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/01-before-225415-clean.jpg \
  --roi-set full_frame --events tests/events-20261123-evening.json \
  --now-ts "$NOW4" > tests/t4-events-gate.json; echo "T4 exit=$?"
# T5: full-frame day-vs-day (Nov 26 09:59 vs Nov 27 12:11). Room changed
# (Thanksgiving table appeared, Gustavo cleaning by the piano). Honest
# expectation: NOT a poop alert — HOLDs/ABSTAIN, never SUSPECT.
# 2026-11-29: the baseline /tmp/lr-day-full.jpg is LOST (lived only in
# /tmp; no copy in ~/workspace — see tests/t5-MISSING.md). Do NOT evaluate
# the stale tests/t5-day-vs-day.json as if it were fresh: skip instead.
T5_RAN=0
if [ -f /tmp/lr-day-full.jpg ]; then
  T5_RAN=1
  $P poop_check.py --baseline /tmp/lr-day-full.jpg \
    --current ~/workspace/cat-poop-2026-11-27/living_latest_1215.jpg \
    --roi-set full_frame > tests/t5-day-vs-day.json; echo "T5 exit=$?"
else
  echo "SKIP T5: baseline /tmp/lr-day-full.jpg missing — see tests/t5-MISSING.md"
fi
# T6: two-consecutive confirmation — same SUSPECT twice => WATCH then ALERT.
rm -f tests/state-demo.json
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/03-after-2309-poop-visible.jpg \
  --roi-set crop_test_1800x1000 --state tests/state-demo.json \
  > tests/t6-run1.json; echo "T6 run1 exit=$?"
$P poop_check.py --baseline $EV/01-before-225415-clean.jpg \
  --current $EV/03-after-2309-poop-visible.jpg \
  --roi-set crop_test_1800x1000 --state tests/state-demo.json \
  > tests/t6-run2.json; echo "T6 run2 exit=$?"
# T7–T10: Nov 28 daytime, living_room, front_door_purifier ROI.
# Case files: tests/t7-case.json … t10-case.json (+ t7 SPEC).
# T7 uses an OVERLAY-FREE clip frame as current (event snapshots carry
# drawn boxes that fake a SUSPECT — see t7-crouch-signal-SPEC.md).
N28=~/workspace/cat-poop-2026-11-28
NOW9=$(TZ=America/Chicago date -d '2026-11-28 15:54:00' +%s)
NOW10=$(TZ=America/Chicago date -d '2026-11-28 15:41:00' +%s)
$P poop_check.py --baseline $N28/snaps/1795901919.724621-tjj6aj.jpg \
  --current $N28/frames/154156_f004.jpg \
  --roi-set full_frame > tests/t7-crouch.json; echo "T7 exit=$?"
$P poop_check.py --baseline $N28/snaps/1795902296.9305-g9fg0x.jpg \
  --current $N28/snaps/1795902725.140798-1jaogs.jpg \
  --roi-set full_frame > tests/t8-shadow.json; echo "T8 exit=$?"
$P poop_check.py --baseline $N28/snaps/1795902725.140798-1jaogs.jpg \
  --current $N28/snaps/1795902784.937863-jjyutw.jpg \
  --roi-set full_frame --events tests/events-20261128-1554.json \
  --now-ts "$NOW9" > tests/t9-wipe.json; echo "T9 exit=$?"
$P poop_check.py --baseline $N28/snaps/1795901919.724621-tjj6aj.jpg \
  --current $N28/snaps/1795902044.925472-76vq3l.jpg \
  --roi-set full_frame --events tests/events-20261128-1541.json \
  --now-ts "$NOW10" > tests/t10-transit.json; echo "T10 exit=$?"
echo "--- summary ---"
check WATCH tests/t1-after.json T1-after-is-suspect
check CLEAN tests/t2-same.json T2-same-frame-clean
check CLEAN tests/t3-crouch.json T3-crouch-no-suspect
check CLEAN tests/t4-events-gate.json T4-events-gate-no-suspect
T5_RAN="$T5_RAN" python3 - <<'EOF'
import json, os
t4=json.load(open('tests/t4-events-gate.json'))
print("T4 front_door_purifier:", t4['rois']['front_door_purifier'])
print("T4 gate_post:", t4['rois']['gate_post']['verdict'], "| piano_pedals_right:", t4['rois']['piano_pedals_right']['verdict'])
if os.environ.get('T5_RAN') == '1':
    t5=json.load(open('tests/t5-day-vs-day.json'))
    print("T5 overall:", t5['overall'], {k:v['verdict'] for k,v in t5['rois'].items()}, "global_shift:", t5['global_median_shift'])
else:
    print("T5 SKIPPED (baseline lost — see tests/t5-MISSING.md); stale t5-day-vs-day.json NOT evaluated")
t1=json.load(open('tests/t1-after.json'))
print("T1 front_door_purifier:", t1['rois']['front_door_purifier'])
print("T1 control_floor:", t1['rois']['control_floor'])
t3=json.load(open('tests/t3-crouch.json'))
print("T3 front_door_purifier:", t3['rois']['front_door_purifier'])
for name in ('t7-crouch', 't8-shadow', 't9-wipe', 't10-transit'):
    d=json.load(open(f'tests/{name}.json'))
    print(name, "overall:", d['overall'], {k:v['verdict'] for k,v in d['rois'].items()}, "global_shift:", d['global_median_shift'])
    assert all(v['verdict'] != 'SUSPECT' for v in d['rois'].values()), f"{name} has a SUSPECT"
print("T7-T10: zero SUSPECTs in any ROI (asserted)")
EOF
check WATCH tests/t6-run1.json T6-first-run-watch
check ALERT tests/t6-run2.json T6-second-run-alert
check CLEAN tests/t7-crouch.json T7-crouch-no-suspect
check ABSTAIN tests/t8-shadow.json T8-shadow-no-suspect-abstain
check CLEAN tests/t9-wipe.json T9-wipe-events-gate-clean
check CLEAN tests/t10-transit.json T10-transit-events-gate-clean
echo "pass=$pass fail=$fail"
[ "$fail" = 0 ]
