# Faifo Gemini 4 — Phase 3 draft: intent precedence at protocol level

**Status: DRAFT for Gustavo's go. Nothing here is applied.** Pure code change (no LiteLLM config, no keys, no model changes). Takes effect on the next felix-edge restart. Rollback = `git revert` + restart.

**Read first:** the plan (`faifo-gemini-4-plan-2026-11-27.md` §Phase 3, A6), the Nov 23 incident record (`ada-hydrogen-assessment-2026-11-23.md`), and the two files this touches: `services/scout/faifo/captain.py` (consult entry L1189, `_detect_defect` L467, `_deterministic_consult` L481, `_deliver_spec_only` L861, runner dispatch L1366/1378, intent_override L1406-1411, synthesize call L1511-1532) and `services/scout/faifo/captain_conversation.py` (`classify_consult_intent` L544, `_has_unnegated_word` L488, `synthesize_meaningful_verdict` L931, intent_override L954/965 and L1277).

## §0 The bug, stated exactly

On 2026-11-23 Ada's `browser_automation.consult` (req_19dc3c618258) degraded: the LLM tier was unavailable, so the deterministic fallback ran. It mis-templated a **build brief** as a defect repair: "Repair browser_automation.service". The cause was `_detect_defect` (captain.py L467-479), which substring-matches its term list against the query. The verbatim query (2521 chars, saved at `~/workspace/agent-bridge/nov23-reddit-proxy-query.txt`) contains exactly three trigger words:

- `drop` (1×, as a standalone word)
- `failure` (1×, as a standalone word)
- `kecho` (1× — matched the term `echo` as a **substring**)

**Two layers, and why both are needed:**

1. **Word boundaries alone do NOT fix the Nov 23 case.** `\becho\b` stops matching inside `kecho`, but `drop` and `failure` are standalone words in that query, so a boundary-hardened `_detect_defect` would still return True. Boundaries are a secondary defense (they stop `kecho`→`echo`, `dropdown`→`drop`, `echoes`→`echo`).
2. **Protocol-level precedence is the fix.** The query is a build brief: it carries numbered acceptance criteria (a)–(d), explicit "DECIDED" design decisions, and a "FIRST REPLY" rule — `classify_consult_intent` Rule 1 returns `BUILD_SPECIFICATION` for it (build terms are checked before defect tokens). A build brief is never a defect report, even when it mentions a past failure. The intent, classified once at the consult boundary, must be authoritative — no downstream substring heuristic may reclassify it.

That is Gustavo's Nov 24 direction ("intent precedence must be handled at protocol level, not as a one-off patch in `_detect_defect`"), implemented: typed intent first in the envelope; word-boundary hardening in `_detect_defect` is only the implementation detail.

## §1 The protocol change — typed intent, classified once, carried everywhere

### 1a. One vocabulary, one source of truth

In `captain_conversation.py`, next to `classify_consult_intent`, add:

```python
CONSULT_INTENTS = frozenset({
    "BUILD_SPECIFICATION",
    "DEFECT_DIAGNOSIS",
    "EXECUTION_REQUEST",
    "ARCHITECTURAL_CONSULT",
    "GOVERNANCE_ARBITRATION",
    "AMBIGUOUS_NEEDS_CLARIFICATION",
    "CAPABILITY_INQUIRY",
})
```

`classify_consult_intent` already returns exactly these seven strings; the frozenset exists so the envelope validation and the classifier can never drift apart.

### 1b. `consult()` gains an `intent` parameter; the envelope intent is computed at entry

`DomainCaptain.consult()` signature (captain.py L1189) gains `intent: Optional[str] = None` (after `request_kind`). At the top of `consult()`, before any intercept:

```python
envelope_intent = None
if intent is not None:
    candidate = str(intent).strip().upper()
    if candidate in CONSULT_INTENTS:
        envelope_intent = candidate
        logger.debug(f"Consult intent from envelope: {envelope_intent} (domain {self.domain})")
    else:
        logger.warning(f"Ignoring invalid envelope intent {intent!r} for domain {self.domain}; classifying instead")
if envelope_intent is None:
    envelope_intent = classify_consult_intent(query, extract_grounded_entities(query))
```

Rules: a caller-supplied intent wins **only if it is in the vocabulary**; anything else is ignored (logged, never an error to the caller — a bad intent must not fail a consult). Otherwise the intent is classified once, here, at the boundary. `classify_consult_intent` and `extract_grounded_entities` are already imported in captain.py (L37/L39); add `CONSULT_INTENTS` to that import block.

### 1c. The AXI envelope carries `intent` (callers may declare it; the server classifies when they don't)

The two connectors that call `consult()` pass the param through, reading it from the request params exactly like `request_kind` today:

- `services/browser_automation/connector.py` `handle_consult` (L559): add `intent=params.get("intent"),` to the `self.captain.consult(...)` call.
- `services/developer/connector.py` (L745): same one-line addition.

No other connector change. No change to the AXI record shape — `intent` rides in `params_json` like `request_kind` already does. Felix (the usual caller) does not have to supply it; when he doesn't, §1b classifies. When he does (e.g. an explicit "this is a build brief"), it is honored if valid.

### 1d. Threading — the envelope intent reaches the two places that currently re-derive it

- **`_deterministic_consult`** gains `intent: Optional[str] = None`. All four call sites pass the envelope intent: consult() L1366 and L1378 (`self._deterministic_consult(effective_query, intent=envelope_intent)`), and `_deliver_spec_only` L873 and L884. `_deliver_spec_only` gains the same optional `intent` param, consult() passes it through, and if a future caller omits it, `_deliver_spec_only` classifies at its own entry (same one-liner as §1b). Verify `_deliver_spec_only`'s callers at application time (today: consult() only).
- **`synthesize_meaningful_verdict`** already accepts `intent_override` (captain_conversation.py L954) and applies it at L965/L1277, and consult() already sets `intent_override` from the kind logic at L1406-1411. Change: after the existing kind block, add `if intent_override is None: intent_override = envelope_intent`. Precedence is therefore: kind-based correction (out-of-band / LLM kind evidence) first, envelope intent second, synthesize's own re-classification last. The multi-turn clarification refinement inside synthesize (staged `execute` → `EXECUTION_REQUEST`, L970+) still applies after the override, unchanged — a caller answering a parameter question is not reclassified as a build by this change.

## §2 The precedence rule — what the deterministic fallback may and may not do

`_deterministic_consult` (captain.py L481) currently does `is_defect = self._detect_defect(query)` unconditionally, and its `is_defect=True` branch returns "Repair {proc}" regardless of intent. Replace with this table, using the `intent` param (§1d):

| envelope intent | `is_defect` |
|---|---|
| `DEFECT_DIAGNOSIS` | `True` (the classifier already decided; `_detect_defect` is not consulted) |
| `BUILD_SPECIFICATION`, `EXECUTION_REQUEST`, `ARCHITECTURAL_CONSULT`, `GOVERNANCE_ARBITRATION`, `CAPABILITY_INQUIRY` | `False` (none of these is a defect report, whatever words the query contains) |
| `AMBIGUOUS_NEEDS_CLARIFICATION`, `None` | `self._detect_defect(query)` (the hardened check decides; see §3) |

The rest of `_deterministic_consult` is unchanged — its `gap_detected` computation already uses `intent == "BUILD_SPECIFICATION"`, and its defect branch still returns the "Repair …" template when a real defect is reported. The only behavioral change is that a build brief can no longer be re-templated as a repair.

## §3 `_detect_defect` hardening — word boundaries, negation-aware

Replace the substring check (captain.py L467-479) with boundary matching. The codebase already has the right primitive: `_has_unnegated_word` (captain_conversation.py L488) — word-boundary match (`\bkeyword\b`) that ignores occurrences negated by `not`/`no` within 3 words — already used by `_has_build_term` (L527-532). Add it to captain.py's import block (L30-45).

```python
def _detect_defect(self, query: str) -> bool:
    """Determines if the consultation query is reporting a bug, defect, or service failure.

    Word-boundary matching only: 'kecho' is not 'echo', 'dropdown' is not 'drop'.
    Single-word terms are negation-aware ('does not fail' is not a failure).
    """
    q_lower = (query or "").lower()
    if re.search(r"\b(?:re-spec|respec|spec\s+rejected\s+as\s+designed|no\s+build\s+dispatch|failure\s+class)\b", q_lower):
        return False
    single_word_terms = [
        "broken", "defect", "bug", "fail", "failed", "failure", "error",
        "drop", "dropped", "dropping",
        "hardcode", "hardcoded", "echo", "loop", "rejected", "degraded", "degrade",
    ]
    if any(_has_unnegated_word(query, t) for t in single_word_terms):
        return True
    multi_word_terms = [
        "not functional", "not working", "does not work", "didn't work",
        "cannot import", "import error", "not acceptable",
        "invalid xml", "bad data", "no project found", "bad file",
    ]
    return any(
        re.search(r"\b" + re.escape(phrase) + r"\b", q_lower) for phrase in multi_word_terms
    )
```

Notes:
- The re-spec guard regex at the top is **unchanged** (pre-existing patch).
- Multi-word terms use a plain phrase-boundary check, **not** `_has_unnegated_word` — several of them ("not working", "not functional", "not acceptable") begin with "not", and the negation-aware helper would skip exactly the occurrences that should match.
- The term list is unchanged (same words, same split) — only the matching is hardened. No term is added or removed in this phase.

## §4 `classify_consult_intent` Rule 2 hardening — same treatment, defense in depth

Rule 1 (build terms) already runs before Rule 2 (defect tokens), so a build brief is safe from Rule 2 today. Harden Rule 2 anyway, because the classifier is also called from `synthesize_meaningful_verdict` (L963) and from consult() entry (§1b) — a non-build query mentioning `kecho` must not become `DEFECT_DIAGNOSIS` either. In `captain_conversation.py` (L~600-615), replace the substring check:

```python
defect_tokens = ["frozen", "leak", "headlesschrome", "403", "bug", "defect",
                 "broken", "crash", "failing", "failed", "failure", "degraded",
                 "timeouterror", "syntaxerror"]
if any(_has_unnegated_word(q_str, t) for t in defect_tokens):
    return "DEFECT_DIAGNOSIS"
defect_phrases = ["cannot import", "import error"]
if any(re.search(r"\b" + re.escape(p) + r"\b", q_lower) for p in defect_phrases):
    return "DEFECT_DIAGNOSIS"
```

Token list unchanged. (`_has_phrase` in Rules 0/4 and the single-word entries of `IMPERATIVE_RUNTIME_MARKERS` stay substring for this phase — noted as a known leftover below, not changed here, because they only affect the numbered-criteria / execution-shape branch.)

## §5 What does NOT change — degraded honesty and gate suppression are untouched

- `_deterministic_consult` still returns `degraded_mode: True` + `degraded_reason` in both branches; the degraded path still reports itself as degraded, never as a successful LLM answer.
- The gate-suppression logic in consult() (`may_mint`, `effective_kind`, the Nov 9 Defect 5 guard that suppresses gate/hacker minting while degraded) is **not touched**. The intent change only selects *which template* the deterministic fallback uses (build vs repair) — never whether a gate is minted, never whether degraded mode is claimed.
- `_live_llm_consult` is **not touched**. The envelope intent reaches the verdict (via `intent_override`), not the LLM prompt. A live consult's spec still comes from the model.
- No change to the cascade, timeouts, CLI guards, keys, or LiteLLM config from Phases 0–2.

## §6 Tests (new file `tests/test_consult_intent.py`)

1. `test_detect_defect_word_boundaries` — `"kecho is the first exit option"` → False; `"the dropdown menu echoes"` → False; `"the service dropped the connection"` → True; `"it does not fail"` → False (negation); `"failure in the fetcher"` → True; `"not working after restart"` → True (multi-word phrase, not skipped by the negation helper).
2. `test_envelope_intent_build_never_defect` — `_deterministic_consult(verbatim Nov 23 query, intent="BUILD_SPECIFICATION")` → `is_defect` False, `gap_detected` True, `spec_title` starts with "Implement" (not "Repair").
3. `test_envelope_intent_defect` — `_deterministic_consult("the fetcher is broken, it crashes on start", intent="DEFECT_DIAGNOSIS")` → `is_defect` True, `spec_title` starts with "Repair".
4. `test_a6_verbatim_nov23` — full `consult()` in offline mode (`FAIFO_OFFLINE_MODE=1`) with the verbatim query from fixture `tests/fixtures/nov23_reddit_proxy_query.txt` (copy of `~/workspace/agent-bridge/nov23-reddit-proxy-query.txt`) → verdict intent `BUILD_SPECIFICATION`, `is_defect` false, no `"Repair browser_automation.service"` anywhere in the result.
5. `test_invalid_envelope_intent_ignored` — `consult(..., intent="NOT_AN_INTENT")` → classifies normally, no crash, no error to the caller.
6. `test_connector_passes_intent` — `browser_automation` `handle_consult` with `params={"query": ..., "intent": "BUILD_SPECIFICATION"}` → the captain receives it (mock `captain.consult`, assert the `intent` kwarg).

Run the full affected set afterwards: `pytest tests/test_llm_fallback.py tests/test_deepseek_reasoner.py tests/test_captain_key_resolution.py tests/developer/test_developer_sandbox.py tests/test_consult_intent.py` — expect all green (67 + new).

## §7 Acceptance

- **A6: the verbatim Nov 23 reddit-proxy query returns `BUILD_SPECIFICATION`, `is_defect=false`, no "Repair browser_automation.service"** (test 4 above, plus a live offline-mode run of the same query through the real consult path).
- Boundary tests (test 1) green; precedence tests (2, 3) green; invalid-intent test (5) green.
- All 67 existing Phase 1/2 tests still pass — no regression in keys, cascade, timeouts, or CLI guards.
- Degraded-mode and gate-suppression behavior unchanged (existing tests + the A6 run's `degraded_mode: True` in offline mode).

## §9 Application results (APPLIED 2026-11-27, Gustavo's go)

- All 14 edits applied by fail-loud script `/tmp/apply_phase3.py` (backups in `/tmp/phase3-backup-20261127/`): `captain_conversation.py` (CONSULT_INTENTS + Rule 2), `captain.py` (imports, consult intent param + envelope computation, `_detect_defect` rewrite, `_deterministic_consult` intent + table, `_deliver_spec_only` intent + forward, dispatch intent passing, intent_override default), both connectors (one line each).
- **Application-time decision (deviation from §1d):** the two `_deliver_spec_only` call sites (captain.py L937/L1030) live inside the gate-dispatch helpers, not in `consult()` — so they do **not** receive the envelope intent, and the helpers were left completely untouched (per §5: gate-suppression logic is not touched). `_deliver_spec_only` classifies at its own entry when `intent` is None, which is the same deterministic classifier on the same query, so the result is identical; only a caller-supplied intent that disagrees with the classifier would differ, and that path is the re-spec/no-dispatch path, not where the Nov 23 bug lived.
- **Tests: 74/74 pass** (67 prior + 7 new in `tests/test_consult_intent.py`: boundaries, build-never-defect, defect-intent, A6 verbatim, invalid-intent, envelope-overrides-defect-words, connector pass-through). One fix during application: the test file's broker import was `services.scout.core.axi_broker` — the real module is `services.scout.faifo.axi_broker`.
- **Committed:** `66e6c82` on branch `gemini4-phase1-2` (6 files: 4 modified + test file + fixture). The two pre-existing unrelated dirty files were left uncommitted.
- **Restart:** felix-edge restarted 23:00:51 UTC, new PID 450122, health 200 (the slow stop took ~2 min this time).
- **A6 live canary (offline mode, real consult path, temp broker DB):** verbatim Nov 23 query → `intent_classification: BUILD_SPECIFICATION`, `spec_title: "Implement Felix, reddit-proxy.aylons.com, reddit.com"`, `gap_detected: True`, `degraded_mode: True`, no "Repair browser_automation.service" anywhere. **A6 is proven live.** Note: status came back `AUTO_EVOLVED` (a hacker_task object was built for the build gap — normal auto-evolve behavior; the canary ran against a temp broker DB in a one-shot process, so nothing was dispatched anywhere).
- **Phase 3 is done.** Remaining in the plan: D3–D7 decisions, the query-echo envelope marking (separate sub-item, needs its own write-up), the captain re-architecture review, and A7 (one-week cost log).

## §8 Application (needs Gustavo's go — exact change list)

1. Edit `services/scout/faifo/captain_conversation.py`: add `CONSULT_INTENTS` (§1a); harden Rule 2 (§4).
2. Edit `services/scout/faifo/captain.py`: import `CONSULT_INTENTS` + `_has_unnegated_word`; `consult()` gains `intent` + envelope-intent computation (§1b) and the `intent_override` default (§1d); `_deterministic_consult` gains `intent` + the §2 table; `_detect_defect` rewritten (§3); `_deliver_spec_only` gains `intent` and forwards it (§1d).
3. Edit `services/browser_automation/connector.py` and `services/developer/connector.py`: pass `intent=params.get("intent")` (§1c).
4. Add `tests/test_consult_intent.py` + fixture `tests/fixtures/nov23_reddit_proxy_query.txt`; run the full set; commit on branch `gemini4-phase1-2`.
5. Restart felix-edge (same ~90 s slow-stop as before) and run the A6 offline-mode canary live.

Known leftover (not in this phase): `_has_phrase` substring matching and the single-word `IMPERATIVE_RUNTIME_MARKERS` ("open", "load", "click", "navigate") in `classify_consult_intent` — they only affect the numbered-criteria / execution-shape branch, and hardening them is a separate, smaller cleanup if it ever bites. Also not in this draft: the plan's query-echo envelope marking (`[QUERY_ECHO: …]` + `query_echo` field, raw-query fallbacks removed) — that is a separate sub-item from the Nov 23 spec, not part of intent precedence, and needs its own exact-change write-up before application.
