# Ada improvement playbook, step 1 — Hydrogen assessment
## Why Ada's browser_automation consult path still returns degraded-looking replies after the Gemini 4 Phase 2 change

**Date:** 2026-11-27 (canaries ~22:23–22:24 UTC / 16:23–16:24 CST)
**Assessor:** Hydrogen (via agy second look — see §7; primary evidence is direct: code, edge journal, LiteLLM key info, broker SQLite DB `data/faifo_hub.db`)
**Scope:** assessment only. No implementation, no config/key changes, no messages sent.

## 0. Bottom line

The consult path is **not broken**. The LLM is reached, the Phase 2 cascade works end-to-end, and the per-captain key is live and spending. What is broken is **grounding**: Ada's production consult session is loaded with an **empty domain spec and empty memory**, because her captain is wired to the wrong directory. A meta question ("is the path healthy, which model first?") can only be answered from grounding, so it honestly comes back "cannot confirm" — which looks degraded. A concrete build question can be answered from the query alone, so it comes back substantive. Same code path, same cascade, different query shape. The variance is deterministic, not flapping.

Root causes, ranked:

1. **Capsule-directory mismatch (proven, primary).** `services/browser_automation/connector.py:81-83` constructs the production captain with `capsule_dir = Path("services/browser_automation")`. `CAPTAIN.md` lives at `services/browser_automation/.agent/CAPTAIN.md` (4,137 bytes, 2026-11-02) and **no `memory.md` exists anywhere under `services/browser_automation/`**. `load_capsule_context()` therefore reads `{capsule_dir}/CAPTAIN.md` and `{capsule_dir}/memory.md`, finds neither, and injects empty strings into every consult system prompt. The scout domain does it right (`services/scout/api/server.py:1546-48` uses `services/scout/.agent`); developer defaults to `.agent` (`services/developer/captain.py:58`). Every domain keeps `CAPTAIN.md` under `.agent/`; browser_automation, mcdvoice and printer have no `memory.md` at all.
2. **`REQUIRES_HACKER_BUILD` is the default verdict, not a degradation signal.** `handle_consult` defaults `auto_evolve` to `False` (`connector.py:557`). In the live-LLM branch of `synthesize_meaningful_verdict`, feasibility is `ACTIONABLE_NOW if auto_evolve else REQUIRES_HACKER_BUILD`. Both canaries carry `REQUIRES_HACKER_BUILD` — including the substantive one. It must not be read as "the consult failed".
3. **Hydrogen 10 s timeout is marginal (live datum).** On canary 2, Hydrogen hit `read timeout=10` (edge journal 22:24:22) and groq-speed answered; total 11.3 s. One timeout in two real consult calls. Each timeout costs a full 10 s of wall time, and there is **no global deadline enforced in code** — worst case is 5 HTTP attempts × 10 s + 1 CLI attempt × 30 s = **80 s**, against the D8 shape-C budget of 70 s. The 70 s number is not enforced anywhere (no `deadline`/`budget`/`70` in `captain.py` or `llm_fallback.py`).
4. **Double fallback layering.** The captain cascade (client side) is Hydrogen → groq-speed → Neon → deepseek → flash-paid, and LiteLLM's own `router_settings` add server-side fallbacks (Hydrogen → Neon, deepseek; Neon → Hydrogen, deepseek; `num_retries: 0`). A client-side Hydrogen timeout can race LiteLLM-internal fallback attempts. Worth reconciling in the spec; not itself a failure.

## 1. The two canaries — what actually happened

### Canary 1 — meta inquiry (req_43417894afe4 → result req_791cacce2488)

- Query (verbatim from broker params): *"Canary check after the Gemini 4 Phase 2 change (2026-11-27): in two sentences, assess whether the browser_automation domain's current consult path is healthy for a quick lookup task, and name the model family you would use first. No build, no procedure, just the assessment."*
- Intent: `CAPABILITY_INQUIRY`. `degraded_mode: false`. `gate_status: ANSWER_COMPLETE`, `status: REVIEWED`.
- Stored `runner_response` (the raw LLM output) — analysis, verbatim:
  > "The loaded browser_automation domain specification and institutional memory (services/browser_automation/CAPTAIN.md and services/browser_automation/memory.md) are empty in this session and contain no health telemetry or routing configuration for the 2026-11-27 Gemini 4 Phase 2 change, so I cannot confirm whether the current consult path is healthy. Per the deterministic-first operating invariant, a quick lookup task should attempt zero-token catalog execution before any LLM inference, and no specific consult-path model family can be reliably selected without inspecting the live domain routing configuration."
- `gap_detected: false`, `target_files: []`, grounding refs `["services/browser_automation/"]`.
- The LLM is **faithfully reporting the prompt it received**: the onboarding block tells it context is loaded from `{capsule_dir}/CAPTAIN.md` and `{capsule_dir}/memory.md` — i.e. exactly the two paths named — and both sections were empty. This is the grounding bug (cause 1) observed end-to-end, not a model failure.
- No captain warnings in the edge journal for this consult (no Hydrogen timeout, no "Live Captain LLM triage failed"): Hydrogen answered within 10 s. Wall time submit→complete was ~34 s (22:22:31 → 22:23:05); the LLM portion is at most ~10 s of that — the rest is relay polling (~10 s interval, visible in the journal) and HoanKiem recall (returned `[]`, still costs round trips). Not precisely attributed — see §6.
- Verdict `REQUIRES_HACKER_BUILD` comes from cause 2 (`auto_evolve=False`), not from degradation.

### Canary 2 — build spec (req_7289f69d32ce → result req_2b49c02dce96)

- Query: minimal build spec for a new `browser_automation` procedure fetching current UTC time from a public time API, with exact acceptance criteria.
- Intent: `BUILD_SPECIFICATION`. `degraded_mode: false`. `gap_detected: true`. `gate_status: AWAITING_OPERATOR_DISPATCH` → operator gate **req_c49ad257cd21** (test artifact only — **do NOT dispatch**).
- Stored `runner_response`: substantive and correct — `POST /browser_automation/fetch_utc_time`, `httpx` GET `https://worldtimeapi.org/api/timezone/Etc/UTC`, return `{"utc_time": ISO-8601}`, 500 `{"error": "Failed to fetch time"}` on failure, test `tests/browser_automation/test_fetch_utc_time.py -q`.
- Timing: 11.3 s total. Edge journal 22:24:22: `LiteLLM HTTP proxy request failed for model gemini-4-hydrogen: ... Read timed out. (read timeout=10)`; groq-speed then answered with no further warnings.

### Why the variance is not flapping

Both consults ran the **same** code path (`consult()` → `_live_llm_consult()` → live branch of `synthesize_meaningful_verdict()`), both with `degraded_mode: false`, both on the same restarted edge process, one minute apart. The deterministic `_deterministic_consult` fallback was **not** involved in either (it would set `degraded_mode: true` and its analysis starts with `"Evaluated query …"`; neither result has that). The difference is purely query shape × empty grounding: meta questions need grounding; build questions don't. The model-routing difference (Hydrogen answered canary 1; Hydrogen timed out and groq-speed answered canary 2) is real but secondary — it changed latency, not the verdict quality.

**Correction to a standing note:** the MEMORY.md "probe lesson" that *inquiry questions are answered deterministically with no LLM call* is **not supported by the code or the evidence**. `consult()` calls `_live_llm_consult()` for every non-ambiguous, non-offline consult regardless of intent, and canary 1's stored `runner_response` is LLM-written. The correct lesson is: *meta/inquiry questions cannot be answered without grounding, so acceptance probes must be build/spec queries* — true in effect, wrong in mechanism. The Neon spec should correct the wording, not enshrine it.

## 2. §3 Shape A code change — verification (do not take MEMORY.md as given)

MEMORY.md claims: "§3 Shape A code change APPLIED 2026-11-27 (patch live at faifo HEAD 3c00857, 13/13 tests, edge restarted; spend landing on per-domain keys, opencode spend flat; gaps: no substantive Ada answer in acceptance probes, key-source debug line not visible at INFO logging)."

Verified live:

| Claim | Verdict |
|---|---|
| §3 code present and live | **CONFIRMED with a correction.** `resolve_captain_api_key` (`captain.py:169-250`): resolution order env → env-file → `svc-<domain>.key` → opencode fallback (warned once) → `sk-dummy`; cached per domain; bound per request via the `Authorization` header in `_live_llm_consult`; key values never logged. **But it is NOT "live at HEAD 3c00857".** HEAD `3c00857` is a **2026-11-18** commit ("execution lane — CANNOT_EXECUTE terminus"). The §3 code is **uncommitted working-tree state** (`git status`: `M services/scout/faifo/captain.py`, plus `M services/scout/core/llm_fallback.py`, `M services/scout/api/remote_viewer.py`, `M services/developer/captain.py`, `M services/scout/.agent/memory.md`, test files). The code is live only because the edge was restarted after the edit. |
| Edge restarted with the new code | **CONFIRMED.** `captain.py` mtime 22:19 UTC; edge restarted 22:22:15 UTC (old pid 421237 SIGKILLed after a stop-sigterm timeout — the restart was **not graceful**). Live proof the new code is running: the 22:24:22 log shows the new 10 s client timeout and Hydrogen-first order; the old process at 22:20:34 was still trying `gemini-3.8-flash` with LiteLLM's 20 s timeout (408). |
| Per-domain key in use, spend landing on it | **CONFIRMED.** `svc-browser_automation.key` minted 2026-11-27 22:02. `/key/info` (via `/tmp/litellm_key_admin.py info`, safe fields only): alias `svc-browser_automation`; models `gemini-4-hydrogen, gemini-4-neon, deepseek, groq-speed, gemini-flash-paid, gemini-3.8-flash, gemini-3.6-flash, gemini-fast, free-fast` (covers the full cascade); `num_retries: 0`; scoped fallbacks Hydrogen→[Neon, deepseek], Neon→[Hydrogen, deepseek]. **Spend $0.0497** (MEMORY.md's $0.032 is already stale — spend is growing on the per-domain key, which is the point). |
| 13/13 tests | **CONFIRMED as 6+7.** Re-ran live: `tests/test_captain_key_resolution.py` **6 passed**, `tests/test_llm_fallback.py` **7 passed** (each ~0.22 s). Combined 13/13 across the two files the §3/Phase 2 work touched. The "66/66" Phase 2 figure was **not** independently re-run here. |
| Key-source debug line not visible at INFO | **CONFIRMED.** The line exists (`logger.debug("Captain %s: LiteLLM key source=%s", ...)`) and nothing at that level appears in the journal — key routing is currently unverifiable from INFO logs. |

## 3. Cascade / timeout / budget (D8)

- `FALLBACK_CASCADES["captain"]` (`llm_fallback.py:67`): Hydrogen → groq-speed → Neon → deepseek → flash-paid. `FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/gemini-4-hydrogen"`. Matches the MEMORY.md shape-C claim.
- Per-attempt: HTTP `timeout=10` (`captain.py`, `_live_llm_consult`); CLI tier: 1 candidate, `timeout=30`. No global deadline anywhere in code. Worst case **80 s** vs the decided 70 s shape-C budget — the budget is aspirational, not enforced.
- Live datum: 10 s Hydrogen timeout on a real consult payload is marginal — it fired on 1 of 2 canary calls. The cascade caught it (groq-speed, ~1.3 s later), but every Hydrogen timeout burns 10 s before the next model is even tried.
- Pre-existing background: the old process logged a LiteLLM 408 after 20 s for `gemini-3.8-flash` at 22:20:34 (free pool timeouts, Nov 23 pattern, still present on the old cascade).

## 4. What is still unknown

- Hydrogen timeout rate on real consult payloads (n=2 is anecdotal; needs per-attempt latency logging).
- Exact stage-by-stage attribution of canary 1's ~34 s wall time (relay poll interval + HoanKiem recall suspected; not measured).
- Whether mcdvoice / printer / hoan_kiem / uncle_ho connectors have the same `capsule_dir` bug (only developer and scout were verified correct; browser_automation verified wrong).
- The "66/66" Phase 2 test figure (not re-run).
- agy Hydrogen second look: launched 2026-11-27 (log `/tmp/ada_assessment_agy.log` on bruno-home); result to be folded in if it returns before the Neon spec is written — the primary evidence above does not depend on it.

## 5. What the Neon spec step should cover (priority order)

1. **Fix the grounding wiring (the actual root cause).** Point browser_automation's captain at `services/browser_automation/.agent` (matching scout/developer); create a real `memory.md` for the domain (or make `load_capsule_context` fall back to `.agent/`); audit every domain's `capsule_dir`; add a startup assertion / test that each domain's capsule directory contains a non-empty `CAPTAIN.md` (and warn on missing `memory.md`).
2. **Fix verdict semantics.** `REQUIRES_HACKER_BUILD` as the `auto_evolve=False` default mislabels healthy inquiry answers as failures. Distinguish "cannot verify" (grounding missing) from "needs build"; surface a grounding-health field in consult results; make `auto_evolve` explicit at the AXI layer or change the default feasibility for inquiries.
3. **Enforce the D8 budget and tame the Hydrogen timeout.** Add a real global deadline across the cascade (70 s shape C); reconsider the 10 s per-attempt timeout for consult payloads (raise it, or reorder the captain cascade, or both); reconcile the client-side cascade with LiteLLM's server-side router fallbacks so the two layers don't race/dupe each other.
4. **Observability.** Raise the key-source line to INFO (or log on first use per domain per process); log which model answered each consult with per-attempt latencies; include consult latency in the result payload. Without this, the next "is it healthy?" question is unanswerable from logs alone.
5. **Commit the working tree.** §3 + Phase 2 are live only as uncommitted changes on top of a Nov 18 HEAD. Commit (or otherwise pin) them so "live at HEAD" is literally true, and add a test that the consult path loads a non-empty capsule for every domain.
6. **Correct the probe lesson in MEMORY.md** (see §1): inquiries DO call the LLM; acceptance probes must be build/spec queries because meta questions need grounding.
7. **Hygiene (separate, small).** `services/scout/core/axi_worker_relay.py:1095` constructs `DomainCaptain(domain=domain, broker=broker, repo_root=root)` without `capsule_dir`, which is a required positional — latent `TypeError` in the hacker-completion path. Also investigate why the edge restart needed a SIGKILL after a stop-sigterm timeout.

## 6. Evidence index (all read-only)

- Broker DB (read-only queries): `/home/aylons/projects/faifo/data/faifo_hub.db` — `hub_requests` rows `req_43417894afe4`, `req_7289f69d32ce` (params + `result_json`), and `req_791cacce2488`, `req_2b49c02dce96` (triage wrappers).
- Edge journal: `journalctl -u faifo-felix-edge --since 2026-11-27T22:20:00 --until 2026-11-27T22:35:00` — restart 22:22:15 (SIGKILL), Hydrogen timeout 22:24:22, operator-gate wake 22:24:23, no captain warnings for canary 1.
- Key info: `sudo -n -u aylons python3 /tmp/litellm_key_admin.py info /home/aylons/knowledge/litellm_keys/svc-browser_automation.key` — alias, models, `num_retries: 0`, fallbacks, spend 0.0497.
- Code: `services/browser_automation/connector.py:81-83, 550-579`; `services/scout/faifo/captain.py:169-250, 656-830, 1189-1420+`; `services/scout/faifo/captain_conversation.py:931-1300`; `services/scout/core/llm_fallback.py:11, 67-80, 187-216`; `services/scout/api/server.py:1546-48`; `services/developer/captain.py:58-61`.
- Tests re-run live: `tests/test_llm_fallback.py` 7 passed; `tests/test_captain_key_resolution.py` 6 passed.
- LiteLLM config: `/home/aylons/knowledge/litellm_config.yaml` lines 167-185 (Gemini 4 models, Phase 0); container restarted 21:51 UTC, config bind-mounted read-only.
- Gate **req_c49ad257cd21** is a test artifact (fetch_utc_time spec) awaiting operator dispatch — **do NOT dispatch it**.

## 7. Hydrogen second look (agy, gemini-4-hydrogen-medium, 2026-11-27 ~22:38 UTC)

Ran as a consult-grade second opinion on the findings above; full text in `/tmp/ada_assessment_agy.log` on bruno-home. It **agrees with the root-cause ranking** (grounding mismatch primary; `REQUIRES_HACKER_BUILD` as expected `auto_evolve=False` policy behavior; query-shape variance, not flapping). It adds:

- **Which model answered canary 1 — addressed by evidence already in hand, not a gap.** No Hydrogen timeout or retryable/non-retryable HTTP warning exists in the edge journal for canary 1's window, and every non-200/parse-failure path in `_live_llm_consult` logs a warning. Hydrogen (first in cascade) therefore answered canary 1 with a 200 inside 10 s. The caveat is closed: same cascade, different query shape, different outcome.
- **Silent empty grounding (new point for the spec).** `load_capsule_context()` silently loads empty strings when `CAPTAIN.md`/`memory.md` are missing instead of warning or failing a health check. The Neon spec should make this fail loud (log warning/error + surface in readiness), so an ungrounded captain can never look healthy again.
- **Dirty production tree risk (reinforces §5 item 5).** Any deploy, restart, or checkout could wipe the uncommitted §3/Phase 2 code; the full uncommitted set is listed in §2.
- **Timeout budget mismatch (reinforces §5 item 3).** Worst-case 80 s with no global deadline risks caller/broker RPC timeouts before the cascade finishes.
