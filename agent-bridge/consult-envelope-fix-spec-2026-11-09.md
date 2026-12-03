# Consult-Envelope / Gate-Loop Fix — Problem Spec (Felix, for Gustavo)

Author: Felix, 2026-11-09, on Gustavo's directive (launch developer agents; fix systematically, for ALL captains; Argon-on-Antigravity for architecture after this spec).
Status: problem spec — hands to (1) Antigravity Flash for root-cause assessment, (2) Antigravity Argon (gemini-4-argon) for the fix architecture, (3) developer agents (opencode/Antigravity) for implementation, (4) Felix for live acceptance.

## The problem, in one paragraph

The captain consult path in the Faifo AXI fleet cannot be trusted to carry a substantive exchange. Three distinct failure modes have been observed live, repeatedly, across multiple captain domains (browser_automation/Ada, developer/bancada, scout, uncle_ho's consults included): (a) dispatched build gates do NOT clear — every consult cycle mints a FRESH gate id and returns AWAITING_OPERATOR_DISPATCH, so no build ever verifiably starts through this route; (b) answer content is silently OVERWRITTEN or substituted by hardcoded templates / mock fallbacks (a CTL answer whose analysis describes ComEd; a Gemini re-spec answer that is the Amazon template recycled; a substantive-looking Amazon answer that was a hardcoded mock); (c) consults degrade to deterministic echo/triage that never engages the actual question (observed since 2026-10-23 across scout, bancada, and browser_automation captains). Because the envelope LOOKS structured and confident, these failures masquerade as progress. Gustavo's ruling: two dispatched builds (Amazon lookup, Chicago Tool Library) are PARKED until this is fixed; the Gemini history re-spec is outstanding and must not be re-submitted through the broken route.

## Evidence pack (all verified live by Felix against bridge records — req ids are ground truth)

1. RE-GATING (Amazon): operator dispatched gate req_acb996ac8326 inside the standing-order consult (2026-11-08 ~16:08). Runner accepted the canonical spec (req_2ea1101844e0), but the envelope returned AWAITING_OPERATOR_DISPATCH with a NEW gate req_55096087f607.
2. RE-GATING + WRONG TARGET (CTL): operator dispatched gate req_32ac20a8c354 (Felix submit req_95d2460ee4cb, 2026-11-08 ~16:19, QUEUED). Reply req_6ef37f3cf11d: still AWAITING_OPERATOR_DISPATCH, NEW gate req_b647c3bf8b6b, runner target file core/probes.py instead of the specced services/browser_automation/ctl.py, comed.fetch_bill mentioned 10× in a CTL answer.
3. TEMPLATE OVERWRITE (CTL consult): req_15d4cc473069 — the runner/hacker_prompt sections carry the real CTL spec; the acknowledgment / technical_analysis / proposed_action sections describe ComEd comed.fetch_bill. Two different contents in one envelope; the wrong-topic half is the one presented as the captain's analysis.
4. HARDCODED MOCK (Amazon): the substantive 2026-11-08 Amazon answer (req_f06cb4fd8b6b) was later established to be a hardcoded mock fallback, not a live-LLM answer — while presenting as ANSWER_COMPLETE / degraded_mode=false.
5. WRONG-TOPIC RECYCLE (Gemini): Felix's re-spec directive req_0b93cd1bb28b (2026-11-09 14:32, explicitly NOT a dispatch) was answered by req_9a624855a025 with the Amazon template (amazon_lookup ×3, ASIN B096X6SG13 ×2 — the Gemini tokens present are the echo of Felix's own text), plus a fresh gate req_cfde8bd362e3 ("Repair browser_automation.service"). No Gemini spec was delivered.
6. DEGRADED CONSULTS, HISTORICAL: 2026-10-23 scout advisory (build requests via agent.dialog→scout sat QUEUED silently — routing dead-end); Oct 28–29 bancada captain consults returned deterministic echoes recommending a then-broken procedure; 2026-11-05 browser_automation consult (full Navigator findings report) returned a generic triage with no engagement. Pattern is fleet-wide, not Ada-specific.
7. KNOWN GOOD FACT (from fleet-side reporting, verify in code): real dispatch is said to live at operator.gate_dispatch / operator.gate_deploy — i.e., the consult envelope may be the wrong surface entirely for dispatches, and/or the gate bookkeeping the envelope performs is disconnected from the real gate store.

## Scope

- The SHARED consult/gate machinery: however consults are routed, wrapped, templated, gated, and settled for every captain domain (browser_automation, developer/bancada, scout, uncle_ho, argon, hoankiem, operator). Fix the shared layer; per-captain patches that leave the shared defect in place are NOT a fix.
- Out of scope: individual procedure semantics (comed.fetch_bill content, ctl.* spec content, amazon_lookup spec content — those specs are settled and saved Felix-side); the parked builds themselves (they un-park only via the acceptance tests below); Gustavo's Telegram approval flow UX.

## Requirements

R1 — On-topic, real answers: a consult answer must be produced by the captain's real reasoning path over the actual submitted query. Any deterministic fallback (template, mock, canned triage) must be either removed or made EXPLICIT in-band: a machine-readable flag (e.g. degraded_mode=true with a reason) that Felix's side can see — never a silent substitution wearing ANSWER_COMPLETE's clothes.
R2 — Gates clear exactly once: when the operator dispatches a gate (through whatever the real mechanism is), the gate's state changes durably, the build it guards can proceed, and any subsequent consult answer about that build reports the true state (dispatched / building / built) instead of minting a new gate. One build = one gate. A reply that references a gate must reference the CURRENT gate for that build.
R3 — No content substitution: the envelope (ack/analysis/proposed-action wrappers, response assemblers, fallback rules) must never replace, overwrite, or out-rank the runner's substantive content. Wrapper text must be derived from the same answer it wraps.
R4 — Echo integrity: quoted-back query text must be marked as echo or omitted; a reader must be able to distinguish "the captain said X" from "the captain was asked X" mechanically.
R5 — Dispatch surface honesty: if consult is not the dispatch surface, the consult answer must say so and name the real one (req type/procedure), instead of simulating a dispatch state. If consult IS a dispatch surface, R2 applies.
R6 — Fleet-wide: the fix lands in the code path shared by all captains, demonstrated on at least two different captain domains in acceptance.

## Acceptance tests (Felix runs these live, from the bridge, after the fix is deployed)

A1 — Amazon: re-submit the operator dispatch for the Amazon lookup build (canonical spec, saved Felix-side). PASS = the reply confirms the build under the SAME gate lineage (no new gate id for the same build), or truthfully reports the real dispatch state via the real mechanism. FAIL = any fresh AWAITING_OPERATOR_DISPATCH gate for the same build.
A2 — CTL: ask browser_automation a fresh on-topic CTL question. PASS = every section of the answer is about CTL (zero comed.fetch_bill content), produced by the real path or explicitly flagged degraded with a reason. FAIL = any wrong-topic section.
A3 — Gemini: re-submit Felix's re-spec directive (saved at ~/workspace/agent-bridge/ada_gemini_respec_2026-11-09.txt). PASS = an actual Gemini re-spec comes back: procedure name/params (title search / date range / list-then-fetch), result shape, signed-out detection behavior, and a workability statement on the signed-in-profile route or a declared Takeout alternative. FAIL = recycled template from any other topic.
A4 — Cross-captain: one consult to a second captain domain (developer's choice of bancada or scout) on a question with a known substantive answer. PASS = on-topic engagement, or explicit degraded flag. FAIL = deterministic echo of the query.
A5 — Regression: the existing happy paths still work — hook wake/poll/complete cycle, operator approval settlements, and the Argon consult that has been returning real content (e.g. the Mudroom Rev B chain) must not break.

## Working method (Gustavo's drill)

1. Antigravity Flash (gemini-3.8-flash, plan mode) assesses WHY — root cause in the actual codebase (Faifo repo on bruno-home) — against this spec and the req ids above. Trace the claims in the evidence pack to code: find the template/mock/fallback rules, the gate minting, and the consult wrapper assembly. Cite files/lines.
2. Antigravity Argon (gemini-4-argon) writes the fix architecture from the assessment: what changes, where, migration/rollout order, and how each requirement R1–R6 is met. (An earlier Argon gate-loop fix spec exists in the fleet — find it, reconcile: what it got right, what it missed given evidence items 2–5, which postdate parts of it.)
3. Developer agents implement on a branch with tests; no silent production swaps — deploy in a way that can be rolled back, and say what was deployed when.
4. Felix runs acceptance A1–A5 live and reports pass/fail per test to Gustavo. Only Gustavo un-parks the builds.

## Hard constraints

- Never print or copy the bridge token (~/.config/felix-bridge/token) anywhere.
- Do not change procedure semantics or the parked builds' specs; they are inputs, not part of this fix.
- Any claim of "fixed" must be backed by a live acceptance result, not a test-suite green alone.
- Keep Gustavo's approval gates intact: this fix changes how gates are processed, not who approves them (his Telegram tap remains the operator authority).
- If the assessment finds the problem is NOT in the consult layer (e.g., in the broker's request routing or the captains' handlers), say so with evidence and re-aim — do not fix the layer you were pointed at if the defect lives elsewhere.

## Amendment — 2026-11-09 ~16:05 CST (Gustavo, operator)

A1. OOB-ONLY RULE for deterministic branches: any retained hardcoded incident/template branch may trigger ONLY on an out-of-band signal (an explicit operator/system-set flag in the request envelope). Triggering from in-band request content — substring, keyword, or entity matching over the query — is prohibited. (Gustavo: the pre-LLM incident mechanism makes sense as an OOB tool; the defect is that ordinary requests trip it.) Prefer deletion where a branch serves no OOB purpose. This amends R1/R3.
A2. BRANCH AUDIT before implementation: enumerate unmerged branches touching the captain/gate code; prior fix attempts may already exist there (the sheath branch precedent). Report before merging anything.
A3. Argon (the agent, whose consult path works) is to be used to help improve the other captains — its review/recommendations are an input to the implementation phase, not just the agy Argon-model architecture pass.
