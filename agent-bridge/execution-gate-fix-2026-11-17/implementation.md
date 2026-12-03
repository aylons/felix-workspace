# Implementation — captain execution lane (fix/captain-execution-lane)

Status: IMPLEMENTED on branch, NOT merged, NOT deployed (Felix owns merge/deploy).
Design: `architecture.md` (X1–X10 as reconciled in §7, plus the post-implementation X9b amendment recorded there).
Root cause: `assessment.md`. Branch/state audit: `branch-audit.md`.

## What shipped

Branch `fix/captain-execution-lane`, forked from master **909705c** (R5 sequencing: the Nov 11 claim-path branch never existed — see branch-audit.md §1; the two fixes touch disjoint regions of captain.py, so whichever merges second rebases trivially).

Implementation path: opencode run 1 (gemini-3.8-flash) died silently after creating the worktree; run 2 (deepseek) completed all edits + tests, then stalled during its own baseline double-check (its /tmp archive check was sandbox-blocked); the coordinator (Felix's subagent) verified the diff hunk-by-hunk, ran all suites, amended X9b, and committed.

Diff: 9 source files, +581/−152 (before the X9b amendment), plus `tests/test_captain_execution_lane.py` (22 tests) and `tests/fixtures/incident_query_2026_11_17.txt` (verbatim incident query).

- **X1/X1b** — `captain_conversation.py`: EXECUTION_REQUEST intent; schema enums extended (intent, feasibility CANNOT_EXECUTE, action CANNOT_EXECUTE; `execution`/`build_offer` verdict properties); Rule 0 markers (negations always fire; weak markers only absent explicit build headers); Rule 1 build-term alignment (un-negated build/develop/probe, "add capability"; interrogative guard) and numbered-criteria tightening (imperative runtime steps without build terms no longer classify BUILD).
- **X2** — `request_kind` on DomainCaptain.consult + DeveloperCaptain.consult; pass-through in browser_automation/developer connectors and both catalog_sync handlers; shared `normalize_request_kind` / `effective_request_kind` helpers (OOB > LLM > classifier).
- **X3** — Mint guard in captain.py: minting only for effective kind build (or build/unspecified clarification acceptance); execution-kind clarification replies stay in the execution lane; dispatch interceptor skipped for OOB execute; `dispatch()` refuses a CANNOT_EXECUTE source consult without gate lineage.
- **X4** — Execution terminus in synthesize (all modes): match → ACTIONABLE_NOW/ANSWER_COMPLETE naming the procedure; no match → CANNOT_EXECUTE feasibility+action with a plain-language diagnosis and an inert `build_offer`. captain.py copies `execution`/`build_offer` into res_payload, sets `recommended_procedure` on match, and evaluates CANNOT_EXECUTE before the degraded branch in status/gate_status. Validator boilerplate overwrite exempted for CANNOT_EXECUTE verdicts.
- **X5** — LLM prompt case 4 + `request_kind` in the JSON example; parser passes it through; gap parse default unchanged (documented wart).
- **X6** — `_match_execution_procedure`: explicit dotted names only (grounded entities + RE_DOTTED_PROC), checked against broker procedures for the domain's endpoint ids and, for browser_automation, `ProcedureRegistry` (registry.py:142 — the class is `ProcedureRegistry`; architecture.md's "BrowserAutomationRegistry" name was wrong, implementer used the correct one). Control-plane names excluded; bare suffixes never match. Consult never invokes.
- **X7** — DeveloperCaptain: request_kind param, CANNOT_EXECUTE terminus overrides, execution/build_offer in res, speak-felix.prj.xml write suppressed for execute kind only. Its degraded_mode misread (:298) deliberately untouched.
- **X8** — Both NEG_DISPATCH and no-lineage Branch B now deliver via `_deliver_spec_only` (live LLM, deterministic fallback) with hacker_task=None and gate_status SPEC_DELIVERED_NO_DISPATCH_REQUESTED; zero summons.
- **X9** — (a) res_payload gap_detected=False when minting was suppressed for execute/inquiry kinds (gap carried in build_offer); degraded-suppressed build asks keep True. (b) dispatcher bridging amended to the negative-marker rule (see architecture.md post-implementation amendment).
- **X10** — Uncle Ho: `_escalate_to_operator` suppressed for execute kind; CANNOT_EXECUTE feasibility/action overrides; gap_detected forced False; execution/build_offer surfaced.
- **Concierge** — Butler instruction now passes `request_kind: 'build'` for captain consults.
- **BA connector** — list_procedures injection skipped on CANNOT_EXECUTE results.

## Test evidence (coordinator-run, worktree, 2026-11-18)

- New file: `tests/test_captain_execution_lane.py` — **22 passed** (incident replay incl. verbatim fixture, classifier pins, mint guard both directions, OOB lane, execution match + no-suffix-match negative, regressions incl. degraded paths, schema/validator, clarification kind preservation, DeveloperCaptain terminus, NEG + Branch B spec-only with zero execute_task rows, dispatcher bridging, Uncle Ho no-escalation).
- Full suite, branch (final, post-X9b-amendment): **907 passed, 2 failed** (57 s).
- Full suite, master 909705c baseline (same command, separate worktree): **885 passed, 2 failed** (60 s). 907 = 885 + 22 new. **Zero regressions.**
- The 2 failures are identical on master and branch — pre-existing, unrelated to this change:
  - `tests/test_captain_triage_and_mcp.py::test_felix_edge_async_triage_and_dual_delivery` (fails on master 909705c as-is)
  - `tests/test_merchant_suite.py::test_residential_proxy_http_fast_path` (`@pytest.mark.live`; expects a live local service at 127.0.0.1:8095, got 502 in this environment)
- One regression was found and fixed during verification: `test_two_gate_operator_hmi.py::test_zero_uuid_natural_language_fast_path` under the original positive-marker X9b → X9b amended (negative-marker), test passes unmodified. No existing test was edited anywhere.

## Known gaps / notes for Felix

- Test 5's registry path (BrowserAutomationRegistry→ProcedureRegistry) is exercised via broker-stubbed procedures in the test file; the live registry import branch is guarded (try/except) and simple, but has no dedicated unit test. Worth one at acceptance if cheap.
- The `_has_build_term` probe keyword is not interrogative-guarded ("what does the probe measure?" → BUILD). Minor over-trigger toward build; conservative direction (builds are gated anyway). Flagged, not fixed.
- `gap_detected` LLM parse default (True) remains — harmless under the guard, still a wart.
- Ada's `.agent/CAPTAIN.md` never loads (connector passes capsule_dir without `.agent/`) — adjacent defect, out of scope, unchanged.
- Claim-path defect (Nov 11 program) remains **live and unimplemented** — see branch-audit.md. This branch does not touch it.

## Deploy steps (for Felix — NOT executed)

1. Review + merge: `git checkout master && git merge --ff-only fix/captain-execution-lane` (ff should be clean; master is 909705c and the branch is one commit ahead — verify no new master commits landed meanwhile; if they did, rebase the branch first and re-run the suite).
2. Restart the edge services that import the captain layer: `sudo systemctl restart faifo-felix-edge.service faifo-operator-edge.service` (the worker relay does not import captain code for this fix and needs no restart).
3. R6 acceptance (live, Felix drives):
   - Re-issue the incident consult verbatim (`incident_query.txt`) to browser_automation.captain_consult with `{query, caller:"felix"}` → expect intent EXECUTION_REQUEST, status/gate_status CANNOT_EXECUTE, `build_offer` present, and **zero** new operator.gate_dispatch rows.
   - One execution request to a second captain (e.g. scout) → same terminus shape.
   - One genuine build consult → normal gate cycle (gate minted with auto_evolve=false; summon with true).
   - Startup check: restart once more and confirm `sync_unbridged_consults` does not bridge the acceptance consults.
4. Incident gate `req_bb1a1e9dcb76` was never dispatched by this program; it sits ACKNOWLEDGED and expires on its 86400 s TTL. No action taken on it.

## DEPLOYED — 2026-11-18 (Felix, on Gustavo's go ~06:39 CST)

- Merge: master verified at 909705c; `git merge --ff-only fix/captain-execution-lane` → master = 3c00857. Working-tree dirt (Regis's uncommitted remote_viewer.py fix, scout memory.md) untouched by the merge.
- Restart: faifo-felix-edge + faifo-operator-edge restarted (felix-edge is slow to cycle, ~90 s); bridge verified answering. Worker relay not restarted (per plan).
- R6 live acceptance (Felix):
  - A — incident replay verbatim (req_01c0f534e030): intent EXECUTION_REQUEST, status/gate_status CANNOT_EXECUTE, build_offer present ("Live fact check: Walmart SYNCO P2ST…"), gate_req_id null, gap_detected false. PASS.
  - B — execution request to Scout naming scout.ebay.search_listings (req_93f9841590f3): EXECUTION_REQUEST, CANNOT_EXECUTE with an honest diagnosis (captain_consult is advisory-only, no dispatch path into the adapter registry), gate_req_id null. PASS with a nuance: the X6 procedure match did not fire — the reply claims "no registered procedure performs this request" although search_listings exists and is operational; the bottom line (a consult cannot invoke it) is true, the wording overstates. Follow-up candidate.
  - C — first build attempt (req_fe938bfc6634) FAILED in degraded mode: Ada's LLM flaked, the degraded fallback mis-templated the build ask as a "Repair browser_automation.service" defect, intent landed EXECUTION_REQUEST, no gate. C2 — same build, canonical phrasing, LLM live (req_f0e6dc8ed72d): BUILD_SPECIFICATION, gap_detected true, gate req_a73b69e8ea43 minted, AWAITING_OPERATOR_DISPATCH. PASS. Residual defect: a build consult that lands while a captain is in degraded mode can still be swallowed by the execution lane — follow-up fix in the degraded fallback path.
  - Startup check: edges restarted a second time (felix-edge up 12:49:37 UTC); all four acceptance consults re-read unchanged — no retro-bridging, C2 still carries exactly its one gate. PASS.
- Byproduct: gate req_a73b69e8ea43 (browser_automation.menards_lookup build — P1 in the Ada tool queue) awaits Gustavo's dispatch decision; expires on its TTL if untouched. Incident gate req_bb1a1e9dcb76 left parked per the rule of three.
