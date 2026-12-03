# Phase 1 §3 — Captain key wiring (Shape A) — DRAFT for review

**Status:** APPLIED 2026-11-27 ~16:17–16:25 CST (Gustavo's go via widget). Patch live in
`/home/aylons/projects/faifo` at HEAD `3c00857`: `git apply` clean,
`py_compile` OK, `pytest tests/test_captain_key_resolution.py
tests/test_deepseek_reasoner.py` — **13 passed** live. `faifo-felix-edge`
restarted, now PID 423885, `/v1/health` 200. See "Application results"
below for the live verification and its gaps — read before treating
acceptance as fully closed.
**Date:** 2026-11-27
**Patch:** `faifo-phase1-captain-key-wiring.patch` (apply with `git apply`,
not `patch` — see the quirk note at the bottom)
**Parent plan:** `faifo-gemini-4-plan-2026-11-27.md` (Phase 1 §3). Keys from
Phase 1 are already live: opencode/scout/scout-operator/operator updated,
five per-domain keys minted, all ping-verified.

## What this one update does

One change, three files, against faifo HEAD `3c00857`:

1. **`services/scout/faifo/captain.py`** — new module-level resolver
   `resolve_captain_api_key(domain)` plus `_domain_key_file(domain)`, and a
   19-line → 2-line replacement inside `_live_llm_consult`. Resolution order:
   `LITELLM_API_KEY` env → `LITELLM_API_KEY_FILE` env → `svc-<domain>.key`
   → opencode key (loud fallback, warned once per domain per process) →
   `"sk-dummy"` (existing last resort). Resolved keys are cached in an
   in-memory dict per domain and bound explicitly per request through the
   existing per-call `Authorization` header — no shared client, no shared
   env var, so keys cannot bleed across captains in the same process
   (Neon's correction). Key values are never logged; only the source
   (`env` / `env-file` / `domain-file` / `opencode-fallback` / `dummy`)
   and the domain are, at debug level (warning for the fallback).
   Cached at first use per domain: a key file minted after first use takes
   effect on service restart.
2. **`services/developer/captain.py`** — one line: `DEVELOPER_KEY_FILE`
   repointed from `svc-bancada.key` to `svc-developer.key` (which already
   allows all three Gemini 4 models). **Note:** `DeveloperCaptain` does not
   read this constant today — the grep shows only the definition. The
   repoint is preparatory so the constant is correct when the follow-up
   wires it in; it changes no runtime behaviour by itself.
3. **`tests/test_captain_key_resolution.py`** (new) — six offline tests:
   key-file naming, env-var precedence, env-file beats domain file,
   domain file used when no env, cache returns the first key without
   re-reading, no key anywhere falls back to `"sk-dummy"`. No network, no
   LiteLLM, no key values asserted.

## The bug the tests caught

The first draft normalized domain names with `domain.replace("_", "")`,
assuming key files drop underscores. Wrong: only `hoan_kiem` →
`svc-hoankiem.key` drops one. `browser_automation` →
`svc-browser_automation.key` and `uncle_ho` → `svc-uncle_ho.key` keep
theirs. The test failed on exactly that, and the patch now uses an
explicit one-entry exception map instead of a transformation.

## Application results (2026-11-27, live)

- Applied at HEAD `3c00857` (full `3c0085753b…`). Tree was NOT clean
  beforehand: two pre-existing modified files
  (`services/scout/.agent/memory.md`, `services/scout/api/remote_viewer.py`)
  plus untracked files — untouched by this patch, still as found.
- `git apply --check` OK; `git apply` OK (patch sha256 verified identical
  after transfer); `py_compile` OK; pytest **13 passed** (6 new + 7 existing).
- Verified in the live code (not just the spec): `_live_llm_consult` L721–726
  resolves via `resolve_captain_api_key(self.domain)` and sends
  `Authorization: Bearer {api_key}` per request. The unit sets no
  `LITELLM_API_KEY` / `OPENAI_API_KEY` / `LITELLM_API_KEY_FILE` (only
  `PYTHONPATH`, host, port), so the env-precedence caveat is not live.
- Restart: `systemctl restart faifo-felix-edge`. The old process (PID 984,
  running 1d6h) logged "Shutting down" on SIGTERM then hung until systemd
  SIGKILL at the 90 s `TimeoutStopUSec` — same on the second restart below.
  Pre-existing shutdown behaviour, not caused by this patch; expect every
  edge restart to take ~90 s + startup.
- **Second restart, unattributed:** at 22:20:45 UTC a `sudo bash -s` as root
  by felix stopped the freshly restarted service (PID 421237); it was
  SIGKILLed at ~22:22:15 and came back as PID 423885, health 200. No
  matching cron/timer; `ss` probes at 22:15/22:16/22:18 as root were also
  not Felix's (this session's) commands. Other consults ran in the window
  (`req_43417894afe4` Ada, `req_7289f69d32ce` Ada, `req_c49ad257cd21`
  operator) — another Felix session is active on Faifo in parallel.
  Patch intact after it (git status re-checked).
- Acceptance probes (all assessment-only, no dispatch, no gate):
  - Ada #1 `req_e049b78009af`: COMPLETED in 25 s, REVIEWED,
    `SPEC_DELIVERED_NO_DISPATCH_REQUESTED`, `degraded_mode=false`. Its LLM
    leg demonstrably ran — 20 s `408 litellm.Timeout` on `gemini-3.8-flash`
    (the known pre-existing free-pool timeout; Phase 2's cascade reorder
    is the fix, not this patch) — then the deterministic envelope. No
    substantive answer text came back.
  - Ada #2 `req_536af175d1a8` + Scout `req_66bb66192a22` (concurrent, 1 s
    apart): BOTH COMPLETED ~7–8 s later, REVIEWED, no dispatch, no
    degraded mode, each with its own domain's envelope. No substantive
    answer text in either.
- Key-attribution evidence (spend, `/key/info`): opencode spend EXACTLY
  flat at `2.504207981` across the whole window; `svc-browser_automation`
  `0.0003555 → 0.032188725`, `svc-scout` `0.005583588 → 0.015761088`.
  Journal: **zero** "falling back to opencode key" warnings since the
  restart. Spend is landing on the per-domain keys, not the shared fallback.
  (Attribution caveat: the other actor's consults ran in the same window,
  so the domain-key deltas are not solely my probes' spend.)
- **Canary, joint §3 + Phase 2 (2026-11-27 ~16:29 CST, after the main-thread
  Phase 2 apply):** build-spec consult `req_b4c0730edac4` (spec-only
  `felix-tabs` CDP tab-lister, no dispatch, no gate): COMPLETED in 12.4 s,
  REVIEWED, `SPEC_DELIVERED_NO_DISPATCH_REQUESTED`, `degraded_mode=false`.
  First model is now `gemini-4-hydrogen` (Phase 2 live) — and it timed out
  at exactly 10 s, reproducing the main thread's canary (11.3 s, same
  Hydrogen timeout, groq-speed answered). The LLM demonstrably ran: the
  returned `spec_title` is genuinely query-specific ("CLI tool felix-tabs
  to list Chrome tabs via CDP"). But the result envelope carries no spec
  body — no analysis text, `target_files` empty, no estimate — so A1 is
  still only partly met: LLM engagement proven, substantive answer text
  not retrievable from the request record. Spend: `svc-browser_automation`
  `0.032188725 → 0.049655475` (+$0.0175, this consult's window);
  opencode still exactly flat at `2.504207981`; zero fallback warnings.
  Independent evidence alongside the main thread's canary.
- **Acceptance gap, updated after the joint canary:** the spec's "edge log
  shows `key source=domain-file`" is NOT observable as written — edge
  logging is `INFO` (`felix_edge.py:1642`) and that line is `logger.debug`.
  The spend + zero-fallback-warning evidence above is the live proof
  instead, unless the log level is changed. A1 ("Ada answers
  substantively") is now PARTLY met: the joint canary's query-specific
  `spec_title` proves the LLM ran through the domain key, but the result
  envelope carries no spec body or estimate, so the substantive answer
  text is not retrievable from the request record.

## Verification done (scratch worktree at HEAD 3c00857, real tree untouched)

- `git apply --check` exit 0; `git apply` exit 0; `python3 -m py_compile`
  on all three files OK.
- `pytest tests/test_captain_key_resolution.py tests/test_deepseek_reasoner.py`
  — **13 passed** (6 new + 7 existing).
- Quirk: GNU `patch` 2.7.6 refuses hunk 1 of this patch while `git apply`
  accepts it (verified: hunk 1 applies to a toy file under `git apply` and
  fails under `patch`). Apply with `git apply`. Not a patch defect — the
  hunk counts and context were verified byte-for-byte against the real file.

## Acceptance (after the go, live)

- Offline tests green (done above, re-run at apply time).
- Restart `faifo-felix-edge`; a real `browser_automation.consult` (Ada)
  answers substantively, and the edge log shows
  `key source=domain-file` for that domain — not `opencode-fallback`.
- A3 isolation check from the parent plan: concurrent consults from two
  captains, spend attributed to their own keys in LiteLLM, no bleed.
- Rollback: `git revert` the patch (or `git checkout --` the two files
  and delete the test), restart the service. No key or config change is
  involved, so nothing else needs reverting.

## Not in this update

- Honouring `DEVELOPER_KEY_FILE` in `DeveloperCaptain` (follow-up).
- Cascade reorder, timeouts, CLI guards — that's Phase 2, drafted
  separately in the main thread.
- Intent precedence (Phase 3) and the LLM domain (Phase 4 / D3).
