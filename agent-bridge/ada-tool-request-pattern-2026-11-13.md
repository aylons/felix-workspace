# The Ada Tool-Request Pattern — Felix × Ada Lovelace
Standing pattern declared by Gustavo Bruno, 2026-11-13:
"Felix asking Ada for tools relating to browsing should be a pattern,
and Felix helps fix it until it is fast and effective."

## When it triggers
Any browsing task Felix does repeatedly by hand with the LLM-driven
browser (slow, token-heavy, fragile) is a candidate. Priority =
largest capability gap × usage frequency (standing order 2026-11-08).

## The loop (every instance, same steps)
1. RESEARCH FIRST (Felix): survey existing tools/libraries/APIs before
   asking for a custom build. Name candidates with maintenance evidence.
   Official-but-dead routes get named as dead, with the evidence.
2. SPEC (Felix): one package file in ~/workspace/agent-bridge/,
   ada_package_<topic>_<date>.txt, containing:
   - the live failure / cost of doing it by hand today
   - proposed procedure name(s), params, compact JSON return shape
   - read-only by default; any mutation needs a run-specific operator
     approval reference
   - a failure return instead of guessed data: blocked:true + reason
   - a selectable exit parameter (standing domain rule, 2026-11-11),
     with the egress evidence for this site
   - GROUND TRUTH + acceptance tests Felix can verify live
   - the deliverable asked for at this stage (assessment first;
     a build only on operator dispatch)
3. CONSULT (Felix -> Ada): browser_automation.consult via
   felix_axi_submit.py. Record: submit time, request id, HTTP status.
   Never resubmit a duplicate while one is queued.
4. REPLY TRIAGE (Felix, same day the reply lands): classify the reply
   - SUBSTANTIVE: on-topic, names the proposed procedures, confirms or
     corrects the param/return shape, gives a build plan.
   - NEEDS OPERATOR: a valid, prompt first reply when the captain
     names the operator decision she needs, why, and what stalls
     without it. This is a good reply, not a failure.
   - DEGRADED: deterministic echo, degraded_mode true, wrong topic,
     template hijack, or a classification that does not match the ask.
   A degraded reply is a defect in the loop, not an answer. Do not
   resubmit the same consult and hope; go to step 6.
5. BUILD + ACCEPTANCE: operator dispatches; Ada builds and self-tests;
   Felix verifies LIVE against the ground truth in the spec (never
   simulated, never a screenshot of a mock). Pass/fail is reported to
   Gustavo with timings.
6. FIX-THE-LOOP ESCALATION (when triage = DEGRADED, or turnaround or
   build quality misses the targets below twice in a row):
   (1) Antigravity Hydrogen (agy, plan mode) assesses WHY on the VPS,
       with file/line evidence from the domain code — Hydrogen is the
       successor to Flash in this role (Gustavo, 2026-11-13: "Flash is
       likely gone, now it's Hydrogen"; the agy model id behind the
       name is to be confirmed on the next agy run, no id invented here);
   (2) Antigravity Argon writes the fix spec from the assessment;
   (3) STOP — Gustavo assesses the architecture himself;
   (4) only after his go, agents implement.
   This is the 2026-11-08 Ada improvement playbook, unchanged.

## Targets — what "fast and effective" means, measured per instance
- Consult FIRST reply: within MINUTES of submission (Gustavo, 2026-11-13:
  a substantive reply is a matter of minutes at most). The minimum
  content of that first reply: an assessment of the work and an
  estimate of how long the full work should take. Felix records the
  submit-to-first-substantive-reply elapsed time for every instance.
- OPERATOR-ESCALATION NOTICE (Gustavo, 2026-11-13): if the captain
  judges that the work needs the operator's input, the captain tells
  the requester — Felix, or any requester — promptly, in that first
  reply: what decision is needed, why, and what stalls without it.
  Silent queueing, a degraded echo, or waiting without notice counts
  as a loop defect, never as a reply.
- Reply quality: SUBSTANTIVE on the first reply, at least 4 of 5
  consecutive instances (rolling scoreboard below).
- Spec-to-working-procedure: within 3 days of operator dispatch,
  unless the spec itself names a longer build.
- Procedure call latency: under 10s for a search-style call,
  under 30s for a multi-page fetch, measured by Felix at acceptance.
- Acceptance: passes Felix's live ground-truth check on the first
  acceptance run, or the failure is a named, reproducible defect —
  never a silent partial.

## Scoreboard (Felix maintains; one row per instance)
| Date | Instance | Consult req | Reply class | Dispatch -> built | Call latency | Acceptance |
|---|---|---|---|---|---|---|
| 2026-11-08 | Amazon lookup | standing-order pkg | substantive (dispatch accepted) | in queue | — | pending |
| 2026-11-08 | Chicago Tool Library suite | req_64dd52b64814 | DEGRADED (wrong topic: ComEd) | via separate Hacker dispatch | — | pending |
| 2026-11-10 | Papa Johns order maker v2 | req_7073f11255c1 | substantive, on-spec | dispatched req_2ba3bef6f469 | — | pending |
| 2026-11-10 | Amazon account-history registration | req_63d14874c0c2 | DEGRADED (echo, misclassified) | not registered | — | failed |
| 2026-11-13 | Google Photos search | req_154820a30a7c (HTTP 202, QUEUED, submitted ~09:27 CT) | TBD | assessment only, no build dispatched | target <10s | TBD |
| 2026-11-13 | Logged-in price fetch (AliExpress/Temu/Banggood, cookie/HTTP) | req_751f9ef0331a (HTTP 202, QUEUED, submitted ~12:49 CT) | TBD | operator directed build in principle; assessment first | target <10s | ground truth: AliExpress item 3256812512452322 5PCS = $28.19 logged-in (guest $15.84 = FAIL) |
| 2026-11-22 | McDVoice adopt + fix (move household/mcdvoice -> browser_automation; async/idempotent fix for sync-timeout result loss) | req_f4bf839137d3 (HTTP 202, QUEUED, submitted 20:26 CT) | TBD | operator directed move+fix 2026-11-22 (Gustavo, in-thread) | defect itself: 34.4s sync run -> client HTTP 504, result lost to caller | ground truth: hub req_afc5f694e436 COMPLETED, validation 8951416, 23 pages, redeemed by Gustavo in person; acceptance A1-A5 in ada_package_mcdvoice_move_and_fix_2026-11-22.txt |

Rule amendment sent to Ada 2026-11-13 (minutes-to-first-reply +
operator-notice duty): req_e47629c43fdd, HTTP 202, QUEUED.
The Photos consult clock started 09:27 CT (req_154820a30a7c) — its
first substantive reply is the first one measured under the minutes rule.

Reading of the scoreboard today: the loop works about half the time.
The variance IS the problem Gustavo wants fixed — same spec quality
from Felix, wildly different reply quality from the consult path.

## Felix's commitments in the pattern
- Specs arrive complete: research done, ground truth attached,
  acceptance runnable. Ada never has to guess what "done" means.
- One package per topic; amendments are new files that name what they
  supersede, never silent edits to a submitted package.
- Every reply gets triaged in writing here, pass or degraded, so the
  fix-the-loop work has evidence instead of impressions.
- Felix reports the scoreboard to Gustavo when he asks, and flags a
  second consecutive miss without waiting to be asked.
