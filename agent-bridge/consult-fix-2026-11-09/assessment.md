# Phase 1 Assessment — Consult-Envelope / Gate-Loop Root Cause

**Coordinator synthesis, 2026-11-09.** Primary source: Antigravity Flash (gemini-3.8-flash-high, plan mode) forensic assessment run against the Faifo repo on bruno-home (`master @ 446b2e7`), full raw output saved as `flash2_raw.txt` in this directory (VPS copy: `/tmp/flash2_out.log`; Antigravity artifact: `consult_fix_diagnostic_assessment.md`). Coordinator ground-truth checks (bridge DB + git, run independently) are marked **[coord]**.

## Verdict up front

Felix's spec is CONFIRMED by the code and the ledger — no material contradiction. The failure is a compound defect in the SHARED captain layer (`services/scout/faifo/captain.py` + `captain_conversation.py`, used by browser_automation, developer/bancada, scout, and partially uncle_ho) plus a gate state machine that was never wired end-to-end (no poller, no worker relay, in-memory completion hooks, 30-minute TTL bug). Argon is the exception that proves the location of the defect: it shares 0% of this code (separate daemon, Gemini Web via CDP) and its consults return real content.

**[coord] Ledger ground truth:** every one of the 7 `operator.gate_dispatch` rows in `data/faifo_hub.db` is `EXPIRED` — including all five gates in Felix's evidence pack (req_acb996ac8326, req_55096087f607, req_32ac20a8c354, req_b647c3bf8b6b, req_cfde8bd362e3). No gate has ever been dispatched. The re-gates were never claimed by anything (`attempt_count=0`, `lease_until=None`, expired at exactly +1800s).

## The seven known defects — all STILL PRESENT at master 446b2e7 (Flash §A)

| ID | Defect | Current location | Key fact |
| :--- | :--- | :--- | :--- |
| D1 | Hardcoded incident `elif` branches overwrite live LLM output | `captain_conversation.py` L743–L911 (6 branches: OpinionRoute L744, Amazon L774, ComEd L801, Developer L825, Uncle Ho L857, Ambiguous L881) | Evaluate unconditionally at top of `synthesize_meaningful_verdict`; `llm_output` only examined at L922 in the fallback `else` |
| D2 | ComEd substring trap | `captain_conversation.py` L801–L822 | The `1c4343b` "fix" requires any of ("how do i","download","fetch") — but `fetch` is a substring of `comed.fetch_bill`, so ANY mention of the procedure name trips it |
| D3 | Static `RE_KNOWN_ENTITIES` whitelist | `captain_conversation.py` L222–L252, L255–L330 | No extractors for FQDNs, dotted procedure suites (`ctl.*`), or `req_*` ids |
| D4 | `FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/groq-speed"` prepended | `services/scout/core/llm_fallback.py` L11, L162–L178; `captain.py` L53 | Groq 8k TPM 429s on any large prompt; the cascade edit in `1c4343b` never touched the default that gets prepended |
| D5 | `degraded_mode` falsely False; status overwritten | `captain.py` L331–L352, L881; `services/browser_automation/connector.py` L534–L538 | `_deterministic_consult` never sets the flag; connector unconditionally sets `res["status"]="REVIEWED"`, obliterating `AWAITING_OPERATOR_DISPATCH` |
| D6 | OpenCode CLI stall on opaque aliases, uncaught timeout | `captain.py` L617–L642 | `subprocess.TimeoutExpired` escapes the candidate loop → straight to deterministic fallback |
| D7 | Gate-loop compound defect | `captain.py` L814–L864; `browser_automation/connector.py` L92–L130; `axi_broker.py` L220, L645, L1068; `operator/edge.py` L353; `api/felix_edge.py` L1598 | All five sub-mechanisms active: blind consult, no dispatch RPC for browser_automation, process-local `_completion_hooks`, no poller/relay running, broker TTL override (1800s instead of registered 86400s) |

## New evidence traced (Flash §B)

- **B1 — Gemini recycle (req_0b93cd1bb28b → req_9a624855a025), journal-verified chain:** LiteLLM step hit Groq 429 (`Requested 10442 > Limit 8000`) → OpenCode CLI on `litellm/groq-speed` stalled 45s → `TimeoutExpired` → `_deterministic_consult`. There, `_detect_defect` matched "rejected"+"failure" in Felix's wording → `spec_title = "Repair browser_automation.service"` → gate req_cfde8bd362e3 minted at `captain.py:842`. Separately, `synthesize_meaningful_verdict` L774's Amazon branch matched on mere mention ("amazon" + "build" both present in a *parked-builds* context) and replaced the whole verdict with the static ASIN template. **A re-spec directive that explicitly said "NOT a dispatch" still minted a gate** — the pipeline has no concept of one.
- **B2 — Re-gates:** both re-gates (req_55096087f607, req_b647c3bf8b6b) were created by the follow-up consults themselves, never polled/claimed, expired at exactly +1800s.
- **B3 — Real dispatch surface:** `operator.gate_dispatch`/`gate_deploy` ARE registered (dispatcher.py L136–L216; catalog_sync.py L441–L479; `default_ttl_sec=86400`). Telegram settlement works via `OperatorDispatcher.handle_gate_callback` → `broker.complete(..., {"action": "DISPATCH"})`. **Consult prose → gate transition: zero code exists.** Felix's spec item 7 is verified: the consult envelope is the wrong surface for dispatches, and it simulates one anyway.
- **B4 — "Repair browser_automation.service":** `_detect_defect` (captain.py L300–L307) + default proc label when no procedure matches + unconditional gate submission at L842 when `auto_evolve=False`.

## Shared vs per-domain (Flash §C)

- **Shared `DomainCaptain` + `synthesize_meaningful_verdict`:** browser_automation (plus connector status overwrite), scout (direct delegation), developer/bancada (`DeveloperCaptain` subclasses `DomainCaptain` and adds its OWN hardcoded elif branches, `services/developer/captain.py` L250–L380), uncle_ho (custom evaluator but calls `synthesize_meaningful_verdict` with domain="uncle_ho" → trips the Uncle Ho incident branch L857 on "firefox"/"browser"/"profile" keywords).
- **Independent:** argon — 0% shared code (`faifo-argon-worker.service`, Gemini Web via CDP + Drive spool). Explains the observed good behavior.
- **No consult procedure:** hoankiem, mcdvoice, router, operator.
- **Topology (Flash §D):** consults are served in-process by `faifo-felix-edge` (:8472); `faifo-operator-edge` (:8475) is a separate process with its own broker (hence dead `_completion_hooks`). `dispatcher.start_background_poller` and `AXIWorkerRelay` run NOWHERE on the host.

## Additional defects found by Flash (§E) — beyond D1–D7

- **E1 — Raw query echo regurgitation (violates R4):** `_deterministic_consult` interpolates the query verbatim into `spec_title`/`prompt`/`analysis` (captain.py L346–L350); verdict `ent_label` falls back to `query[:50]`. Echo is never marked as echo.
- **E2 — `_procedure_exists(query)` is always False (violates R2/R5):** it compares the full conversational query string to procedure names (captain.py L286–L295), so `gap_detected` is ALWAYS True in deterministic mode → every fallback consult mints a gate.
- **E3 — Envelope schizophrenia (violates R3):** consult merges verdict + runner_resp (captain.py L904–L940); on hijack the envelope carries two contradictory topics at once (evidence item 3 exactly).
- **E4 — `proposed_action` strips target_files/QA on gated consults:** `captain_conversation.py` L970–L971 empties them unless action is SUMMON_HACKER.
- **E5 — Broker deletes local handlers on re-registration with `local_handler=None`:** `axi_broker.py` L376–L377 — a catalog-sync hazard for R6.

## [coord] State of prior work (not covered by Flash)

- The 2026-11-08 Argon design spec exists and is detailed (Felix-side: `~/workspace/agent-bridge/Argon-Spec-Captain-Consult-Gate-Fix-2026-11-08.md`).
- A prior implementation of that spec EXISTS on branch **`fix/captain-gate-loop`** (4 commits, last 2026-11-09 07:04 UTC; 19 files, +1254/−345; worktree `.worktrees/fix-captain-gate-loop`): verdict synthesis + cascade remediation, idempotent dispatch + consult interceptor + TTL inheritance, standalone worker-relay unit + operator poller, developer + browser_automation `captain_dispatch` registrations, and spec §5.1 tests. **It was never merged or deployed** — production still runs master 446b2e7, which is why the 2026-11-09 Gemini consult (14:35 CST) still failed on master code.
- Operator decisions already recorded for that implementation (from its tasking): Gate 1 STAYS (`auto_evolve=False` default, incl. caller=felix); AXIWorkerRelay gets its OWN systemd unit; existing CTL gate rows are post-deploy operator business (Felix/Gustavo), not implementation business.
- Open for Phase 2 (Argon): audit the existing branch against Felix's NEW requirements (esp. R4 echo marking, R5 surface honesty in non-dispatch gate references, E1/E2/E5 coverage, uncle_ho branch handling) and produce the delta list + rollout/rollback plan, rather than redesigning from zero.
