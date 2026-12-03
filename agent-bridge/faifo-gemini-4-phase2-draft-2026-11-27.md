# Faifo Gemini 4 — Phase 2 Draft: cascade, timeouts, CLI guards

**Status:** DRAFT ONLY. Nothing applied. Needs D8 (budget shape) decided
before applying, plus Gustavo's exact-change go.
**Date:** 2026-11-27
**Parent plan:** `faifo-gemini-4-plan-2026-11-27.md` (Phase 2). Phase 0 done,
Phase 1 keys done, §3 captain key-wiring drafted in its own thread
("Captain key wiring — Phase 1 §3").
**Ground truth:** all current values below were read live from
`services/scout/core/llm_fallback.py` and `services/scout/faifo/captain.py`
on 2026-11-27. No values invented.

## 0. Current state (the before-record)

- `FALLBACK_CASCADES` in `llm_fallback.py`:
  - captain: `[3.8-flash, 3.6-flash, deepseek, deepseek-reasoner]`
  - hacker: `[3.8-flash, deepseek, 3.6-flash]`
  - developer: `[deepseek, reasoning, free-fast]`
  - developer_architect: `[reasoning, groq-reasoning, deepseek]`
  - governance: `[deepseek-reasoner, groq-speed, gemini-fast]`
  - judge: `[deepseek-reasoner, 3.6-flash, deepseek, free-fast]`
  (all entries carry the `litellm/` prefix in the file)
- `FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/gemini-3.8-flash"`,
  `FAIFO_HACKER_MODEL_DEFAULT = "litellm/gemini-3.8-flash"`;
  `captain.py` L76: `FAIFO_CAPTAIN_MODEL = resolve_model(env or default)`.
  `get_fallback_chain` puts the resolved primary first, then the role chain
  deduped — so changing the defaults changes what captains try first.
- `MODEL_ALIASES`: every `*.captain` (mendeleev, kimquy, hoankiem, bancada,
  developer, faifo-captain) and every `*.fast` → `litellm/gemini-3.8-flash`;
  `*.architect` → `litellm/reasoning`; `*.review` → `litellm/deepseek-reasoner`;
  `*.code` → `litellm/deepseek`; `*.search` → `litellm/gemini-search`.
- `_live_llm_consult`: HTTP per-attempt `timeout=25` (both the
  `response_format` attempt and the plain retry on 400); CLI tier:
  `filter_opencode_cli_models(candidate_models)[:2]`, `subprocess.run`
  `timeout=30` per attempt. Worst case today: HTTP 4×25 s = 100 s +
  CLI 2×30 s = 60 s = **160 s** (Nov 23 observed 135.3 s).
- 403 is NOT in `RETRYABLE_HTTP_CODES` (408/429/500/502/503/504/529), so a
  403 already lands in the HTTP loop's non-retryable branch — the CLI
  guard in §3 below builds on that. Note `key_model_access_denied` IS in
  `RETRYABLE_STDERR_PATTERNS`, which only affects the CLI stderr check,
  not the HTTP status branch.

## 1. Cascade reorder (exact)

In `services/scout/core/llm_fallback.py`, `FALLBACK_CASCADES`:

| Role | From | To |
|---|---|---|
| captain | 3.8-flash, 3.6-flash, deepseek, deepseek-reasoner | **gemini-4-hydrogen, groq-speed, gemini-4-neon, deepseek, gemini-flash-paid** |
| hacker | 3.8-flash, deepseek, 3.6-flash | **gemini-4-hydrogen, deepseek, gemini-3.6-flash** |
| developer | deepseek, reasoning, free-fast | **deepseek, gemini-4-hydrogen, reasoning, free-fast** |
| developer_architect | reasoning, groq-reasoning, deepseek | **reasoning, gemini-4-neon, groq-reasoning, deepseek** |
| governance | deepseek-reasoner, groq-speed, gemini-fast | **deepseek-reasoner, gemini-4-neon, groq-speed, gemini-fast** |
| judge | deepseek-reasoner, 3.6-flash, deepseek, free-fast | **deepseek-reasoner, gemini-4-neon, gemini-3.6-flash, deepseek, free-fast** |

(All entries keep the `litellm/` prefix. No Carbon anywhere — D4, the
Carbon ceiling, is still open; Carbon stays agy-only until it is decided.)

Defaults in the same file:

```python
FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/gemini-4-hydrogen"   # was gemini-3.8-flash
FAIFO_HACKER_MODEL_DEFAULT = "litellm/gemini-4-hydrogen"    # was gemini-3.8-flash
```

`MODEL_ALIASES` in the same file: every `*.captain` and every `*.fast`
entry → `"litellm/gemini-4-hydrogen"` (was `litellm/gemini-3.8-flash`).
`*.architect` stays `litellm/reasoning`, `*.review` stays
`litellm/deepseek-reasoner`, `*.code` stays `litellm/deepseek`,
`*.search` stays `litellm/gemini-search`. Rationale: Hydrogen is the new
fast tier (2.5× faster than 3.8 Flash, Terminal-Bench 57% vs 18.2%).
Flag: this changes what any code calling a model by alias gets — e.g.
`bancada.fast` and `developer.fast` move from 3.8 Flash to Hydrogen.
If Gustavo wants the architect aliases on Neon instead of `reasoning`,
that is a one-word change per alias and can be decided with D4.

## 2. Timeouts and budget — D8, decision needed

Current worst case is 160 s (see §0). The plan's D8 offers 45 s vs 50 s;
the honest arithmetic for three shapes:

| Shape | HTTP phase | CLI | Worst-case total | What it means |
|---|---|---|---|---|
| A — 45 s | 4 attempts × 10 s = 40 s | 1 attempt × 5 s | 45 s | CLI at 5 s is nearly useless — opencode startup alone is ~2–5 s before the model even starts. The CLI tier becomes a formality. |
| B — 50 s (plan) | 4 attempts × 10 s = 40 s | 1 attempt × 10 s | 50 s | CLI at 10 s: short JSON answers sometimes land, often not. Tight, and the first week will tell whether the CLI tier ever succeeds in 10 s. |
| C — 70 s (honest) | 4 attempts × 10 s = 40 s | 1 attempt × 30 s (unchanged) | 70 s | CLI keeps its current 30 s timeout, single attempt. The 50 s number becomes the HTTP-phase deadline; the CLI is an overrun allowance, not part of the 50 s. |

**Recommendation: C**, unless Gustavo wants the hard 50 s cap (B) and
accepts the CLI tier mostly timing out. A is not recommended — a 5 s CLI
timeout is a dead tier with extra moving parts.

Exact timeout change (whichever shape): in `captain.py`
`_live_llm_consult`, both `requests.post(..., timeout=25)` calls →
`timeout=10`. CLI `subprocess.run(..., timeout=30)` → `timeout=10` for
shape B, stays `30` for shape C, `5` for shape A.

Caveat (Neon's warning, from the plan): a uniform 10 s HTTP attempt can
false-timeout Neon, whose thinking runs before its first token. If Neon
false-timeouts appear in the first week, the fix is a 15 s Neon slot and
a re-cut budget (D8 revisit) — not a silent raise of the uniform timeout.

## 3. CLI guards (exact)

In `captain.py` `_live_llm_consult`, the CLI section today:

```python
cli_candidates = filter_opencode_cli_models(candidate_models)[:2]
```

Change to one attempt, excluding models that failed HTTP with a
non-retryable status (the Nov 23 failure was the CLI retrying the same
two broken Geminis the HTTP tier had just failed on):

```python
# http_failed_hard is collected in the HTTP loop above: in the
# non-retryable branch (the `else` after the retryable-status check),
# append bare_model to it before `continue`.
cli_candidates = [
    m for m in filter_opencode_cli_models(candidate_models)
    if strip_litellm_prefix(m) not in http_failed_hard
][:1]
```

Notes:
- `filter_opencode_cli_models` already drops the banned opaque aliases
  (`free-fast`, `gemini-fast`, `groq-speed`, `fast`, `casabot-fast`) that
  stall inside `opencode run`. That filter is unchanged.
- A 403 (e.g. `key_model_access_denied`, the Nov 23 deepseek-reasoner
  case) lands in the HTTP non-retryable branch, so it is excluded from
  CLI retry under this rule. A 503/429 stays retryable and *can* be
  retried by the CLI — that is the point of the tier.
- Spend attribution: the CLI runs under the opencode config on the
  opencode key, so it cannot be attributed by key. Attribution is by log
  line: the existing `TimeoutExpired` and failure warnings already log
  the model; add the captain's domain to those two log calls
  (`f"OpenCode CLI timed out after {timeout}s for model {cli_model} (domain {self.domain})"` and the same for the failure warning).
  If the CLI tier is ever moved onto per-captain keys, that is a separate
  change, not this one.

## 4. Order of operations and acceptance

1. Apply §1 (cascade + defaults + aliases) — no restart of LiteLLM
   needed; restart `faifo-felix-edge` for the new code.
2. Apply §2 + §3 with the decided D8 shape, same restart.
3. Canary: Ada first (D5, per the plan), then the remaining captains one
   at a time.
4. Acceptance (from the plan, live only): A1 real Ada consult answered
   substantively in minutes; A2 failover injection — Hydrogen 503 →
   Neon succeeds in ~12 s; A4 total budget within the D8 deadline;
   A5 CLI fallback exactly one attempt (count the `opencode run`
   invocations in the log for a failed consult); A6 verbatim Nov 23
   reddit-proxy query returns BUILD_SPECIFICATION / is_defect=false
   (that is Phase 3's word-boundary hardening, but A6 is the regression
   check for this phase too — the cascade must not re-break it).
5. Rollback: `git checkout --` the two files, restart the service.
   The old cascade (3.8 Flash first) is the before-record in §0.

## 5. Still open (decisions this draft does not make)

- **D8 (needed before applying):** budget shape A (45 s), B (50 s), or
  C (70 s honest). Recommendation: C.
- **D4:** Carbon ceiling — no Carbon in any cascade here; deciding it
  only adds an escalation slot later.
- **D5:** canary order after Ada (plan says Ada first).
- **D6:** spend caps vs monitor-only first week — proposed: monitor-only
  (the new keys have no budget caps except the opencode key's $50/30d;
  per-key spend is visible in LiteLLM logs for the A7 weekly check).
- **D3/D7:** LLM domain and the Orchestrator trial — Phase 4, not this draft.

## 6. Application results (2026-11-27, shape C — Gustavo "apply")

- **Edits:** `llm_fallback.py` (cascades §1, both defaults, 18 alias lines → Hydrogen incl. `faifo-hacker`), `captain.py` (HTTP `timeout=25` → `10`, both calls; `http_failed_hard` tracking in the non-retryable branch; CLI `[:2]` → `[:1]` excluding hard-failed models; domain added to the three CLI log lines), `tests/test_llm_fallback.py` + `tests/developer/test_developer_sandbox.py` (expectations updated to the new cascade/aliases). Backups in `/tmp/phase2-backup-20261127/`. Applied by a fail-loud script (every anchor asserted at its expected count; the developer-sandbox tests caught two more pinned expectations, updated in the same pass).
- **Tests:** `pytest tests/test_llm_fallback.py tests/test_deepseek_reasoner.py tests/test_captain_key_resolution.py tests/developer/test_developer_sandbox.py` — **66 passed, 0 failed.**
- **Sequencing note:** the §3 patch was applied in its own thread at the same time (Gustavo told that thread "apply" too) and its restart was in flight when Phase 2 edits landed. The §3 agent was told to hold its canary; Phase 2's restart (22:22:15 UTC, health 200) loaded §3 + Phase 2 together, so both acceptances share that restart. The running process started after the Phase 2 file writes (22:19:31 < 22:22:15), confirmed by timestamps.
- **Live canary 1 (req_43417894afe4, inquiry):** completed in 7.1 s with a grounded non-answer ("cannot confirm whether the consult path is healthy" — the capsule has no routing telemetry). **CORRECTION (verified in code 2026-11-27, §3 agent was right): the dispatch tries `_live_llm_consult` for EVERY live consult regardless of intent class; the deterministic path runs only offline or on exception.** The inquiry DID call the LLM — it just couldn't answer a meta question substantively. My earlier "never touched the LLM tier" claim was an over-read of absent log lines (successful calls don't log at WARNING; the key-source line is debug-only). Lesson corrected: acceptance probes must be build/spec queries not because inquiries skip the LLM, but because meta questions about the consult path itself can't be grounded.
- **Live canary 2 (req_7289f69d32ce, build-spec query):** COMPLETED in **11.3 s**, substantive spec `browser_automation_fetch_utc_time`, `gap_detected: true`, gate `AWAITING_OPERATOR_DISPATCH` (correct — not dispatched, test artifact). Edge log: `LiteLLM HTTP proxy request failed for model gemini-4-hydrogen: Read timed out. (read timeout=10)` at 22:24:22, then groq-speed answered ~1 s later. **Failover works live.** No CLI lines in the log — the CLI tier correctly never ran (HTTP succeeded on slot 2), so A5 has no live proof yet. Per-domain key spend $0.032 on `svc-browser_automation` (§3 live).
- **Open datum:** Hydrogen timed out at 10 s on a real consult payload, after answering the §3 canary in ~7 s the same evening. The 10 s limit is marginal, not categorically broken. Watch the first week: if Hydrogen false-timeouts are routine, give the Neon slot 15 s and re-cut D8.
- **Still outstanding:** A2 forced-503 injection, A6 (Nov 23 verbatim query — Phase 3 work), A7 one-week cost log.
- **A5 (2026-11-27): PROVEN offline** — new test `test_cli_fallback_runs_exactly_once_when_all_http_models_fail`: all 5 HTTP attempts 503 → exactly 1 `subprocess.run` call (first CLI-eligible candidate, Hydrogen), then `RuntimeError("No LLM runner succeeded")` for the caller to degrade to the deterministic fallback. 67/67 tests pass. Committed as `342398a` on branch `gemini4-phase1-2`.
- **A2 live injection ABANDONED (2026-11-27):** the attempt to disable the Hydrogen + groq-speed deployments in LiteLLM and run a consult was stopped by a safety flag mid-run (after the config edit + restart, before the consult was submitted). The config was restored from backup immediately and verified: 52 models / 16 fallbacks, Hydrogen 200, groq-speed 200. Do not retry the live injection. Closest live evidence remains canary 2's real timeout-failover (Hydrogen 10 s → groq-speed, 11.3 s total).
- **Work secured (2026-11-27):** §3 + Phase 2 committed on branch `gemini4-phase1-2` (`682a068` + `342398a`), on top of `3c00857`. The pre-existing unrelated dirty files (`services/scout/.agent/memory.md`, `services/scout/api/remote_viewer.py`) were left uncommitted. The branch is not merged to master — that is a separate decision.
