# Solution Specification: Captain Cascade Resilience & Deterministic Fallback Precedence (`req_19dc3c618258`)

**Status:** Proposal for operator review (Gustavo) — **SPEC ONLY (no implementation applied)**  
**Primary Diagnostic Input:** [ada-hydrogen-assessment-2026-11-23.md](file:///home/aylons/tmp/ada-hydrogen-assessment-2026-11-23.md)  
**Target Incident:** `req_19dc3c618258` (`browser_automation.consult`, 2026-11-23 13:14:40–13:16:55 UTC, 135.3 s); recurring pattern from `req_63d14874c0c2` (2026-11-10) and `req_fe938bfc6634` (2026-11-18).

---

## 1. Per-Cause Fix Design

### Cause 1 — LLM Cascade Failure (Degraded-Mode Entry)

#### Mechanism Being Fixed
`DomainCaptain._live_llm_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L633-L756)) entered degraded mode after 135.26 s because five independent configuration and orchestration defects compounded into total cascade exhaustion:

1. **Wrong key identity:** [faifo-felix-edge.service](file:///etc/systemd/system/faifo-felix-edge.service) sets neither `LITELLM_API_KEY` nor `LITELLM_API_KEY_FILE`, so `_live_llm_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L641-L659)) fell back to `/home/aylons/knowledge/litellm_opencode.key` (`key_alias="opencode-desktop"`). That desktop key omits `deepseek-reasoner` from its allowlist (causing `403 Forbidden` in 36 ms) and overrides `router_settings.fallbacks` with only `opencode.main` / `opencode.small` / `opencode.code` (preventing LiteLLM from failing over `gemini-3.8-flash` / `gemini-3.6-flash`).
2. **Inverted timeout/retry hierarchy:** Global `router_settings.num_retries: 3` ([litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L568)) means up to **4 attempts per model group**. With `gemini-3.8-flash` at `timeout: 20` (up to 80 s) and `gemini-3.6-flash` at `timeout: 15` (up to 60 s), while `deepseek` ([litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L201-L207)) has **no explicit timeout** (LiteLLM default 600 s), `_live_llm_consult`'s client `timeout=25` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L681)) always severed the socket mid-retry before LiteLLM could fail over or return a structured error.
3. **Correlated provider ordering:** `FALLBACK_CASCADES["captain"]` ([llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L68-L73)) puts two free-tier Google AI Studio models back-to-back (`gemini-3.8-flash`, `gemini-3.6-flash`) followed by two DeepSeek models (`deepseek`, `deepseek-reasoner`), with no fast third provider (`groq-speed`, measured 437 ms in [litellm_status.json](file:///home/aylons/knowledge/litellm_status.json#L205-L212)) and no paid Gemini Flash overflow (`gemini-flash-paid`, measured 1.4 s in [litellm_status.json](file:///home/aylons/knowledge/litellm_status.json#L169-L176)).
4. **No overall cascade deadline & misleading 403 logging:** Each loop iteration got a fresh 25 s read timeout (plus a potential second 25 s call on HTTP 400 at [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L683-L689)), and HTTP 403 was logged as a "retryable status" because `"key_model_access_denied"` appears in `RETRYABLE_STDERR_PATTERNS` ([llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L127)).
5. **Redundant, misconfigured OpenCode CLI tier:** After HTTP failed, `_live_llm_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L720-L755)) invoked `opencode run --auto --model <m>` on `filter_opencode_cli_models(candidate_models)[:2]`, retrying the **exact same two broken Gemini models** against the **exact same local LiteLLM proxy** (`127.0.0.1:4000/v1`) for 30 s × 2 = 60.13 s. Worse, because it did not pass `OPENCODE_CONFIG`, OpenCode loaded [~/.config/opencode/opencode.json](file:///home/aylons/.config/opencode/opencode.json#L11-L156), which authenticates with `litellm_opencode.key` AND spawns two enabled MCP servers (`toam-procurement` and `homeassistant`) on every invocation, while `TimeoutExpired` discarded `stdout`/`stderr` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L752-L754)).

#### Proposed Changes
1. **Dedicated Captain Virtual Key (`svc-faifo-captain`):**
   - Mint a dedicated LiteLLM virtual key `svc-faifo-captain` stored at `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` (`0600`, `aylons:aylons`), matching the existing `/home/aylons/knowledge/litellm_keys/svc-*.key` service-key pattern and [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L572-L575).
   - Wire it to `faifo-felix-edge.service` via systemd drop-in `/etc/systemd/system/faifo-felix-edge.service.d/override.conf` (matching [faifo-operator-edge.service.d/override.conf](file:///etc/systemd/system/faifo-operator-edge.service.d/override.conf)):
     ```ini
     [Service]
     Environment=LITELLM_API_KEY_FILE=/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key
     ```
   - Configure `svc-faifo-captain` with:
     - `models`: `["faifo.captain", "gemini-3.8-flash", "gemini-3.6-flash", "gemini-flash-paid", "deepseek", "deepseek-reasoner", "groq-speed", "free-fast", "free-big"]`
     - `router_settings`: `{"num_retries": 0, "fallbacks": [{"faifo.captain": ["gemini-flash-paid", "deepseek", "groq-speed"]}]}`
     - *Why `num_retries: 0` + scoped `fallbacks` on `faifo.captain`?* Setting `num_retries: 0` (supported per-key, as already used by `svc-operator.key` with `num_retries: 1`) eliminates hidden 4× retry amplification inside LiteLLM. Providing a non-empty key-level `fallbacks` mapped only to `faifo.captain` prevents LiteLLM from inheriting global multi-hop `fallbacks` for direct model names (`gemini-3.8-flash`, `deepseek`, etc.), guaranteeing **exactly 1 bounded upstream attempt per client HTTP request** while keeping the L2 `faifo.captain` entrypoint available.
   - Update `_live_llm_consult` key discovery ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L641-L659)) to check `LITELLM_API_KEY`, `LITELLM_API_KEY_FILE`, then `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` *before* falling back to `litellm_opencode.key` (and honor `getattr(self, "key_file", None)` so `DeveloperCaptain`'s `DEVELOPER_KEY_FILE` is not dead code).
2. **Align LiteLLM deployment timeouts with client timeouts:**
   - In [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml):
     - Add explicit `timeout: 12` to `deepseek` (L201–207, currently unset = 600 s).
     - Add explicit `timeout: 8` to `groq-speed` (L104–111, currently unset).
     - Tighten `gemini-3.8-flash` from `20` → `10` (L114–131), `gemini-3.6-flash` from `15` → `10` (L134–151), and `gemini-flash-paid` from `20` → `10` (L156–165).
     - Keep `deepseek-reasoner` deployment `timeout: 60` for long reasoning callers, and pass a per-request `"timeout": upstream_timeout` parameter from `_live_llm_consult` (LiteLLM honors request-level `timeout` caps) so captain consults cap `deepseek-reasoner` at 12 s without breaking heavy reasoning callers (`bancada.architect`, `uncleho.reasoning`).
3. **Provider-diverse captain cascade + explicit per-model & total wall-clock budget:**
   - Reorder `FALLBACK_CASCADES["captain"]` ([llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L68-L73)) for immediate cross-provider failover:
     ```python
     "captain": [
         "litellm/gemini-3.8-flash",   # Tier 1: free Gemini Flash (10s upstream / 12s client)
         "litellm/deepseek",           # Tier 2: fast cross-provider DeepSeek V4 Flash (10s / 12s)
         "litellm/groq-speed",         # Tier 3: ultra-fast Groq fallback (8s / 10s)
         "litellm/gemini-flash-paid",  # Tier 4: paid Gemini Flash overflow (10s / 12s)
         "litellm/deepseek-reasoner",  # Tier 5: deep reasoning fallback (only if budget remains)
     ]
     ```
     *(Note: If Gustavo prefers keeping `gemini-3.6-flash` or excluding paid overflow, see Section 7 Open Question 4; the budget math holds with any 4-slot diverse ordering.)*
   - Add per-model HTTP timeout map + hard overall cascade deadline `CAPTAIN_LLM_TOTAL_BUDGET_SEC = 45.0` (configurable via env) in `_live_llm_consult`:
     - Use `timeout=(3.0, min(model_read_timeout, remaining_budget))` so connect hangs fail in 3 s and total HTTP duration can never exceed 45 s.
     - Stop starting new attempts if `remaining_budget < 3.0`.
     - Distinguish HTTP `401`/`403` in logging as a **configuration/allowlist error** (still continuing the cascade to try other models, but not mislabeled "retryable status").
4. **Disable OpenCode CLI fallback by default & eliminate duplicate-model retries:**
   - Gate the OpenCode CLI fallback block ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L720-L755)) behind `FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=1` (default **`0` / disabled**).
   - Rationale: `_live_llm_consult` is a single-turn JSON classification/analysis call (Captains are read-only and do not edit files during consult). Spawning `opencode run` calls the exact same `http://127.0.0.1:4000/v1` LiteLLM proxy with added Node + MCP startup latency and zero independent transport path.
   - When `FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=1` is explicitly enabled:
     - Track `http_failed_models: set[str]` and exclude every model that already failed over HTTP from `cli_candidates` (eliminates retrying broken models).
     - Cap to `[:1]` attempt with `timeout=min(15.0, remaining_budget)` inside the shared deadline.
     - Pass a dedicated MCP-free `OPENCODE_CONFIG=/home/aylons/knowledge/opencode/faifo-captain.json` pointing to `svc-faifo-captain.key`.
     - Capture and log `(e.stderr or e.stdout or "")[:300]` on `subprocess.TimeoutExpired`.

#### Alternatives Considered & Rejected
- **Patching `litellm_opencode.key` in place (adding `deepseek-reasoner` + captain fallbacks):** Rejected because `opencode-desktop` is a personal interactive key with a $50/30d budget cap and desktop `opencode.*` fallback overrides. Coupling production `faifo-felix-edge.service` to it violates the per-service virtual key isolation documented in [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L572-L575) and risks future drift when interactive OpenCode settings change.
- **Relying exclusively on LiteLLM server-side fallbacks via a single L2 alias (`faifo.captain`) with `num_retries: 1`:** Considered and deferred for this fix. While clean in principle, `DomainCaptain._live_llm_consult` and existing tests ([test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py#L122-L181)) implement and assert client-side model cascading with per-model visibility in `faifo-felix-edge` journal logs. Using client-side cascade with `num_retries: 0` avoids double-orchestration (client retries × server retries × server fallbacks) while preserving full per-model observability and test compatibility.
- **Raising client `timeout` from 25 s to 90 s to outlast `num_retries: 3 × 20 s`:** Rejected — a 90 s per-model timeout would turn a multi-provider outage into a >4-minute stall and make AXI consult latency unacceptable.

---

### Cause 2 — Defect Mis-Templating in Deterministic Fallback

#### Mechanism Being Fixed
When `_live_llm_consult` fails, `DomainCaptain._deterministic_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L401-L459)) executes:
- L404 calls `self._detect_defect(query)` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L387-L399)), which runs a raw substring scan (`term in q_lower`) across 27 terms with no word boundaries (`'echo'` matched `"kecho"`, `'drop'` matched `"drop each fetch as raw files"`, `'fail'`/`'failure'` matched parenthetical history `"(the Nov 23 failure was...)"`).
- L406 calls `classify_consult_intent(query, extracted)`, which correctly returns `"BUILD_SPECIFICATION"`.
- L409 branches `if is_defect:` and returns early (L426–438) **without consulting `intent`**, hardcoding `is_defect=True`, `spec_title=f"Repair {proc_label}"` (`"Repair browser_automation.service"`), and `analysis="Defect diagnosed in ..."`.
- Two additional latent bugs in the non-defect fallback path would surface once `is_defect` is fixed:
  1. L446 sets `analysis = f"Evaluated query {format_query_echo(query, 120)} for domain '{self.domain}'."`, which matches `_validate_meaningful_verdict`'s boilerplate regex `r"^Evaluated query .* for domain"` ([captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L868)), causing `_validate_meaningful_verdict` to overwrite `diagnosis_or_critique` with non-degraded text (`"Ground-truth architectural analysis..."`) and **erasing Nov 9 degraded-mode honesty**.
  2. L457 hardcodes `target_files = [f"services/{self.domain}/core/probes.py"]` (a Scout-only path) and L454 sets `spec_title = f"Implement {ent_label}"` where `ent_label` includes caller persona names (`"Felix, reddit-proxy.aylons.com, reddit.com"`).
- In the shared hierarchy, `DeveloperCaptain._deterministic_developer_consult` ([services/developer/captain.py](file:///home/aylons/projects/faifo/services/developer/captain.py#L410-L606)) inherits `_detect_defect`, uses an ad-hoc `is_build_brief` keyword list instead of `classify_consult_intent`, and branches `elif is_defect:` at L482 and L552 ahead of `EXECUTION_REQUEST` and domain procedure routing.

#### Proposed Changes
1. **Harden `DomainCaptain._detect_defect` (shared base class, [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L387-L399)):**
   - Replace raw substring scanning with compiled `\b...\b` word-boundary regexes split into high-confidence defect indicators and contextual runtime-failure predicates (removing bare `"echo"`, `"drop"`, `"loop"`, `"rejected"`, `"fail"`, `"failure"` from unconditional triggers). Full pattern specification is in Section 4.
2. **Enforce intent-first precedence in `DomainCaptain._deterministic_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L401-L459)):**
   - Route on `intent` first:
     1. `EXECUTION_REQUEST` → never defect-templated; returns `is_defect=False`, `gap_detected=False`, clean subject `spec_title` so the Nov 18 execution terminus produces `CANNOT_EXECUTE` + inert `build_offer` (or `recommended_procedure`).
     2. Explicit build request (`_is_explicit_build_request(query, extracted)` or `intent == "BUILD_SPECIFICATION"` with `not is_defect`) → returns honest degraded BUILD payload (`is_defect=False`, `gap_detected=True`, extracted build subject in `spec_title`, degraded-honest `analysis`, `target_files=[f"services/{self.domain}/"]`).
     3. Genuine defect (`intent == "DEFECT_DIAGNOSIS"` or (`is_defect` and not explicit build request)) → retains the existing defect repair template (`is_defect=True`, `gap_detected=True`, `spec_title=f"Repair {proc_label}"`).
     4. Inquiries / architectural / governance (`CAPABILITY_INQUIRY`, `ARCHITECTURAL_CONSULT`, `GOVERNANCE_ARBITRATION`) → `is_defect=False`, `gap_detected=False` (unless explicit missing-capability keyword without existing procedure), honest degraded inquiry analysis.
3. **Add deterministic subject extraction & degraded-honest analysis:**
   - Add `_extract_spec_subject(query, extracted, domain)` to extract explicit request headers (`TOOL REQUEST — ...`, `BUILD REQUEST: ...`, `SUBJECT: ...`, `Build specification for ...`) before falling back to non-persona entities (excluding caller/captain names like `"Felix"`, `"Ada Lovelace"`, `"Santos Dumont"`, `"Uncle Ho"`).
   - Emit non-boilerplate degraded analysis explicitly disclosing LLM unavailability (preserving Nov 9 degraded honesty through `_validate_meaningful_verdict`).
   - Replace the bogus `core/probes.py` default target in `_deterministic_consult` with `[f"services/{self.domain}/"]` (when `gap_detected=True`) or `[]` (when `gap_detected=False`), keeping legacy `core/probes.py` recognition in `captain.py` L956 & L1743 for backward compatibility with older DB rows.
4. **Align `DeveloperCaptain._deterministic_developer_consult` ([services/developer/captain.py](file:///home/aylons/projects/faifo/services/developer/captain.py#L410-L606)):**
   - Compute `intent = classify_consult_intent(query, extracted)`.
   - Guard against `intent == "EXECUTION_REQUEST"` (or `suppress_prj_write=True`) before any `elif is_defect:` branch so execution requests never set `gap_detected=True` or mis-template as defects.
   - Align `is_build_brief` with the shared `_is_explicit_build_request` helper so explicit build/tool requests take precedence over `is_defect`, while genuine Tasker defect reports (which lack build headers) continue hitting the Tasker RCA branch.

#### Alternatives Considered & Rejected
- **Purely replacing `if is_defect:` with `if intent == "DEFECT_DIAGNOSIS":` without hardening `_detect_defect` or handling `probe`-named defects:** Rejected. Empirical verification against existing unit tests shows `classify_consult_intent` returns `BUILD_SPECIFICATION` on `"scout.probe.verify_sheath failed in production: returned bad data and drops arguments"` ([test_captain_responsiveness.py](file:///home/aylons/projects/faifo/tests/test_captain_responsiveness.py#L160), because `_has_unnegated_word(query, "probe")` matches inside the dotted procedure name, while [test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py#L140) pins `classify_consult_intent("scout.probe.verify_sheath") == "BUILD_SPECIFICATION"`) and returns `BUILD_SPECIFICATION` / `CAPABILITY_INQUIRY` on the two Tasker defect tests ([test_captain_responsiveness.py](file:///home/aylons/projects/faifo/tests/test_captain_responsiveness.py#L40-L102)). Combining hardened `_detect_defect` with explicit-build-header precedence fixes all false positives with zero test regressions.
- **Word boundaries alone without intent precedence:** Rejected. Word boundaries eliminate `'echo'` in `"kecho"`, but a build specification that legitimately uses the whole word `"broken"` or `"failed"` in its motivation section (e.g., `"TOOL REQUEST — build proxy because direct scraping is broken"`) would still be mis-templated as `"Repair browser_automation.service"` without intent precedence.

---

### Cause 3 — Gate Suppression While Degraded (INTENTIONAL — PRESERVE UNCHANGED)

#### Behavior Preserved End-to-End
The Nov 9 "Defect 5" guard in `DomainCaptain.consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1361-L1366), [L1484–L1485](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1484-L1485), [L1496–L1503](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1496-L1503)) is **intentional safety behavior and MUST NOT be altered**:
- When `is_degraded and not is_offline_flag and not self.runner_fn`:
  - Gate dispatch (`operator.gate_dispatch`) and Hacker summoning (`summon_hacker`) are suppressed (`gate_req_id=None`, `hacker_task=None`, `needs_evolution=False`).
  - `gate_status` is set to `"DEGRADED_LLM_UNAVAILABLE"` and `status` to `"REVIEWED"`.
  - `gap_detected` remains `True` for degraded `BUILD_SPECIFICATION` asks (documented Nov 9 semantics; pinned by `test_degraded_build_brief_suppresses_gate` in [test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py#L321-L337) and `test_degraded_mode_true_whenever_deterministic_fallback_runs` in [test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py#L330-L366)).

#### Conflict Check & Transparency Note
- **Zero conflicts in this spec:** Cause 1 reduces degraded-mode entry frequency; Cause 2 ensures that if degraded mode is entered during a `BUILD_SPECIFICATION` consult, the returned response has the true intent, true build subject, `is_defect=False`, and honest degraded disclosure — while Cause 3 continues suppressing gate minting with `gate_status="DEGRADED_LLM_UNAVAILABLE"` and `gap_detected=True`.
- **Latent interaction flagged for awareness (NOT modified in this spec):** `sync_unbridged_consults` ([dispatcher.py](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py#L1046-L1121)) queries `procedure = 'scout.captain_consult'` and bridges `gap_detected=True` rows even when `gate_status="DEGRADED_LLM_UNAVAILABLE"` (explicitly asserted in `test_dispatcher_bridges_build_but_not_execution_consults`, [test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py#L537-L561)). It does not affect `browser_automation.consult`, and this spec leaves `sync_unbridged_consults` untouched to preserve existing regression tests.

---

## 2. Exact Files and Services Touched

### Repository Code
| File | Functions / Line Regions | Change Summary |
|---|---|---|
| [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py) | `FALLBACK_CASCADES["captain"]` (L68–73); new `CAPTAIN_MODEL_TIMEOUTS` & `CAPTAIN_LLM_TOTAL_BUDGET_SEC` constants; `RETRYABLE_STDERR_PATTERNS` (L106–128) | Reorder captain cascade for cross-provider diversity (`gemini-3.8-flash` → `deepseek` → `groq-speed` → `gemini-flash-paid` → `deepseek-reasoner`); define per-model upstream/client timeouts; remove `"key_model_access_denied"` from retryable pattern classification (or expose explicit `is_auth_or_allowlist_error` helper). |
| [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py) | `_detect_defect` (L387–399), `_deterministic_consult` (L401–459), new helpers `_is_explicit_build_request` & `_extract_spec_subject` | Replace substring defect scan with compiled word-boundary patterns; enforce intent-first precedence; emit honest non-boilerplate degraded analysis & subject-grounded `spec_title`; replace `core/probes.py` target with `services/{domain}/` (or `[]`). |
| [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py) | `_live_llm_consult` (L633–756) | Prioritize `svc-faifo-captain.key` (and `self.key_file` if set) before `litellm_opencode.key`; enforce per-model `(connect, read)` timeout + overall 45 s wall-clock deadline + request-level `timeout` param; log 401/403 as allowlist/auth errors; disable OpenCode CLI tier by default (`FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=0`); when enabled, exclude `http_failed_models`, pass dedicated `OPENCODE_CONFIG`, cap to 1 attempt / remaining budget, and log `TimeoutExpired` stderr. |
| [services/scout/faifo/captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py) | `synthesize_meaningful_verdict` degraded branch (L1243–1272); `_validate_meaningful_verdict` (L867–900) | Ensure production degraded verdicts (`degraded_mode=True and not is_offline_test`) always retain degraded-availability notice in `diagnosis_or_critique` and never get scrubbed into fake "Ground-truth architectural analysis" text; preserve `intent=BUILD_SPECIFICATION` and `feasibility` cleanly. |
| [services/developer/captain.py](file:///home/aylons/projects/faifo/services/developer/captain.py) | `DeveloperCaptain.__init__` (L50–69); `_deterministic_developer_consult` (L410–606) | Wire `self.key_file = DEVELOPER_KEY_FILE` (or inherit env key when set); use `classify_consult_intent` + `_is_explicit_build_request` so `EXECUTION_REQUEST` and explicit build briefs take precedence over `elif is_defect:`; return `is_defect` and `spec_title` consistently. |

### Tests
| File | Scope |
|---|---|
| [tests/test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py) | Update pinned `FALLBACK_CASCADES["captain"]` expectations (L50–56, L79–84); add bounded-timeout cascade, 503/timeout failover, 403 allowlist logging, and no-repeated-CLI-model tests. |
| [tests/test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py) | Keep all existing X1–X10 and Defect-5 tests green; add degraded-window build-swallow test (verbatim `req_19dc3c618258` shape) verifying honest degraded BUILD + suppressed gate. |
| [tests/test_captain_responsiveness.py](file:///home/aylons/projects/faifo/tests/test_captain_responsiveness.py) | Keep all 5 existing defect/workflow tests green; add word-boundary false-positive tests (`kecho`, `drop`, prose `failure`) and `DeveloperCaptain` degraded build-vs-defect tests. |
| [tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py) | Keep all Nov 9 envelope/W7 tests green; add degraded honesty assertion confirming degraded `BUILD_SPECIFICATION` analysis is never overwritten with boilerplate. |

### External Configs, Keys, and Systemd Units (Outside Git Repo)
| Path / Service | Change Summary |
|---|---|
| `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` *(NEW)* | Dedicated LiteLLM virtual key (`key_alias="svc-faifo-captain"`, mode `0600`, `aylons:aylons`) minted via `POST http://127.0.0.1:4000/key/generate`. |
| [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml) | Add explicit `timeout: 12` to `deepseek` (L201–207) and `timeout: 8` to `groq-speed` (L104–111); tighten `gemini-3.8-flash` (L114–131), `gemini-3.6-flash` (L134–151), and `gemini-flash-paid` (L156–165) timeouts to `10`; optionally add L2 alias `faifo.captain: gemini-3.8-flash` under `router_settings.model_group_alias` (L576–604). |
| `/etc/systemd/system/faifo-felix-edge.service.d/override.conf` *(NEW)* | Set `Environment=LITELLM_API_KEY_FILE=/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` (and `Environment=FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=0`). |
| `/home/aylons/knowledge/opencode/faifo-captain.json` *(NEW, only if CLI tier retained)* | Dedicated MCP-free OpenCode config pointing `apiKey` to `{file:/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key}` and declaring all cascade models. |
| **Services restarted:** | `docker restart litellm` (for `litellm_config.yaml` reload), `systemctl daemon-reload && systemctl restart faifo-felix-edge.service`. *(No restart needed for `faifo-operator-edge`, `faifo-worker-relay`, `faifo-printer`, or `faifo-argon-worker`.)* |

---

## 3. Timeout and Key Budget Arithmetic for the Cascade

### Key Strategy & Allowlist Coverage
- **Strategy:** Dedicated service virtual key `svc-faifo-captain` at `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key`, injected into `faifo-felix-edge.service` via systemd drop-in (`LITELLM_API_KEY_FILE`).
- **Key parameters (via LiteLLM `POST /key/generate`):**
  ```json
  {
    "key_alias": "svc-faifo-captain",
    "models": [
      "faifo.captain",
      "gemini-3.8-flash",
      "gemini-3.6-flash",
      "gemini-flash-paid",
      "deepseek",
      "deepseek-reasoner",
      "groq-speed",
      "free-fast",
      "free-big"
    ],
    "metadata": {
      "service": "faifo-felix-edge",
      "owner": "faifo",
      "managed_by": "captain-cascade-spec"
    },
    "router_settings": {
      "num_retries": 0,
      "fallbacks": [
        {"faifo.captain": ["gemini-flash-paid", "deepseek", "groq-speed"]}
      ]
    }
  }
  ```
- **Allowlist completeness proof:**

| Model in Cascade / Tier | Transport | In `svc-faifo-captain` `models`? | In `litellm_config.yaml`? |
|---|---|---|---|
| `gemini-3.8-flash` | HTTP Tier 1 | Yes | Yes (L114–131) |
| `deepseek` | HTTP Tier 2 | Yes | Yes (L201–207) |
| `groq-speed` | HTTP Tier 3 | Yes | Yes (L104–111) |
| `gemini-flash-paid` | HTTP Tier 4 | Yes | Yes (L156–165) |
| `deepseek-reasoner` | HTTP Tier 5 (if budget remains) | Yes | Yes (L210–217) |
| `gemini-3.6-flash` | Custom `primary_model` / legacy callers | Yes | Yes (L134–151) |
| `faifo.captain` | Optional L2 alias | Yes | Yes (added under `model_group_alias`) |
| CLI tier (if enabled) | `opencode run` via `faifo-captain.json` | Yes (same key; only non-HTTP-attempted allowlisted models) | Yes (same proxy) |

### Worst-Case Time Budget Arithmetic

**Invariant enforced:** For every HTTP step, `client_read_timeout = upstream_timeout + 2.0 s` and `LiteLLM server attempts = 1 + num_retries = 1` (`num_retries=0` on `svc-faifo-captain`), so LiteLLM always finishes and returns a structured 408/503 before the client cuts the socket. A hard wall-clock deadline (`CAPTAIN_LLM_TOTAL_BUDGET_SEC = 45.0 s`) caps every remaining call via `effective_read_timeout = min(model_read_timeout, remaining_budget)`.

#### Mode A — Recommended Default (`FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=0`)

| Step | Model | Provider | LiteLLM `num_retries` | Upstream Timeout | Client `(connect, read)` | Worst-Case Elapsed | Cumulative Elapsed |
|---|---|---|---|---|---|---|---|
| 1 | `gemini-3.8-flash` | Google AI Studio (free) | 0 (1 try) | 10.0 s | `(3.0, 12.0)` s | 12.0 s | 12.0 s |
| 2 | `deepseek` | DeepSeek (`deepseek-v4-flash`) | 0 (1 try) | 10.0 s | `(3.0, 12.0)` s | 12.0 s | 24.0 s |
| 3 | `groq-speed` | Groq (`gpt-oss-120b/20b`) | 0 (1 try) | 8.0 s | `(3.0, 10.0)` s | 10.0 s | 34.0 s |
| 4 | `gemini-flash-paid` | Google AI Studio (paid) | 0 (1 try) | 10.0 s | `(3.0, 11.0)` s *(capped by 45 s budget)* | 11.0 s | **45.0 s** |
| 5 | `deepseek-reasoner` | DeepSeek R1 | 0 (1 try) | 12.0 s | *Skipped when `remaining < 3.0 s` (reached if earlier steps fail fast with 503/429 in <2 s)* | 0.0 s *(or ≤14.0 s on fast-fail)* | **≤ 45.0 s** |
| CLI | *(Disabled by default)* | — | — | — | — | 0.0 s | **45.0 s** |

- **Old worst-case (incident `req_19dc3c618258`):** `25.05 + 25.02 + 25.02 + 0.04 + 30.06 + 30.07 = 135.26 s` (and all 4 providers were not even independent).
- **New worst-case (every single provider hangs simultaneously):** **`45.0 s`** (3× faster fail-to-degraded ceiling).
- **Typical single-provider outage (e.g., Google AI Studio 503 like Nov 23):** Step 1 returns 503 in ~1–10 s → Step 2 (`deepseek`, 0.65 s) or Step 3 (`groq-speed`, 0.44 s) succeeds in **~2–12 s total**, **never entering degraded mode**.
- **HTTP 400 `response_format` fallback ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L683-L689)):** Uses `min(model_read_timeout, remaining_budget)` and only retries if `remaining_budget >= 3.0 s`, so it cannot breach the 45 s ceiling.

#### Mode B — Opt-In CLI Fallback Enabled (`FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=1`)

| Phase | Models Allowed | Retries | Budget Cap | Cumulative Worst-Case |
|---|---|---|---|---|
| HTTP Cascade (Steps 1–4) | `gemini-3.8-flash`, `deepseek`, `groq-speed`, `gemini-flash-paid` | 0 | 35.0 s *(reserved 10 s for CLI)* or shared 45.0 s | ≤ 35.0 s |
| OpenCode CLI Tier | `filter_opencode_cli_models(candidate_models)` **minus `http_failed_models`**, sliced `[:1]` (e.g., `litellm/deepseek-reasoner` if not yet tried over HTTP, else **0 models → skipped**) | 0 | `min(15.0, remaining_budget)` | **≤ 45.0 s** *(strictly bounded; 0 repeated models)* |

---

## 4. Ordering Fix for `_detect_defect` vs. Intent Classification

### Why Both Word-Boundary Hardening AND Intent Precedence Are Required
- **Word boundaries + phrase precision alone** stop `'echo'` in `"kecho"` and `'drop'` in `"drop each fetch"`, but fail if a build spec naturally states *"build X because Y is broken"*.
- **Intent precedence alone** stops `req_19dc3c618258` (`BUILD_SPECIFICATION`), but would regress existing defect tests where `classify_consult_intent` returns `BUILD_SPECIFICATION` (e.g., `"scout.probe.verify_sheath failed in production..."` due to `probe` inside a dotted name) or `CAPABILITY_INQUIRY` (interrogative Tasker defect question).
- **Combining both** cleanly separates genuine defect reports from build specs and execution requests with zero test regressions.

### Step 1 — Hardened `DomainCaptain._detect_defect(self, query: str) -> bool`
Replace the raw substring scan at [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L387-L399) with compiled, word-boundary regular expressions:

```python
_DEFECT_NEGATION_PAT = re.compile(
    r"\b(?:re-spec|respec|spec\s+rejected\s+as\s+designed|no\s+build\s+dispatch|failure\s+class)\b",
    re.IGNORECASE,
)

# High-confidence defect indicators (word-bounded; removes bare 'echo', 'drop', 'loop', 'rejected', 'fail', 'failure')
_DEFECT_STRONG_PAT = re.compile(
    r"\b(?:"
    r"broken|defect|bug|"
    r"not\s+functional|not\s+working|does\s+not\s+work|didn't\s+work|"
    r"cannot\s+import|import\s+error|invalid\s+xml|bad\s+data|no\s+project\s+found|bad\s+file|"
    r"hardcod(?:e|ed|es)\s+(?:app|filter|to)|"
    r"drops?\s+(?:say|text)?\s*arguments?|dropping\s+(?:say|text)?\s*arguments?|"
    r"echo(?:ing)?\s+in\s+a\s+loop|not\s+acceptable|"
    r"frozen\s+(?:chrome|chromium|firefox)?\s*renderer|leaking\s+headlesschrome"
    r")\b",
    re.IGNORECASE,
)

# Contextual runtime-failure predicates (word-bounded; prevents bare prose noun 'failure' or 'failover' from matching)
_DEFECT_RUNTIME_PAT = re.compile(
    r"\b(?:"
    r"failed\s+in\s+production|is\s+failing|failing\s+with|failed\s+with|"
    r"returning\s+(?:403|500|502|503|504|errors?)|"
    r"service\s+(?:failure|degraded|down)|degraded\s+behavior|"
    r"traceback|unhandled\s+exception"
    r")\b",
    re.IGNORECASE,
)
```

`_detect_defect(query)` returns `False` if `_DEFECT_NEGATION_PAT` matches; otherwise `bool(_DEFECT_STRONG_PAT.search(q) or _DEFECT_RUNTIME_PAT.search(q))`.

### Step 2 — Explicit Build-Header Helper (`_is_explicit_build_request`)
Add a shared helper on `DomainCaptain` (also usable by `DeveloperCaptain`):

```python
_EXPLICIT_BUILD_HEADER_PAT = re.compile(
    r"\b(?:"
    r"tool\s+request|build\s+request|build\s+specification|build\s+brief|"
    r"build\s+procedure|create\s+(?:a\s+new\s+)?(?:\w+\s+)?procedure|new\s+procedure|"
    r"add\s+capability|acceptance\s+criteria|live\s+acceptance|"
    r"register\s+this\s+as\s+procedure"
    r")\b",
    re.IGNORECASE,
)
```

`_is_explicit_build_request(query, extracted)` returns `True` if `_EXPLICIT_BUILD_HEADER_PAT.search(query)` OR `len(numbered_criteria) >= 2` (excluding imperative runtime steps, matching `classify_consult_intent` Rule 1).

### Step 3 — Exact Precedence Inside `DomainCaptain._deterministic_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L401-L459))

```text
1. Compute:
     extracted = extract_grounded_entities(query)
     intent    = classify_consult_intent(query, extracted)
     is_defect = self._detect_defect(query)
     is_explicit_build = self._is_explicit_build_request(query, extracted)
     subject   = self._extract_spec_subject(query, extracted)

2. Branch in strict order:
   (A) intent == "EXECUTION_REQUEST":
       -> Return degraded non-defect execution payload:
          is_defect=False, gap_detected=False, spec_title=subject,
          target_files=[], degraded_mode=True, honest degraded analysis.
          (Downstream consult() routes to Nov 18 CANNOT_EXECUTE / procedure match.)

   (B) is_explicit_build OR (intent == "BUILD_SPECIFICATION" and not is_defect):
       -> Return honest degraded BUILD payload:
          is_defect=False, gap_detected=True,
          spec_title=f"Implement {subject}",
          target_files=[f"services/{self.domain}/"],
          degraded_mode=True, degraded_reason=...,
          analysis="Degraded deterministic fallback (...): live LLM triage was unavailable to evaluate build specification for '<subject>' ([QUERY_ECHO: ...]). Retry once live LLM routing recovers before dispatching implementation."
          (Downstream consult() keeps gap_detected=True and suppresses gate via Cause 3!)

   (C) intent == "DEFECT_DIAGNOSIS" OR is_defect:
       -> Existing defect repair template:
          Match failing_proc against broker procedures using word boundaries (\b...\b),
          fallback proc_label = failing_proc or f"{self.domain}.service",
          is_defect=True, gap_detected=True, spec_title=f"Repair {proc_label}",
          target_files=[f"services/{self.domain}/"].

   (D) All other intents (CAPABILITY_INQUIRY, ARCHITECTURAL_CONSULT, GOVERNANCE_ARBITRATION, etc.):
       -> has_explicit_gap_kw = word-boundary check for ("probe", "missing", "implement", "build", "create procedure", "new procedure")
       -> gap_detected = bool(has_explicit_gap_kw and not self._procedure_exists(query))
       -> is_defect=False, spec_title=f"Implement {subject}" if gap_detected else None,
          target_files=[f"services/{self.domain}/"] if gap_detected else [],
          honest degraded analysis (does NOT start with "Evaluated query ").
```

### Step 4 — Empirical Verification Matrix (All Incident & Existing Test Cases)

| Case | `classify_consult_intent` | Hardened `_detect_defect` | `_is_explicit_build_request` | Selected Branch | Outcome |
|---|---|---|---|---|---|
| `req_19dc3c618258` (Reddit proxy `TOOL REQUEST`, has `kecho`, `drop`, `Nov 23 failure`) | `BUILD_SPECIFICATION` | `False` | `True` (`TOOL REQUEST`, `LIVE ACCEPTANCE`) | **(B) Degraded Build** | `is_defect=False`, `spec_title="Implement reddit-proxy.aylons.com..."`, `gap_detected=True`, `gate_status="DEGRADED_LLM_UNAVAILABLE"`, `gate_req_id=None` |
| `req_19dc3c618258` mutated to also say `"reddit.com is broken"` | `BUILD_SPECIFICATION` | `True` | `True` | **(B) Degraded Build** | Explicit build header still wins over prose defect word |
| `req_63d14874c0c2` (Nov 10 Amazon account-history registration) | `BUILD_SPECIFICATION` | `False` | `True` (`register this as procedure`, numbered criteria) | **(B) Degraded Build** | Honest degraded build; no `"Repair browser_automation.service"` |
| `req_fe938bfc6634` (Nov 18 Menards lookup with `kecho`) | `EXECUTION_REQUEST` | `False` | `True` | **(A) Execution** | `is_defect=False`, `CANNOT_EXECUTE` terminus; no `"Repair browser_automation.service"` |
| `test_scout_domain_captain_diagnoses_defects_and_prepares_repair` (`"scout.probe.verify_sheath failed in production: returned bad data and drops arguments"`) | `BUILD_SPECIFICATION` *(via `probe`)* | `True` (`failed in production`, `bad data`, `drops arguments`) | `False` | **(C) Defect** | `is_defect=True`, `gap_detected=True`, `"Repair ..."` — **regression preserved** |
| `test_incident_1_ada_lovelace_opinionroute_field_report` (frozen Chrome renderer, leaking HeadlessChrome) | `DEFECT_DIAGNOSIS` | `True` | `False` | **(C) Defect** | `DEFECT_DIAGNOSIS` — **regression preserved** |
| `test_developer_captain_diagnoses_tasker_defect_and_delivers` (`developer.tasker_generate is broken... drops Say arguments`) | `BUILD_SPECIFICATION` *(via `scaffold`/`hand-build`)* | `True` (`broken`, `drops Say arguments`) | `False` | **Developer Tasker Defect** | `RESOLVED_AND_DELIVERED` + `speak-felix.prj.xml` — **regression preserved** |
| `test_developer_captain_answers_inquiry_without_auto_evolve` (`Can tasker_generate produce... Say action is dropping text arguments.`) | `CAPABILITY_INQUIRY` | `True` (`dropping text arguments`) | `False` | **Developer Tasker Defect** | Full RCA + 3 questions, no deliverable — **regression preserved** |
| `test_shorthand_build_ask_still_mints_gate` (`"probe sheath resistance"`) | `BUILD_SPECIFICATION` | `False` | `False` | **(B) Build** | `gap_detected=True`, mints gate in offline test — **regression preserved** |
| `test_w7_deterministic_inquiry_no_gate` (`"What capabilities does this domain offer?"`) | `CAPABILITY_INQUIRY` | `False` | `False` | **(D) Inquiry** | `gap_detected=False`, `ANSWER_COMPLETE`, no gate — **regression preserved** |

### Step 5 — Shared-Layer & `DeveloperCaptain` Implications
In `DeveloperCaptain._deterministic_developer_consult` ([services/developer/captain.py](file:///home/aylons/projects/faifo/services/developer/captain.py#L410-L606)):
1. Compute `intent = classify_consult_intent(query, extracted)` and `is_defect = self._detect_defect(query)` (inherited hardened regexes).
2. Check `if intent == "EXECUTION_REQUEST" or suppress_prj_write:` **first** → return `is_defect=False`, `gap_detected=False`, non-defect analysis (never triggers Tasker defect RCA or `elif is_defect:`).
3. Keep `is_build_brief` checked ahead of `elif is_defect:`, tightening `is_build_brief` to use `_is_explicit_build_request(query, extracted)` plus `"clone runner"` / `"firefox profile"` (avoiding overly broad `"runner"` or `"implement"` collisions with defect reports, while honoring `TOOL REQUEST` / `BUILD REQUEST`).
4. Keep `is_bancada_workflow_inquiry` ahead of `elif is_defect:`.
5. Keep both `elif is_defect and (...tasker...):` and generic `elif is_defect:` after those three guards, adding `"is_defect": True` and `"spec_title": "Repair developer.service"` (or `"Repair developer.tasker_generate"`) to their returns and `"is_defect": False` to all non-defect returns.
6. Also inspect `failing_proc` matching in `DomainCaptain._deterministic_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L415)): change `if p_name.split(".")[-1] in q_lower` to a `\b...\b` word-boundary check (excluding short names ≤ 3 chars) so a short procedure suffix cannot accidentally match inside unrelated words.

---

## 5. Test Plan

Run the full offline baseline before and after implementation:
```bash
python3 -m pytest tests/ -k "not live"
```
All existing 455+ offline tests must pass with 0 failures and 0 errors, plus the following targeted new tests and regression checks:

### (a) Degraded-Window Build-Swallow Scenario (Verbatim Incident Query Shape)
- **File:** [tests/test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py) (new test `test_degraded_build_tool_request_not_mistemplated_as_defect`, using a fixture copied from `req_19dc3c618258`'s verbatim query including `"TOOL REQUEST — reddit-proxy.aylons.com"`, `"kecho"`, `"ALSO drop each fetch as raw files"`, and `"(the Nov 23 failure was...)"`).
- **Setup:** Unset `PYTEST_CURRENT_TEST` and `FAIFO_OFFLINE_MODE`; monkeypatch `captain._live_llm_consult` to raise `RuntimeError("No LLM runner succeeded or returned output")`; invoke `captain.consult(query=..., caller="felix", auto_evolve=False)` on `domain="browser_automation"`.
- **Assertions:**
  - `res["intent_classification"] == "BUILD_SPECIFICATION"`
  - `res["degraded_mode"] is True`
  - `res["runner_response"]["is_defect"] is False`
  - `"Repair browser_automation.service"` not in `res["spec_title"]` and `"Defect diagnosed"` not in `res["analysis"]`
  - `"reddit-proxy.aylons.com"` in `res["spec_title"]`
  - `"degraded"` or `"unavailable"` in `res["analysis"].lower()` (honest degraded disclosure survives `_validate_meaningful_verdict`)
  - `res["target_files"] != ["services/browser_automation/core/probes.py"]`
  - **Cause-3 preservation:** `res["gate_req_id"] is None`, `res["gate_status"] == "DEGRADED_LLM_UNAVAILABLE"`, `res["gap_detected"] is True`, `_count(broker, "operator.gate_dispatch") == 0`.
- **Variant test:** Same query with an explicit `"reddit.com is broken"` sentence added — asserts explicit build precedence STILL produces `is_defect=False` and `BUILD_SPECIFICATION`.
- **Cross-captain test (`DeveloperCaptain`):** Run `DeveloperCaptain.consult` in simulated production degraded mode on a `TOOL REQUEST` containing `"kecho"`, `"drop"`, and `"Nov 23 failure"` — asserts `is_defect` is `False` and `analysis` does not say `"Defect diagnosed in developer service"`.

### (b) Genuine Defect Queries Still Template as Defects
- **File:** [tests/test_captain_responsiveness.py](file:///home/aylons/projects/faifo/tests/test_captain_responsiveness.py)
- **Existing pins (must remain green untouched):**
  - `test_scout_domain_captain_diagnoses_defects_and_prepares_repair`
  - `test_developer_captain_diagnoses_tasker_defect_and_delivers`
  - `test_developer_captain_answers_inquiry_without_auto_evolve`
- **New unit tests:**
  - `test_detect_defect_word_boundaries_reject_substrings`: asserts `_detect_defect` returns `False` for `"use kecho exit"`, `"backdrop filter"`, `"dropdown menu"`, `"failover strategy"`, `"debug mode"`, `"retry loop"`, `"drop raw files"`, and `"the Nov 23 failure motivated this request"`.
  - `test_detect_defect_matches_genuine_defect_reports`: asserts `_detect_defect` returns `True` for `"browser_automation.run_procedure is broken"`, `"comed.fetch_bill failed in production with bad data"`, `"service failure on port 9223"`, `"frozen Chrome renderer"`, `"Say action is dropping text arguments"`.
  - `test_degraded_genuine_defect_still_produces_repair_template`: simulated production degraded `DomainCaptain.consult` on `"browser_automation.run_procedure is broken and returning 503 errors"` → asserts `intent_classification == "DEFECT_DIAGNOSIS"`, `runner_response["is_defect"] is True`, `spec_title == "Repair browser_automation.run_procedure"`, `gate_req_id is None`, `gate_status == "DEGRADED_LLM_UNAVAILABLE"`.

### (c) Cause-3 Gate Suppression Regression Tests (Unchanged)
- **File:** [tests/test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py)
  - `test_degraded_build_brief_suppresses_gate` (L321–337) — asserts `degraded_mode is True`, `gate_req_id is None`, `gap_detected is True`, `gate_status == "DEGRADED_LLM_UNAVAILABLE"`.
- **File:** [tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py)
  - `test_degraded_mode_true_whenever_deterministic_fallback_runs` (L330–366) — asserts `degraded_mode is True`, `gate_status == "DEGRADED_LLM_UNAVAILABLE"`, `gate_req_id is None`.

### (d) Nov 18 Execution Lane & Nov 9 Envelope Regression Tests
- **Nov 18 Execution Lane ([tests/test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py)):**
  - `test_incident_replay_routes_to_execution_terminus`
  - `test_classifier_execution_and_alignment_pins`
  - `test_inquiry_with_gap_offers_build_instead_of_gate`
  - `test_shorthand_build_ask_still_mints_gate`
  - `test_oob_execute_on_build_text_cannot_execute` / `test_oob_build_on_incident_query_mints_gate`
  - `test_execution_match_names_registered_procedure` / `test_incident_query_does_not_match_bare_suffix`
  - `test_degraded_execution_request_cannot_execute`
  - `test_cannot_execute_verdict_passes_validation_without_boilerplate_overwrite`
  - `test_clarification_preserves_execution_kind` / `test_clarification_build_original_still_mints`
  - `test_developer_execution_request_cannot_execute_and_no_prj_write`
  - `test_dispatcher_bridges_build_but_not_execution_consults`
  - `test_uncle_ho_execution_guard_suppresses_escalation` / `test_uncle_ho_governance_proposal_still_escalates`
- **Nov 9 Envelope & Degraded Honesty ([tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py)):**
  - `test_incident_branches_inert_when_live_llm_output_present` (live-output priority)
  - `test_comed_analogy_does_not_hijack_subject_or_intent`
  - `test_w7_deterministic_inquiry_no_gate` (intent-derived gap detection for inquiries)
  - `test_w7_developer_captain_degraded_honesty`
  - `test_w7_echo_marking`
  - `test_w7_expired_gate_lineage_canonical_hydration` / `test_w7_valid_stored_spec_preferred_over_payload`
  - New test `test_degraded_build_preserves_degraded_disclosure_through_validator`: asserts `synthesize_meaningful_verdict` + `_validate_meaningful_verdict` in production degraded mode never replaces the degraded notice with `"Ground-truth architectural analysis..."`.

### (e) Cascade Fault-Injection Tests (Simulated 503/Timeout & CLI Tier Guard)
- **File:** [tests/test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py)
  - `test_captain_cascade_recovers_from_gemini_503_via_deepseek`: mock `requests.post` returning HTTP 503 for `gemini-3.8-flash` and HTTP 200 JSON for `deepseek` → asserts success on 2nd call, `subprocess.run` called 0 times, and request payload includes bounded `"timeout"`.
  - `test_captain_cascade_bounded_total_budget_and_no_cli_by_default`: simulate monotonic clock advancing by each call's read timeout on `requests.exceptions.ReadTimeout` across all HTTP candidates → asserts total simulated elapsed time `<= CAPTAIN_LLM_TOTAL_BUDGET_SEC` (45 s), raises `RuntimeError`, and `subprocess.run` is **not** called when `FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK` is unset/`0`.
  - `test_captain_cascade_opt_in_cli_never_repeats_http_failed_models`: set `FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=1`, simulate HTTP failure on all models in `FALLBACK_CASCADES["captain"]` → asserts `subprocess.run` is called 0 times for any model already attempted over HTTP; and when an extra non-HTTP model is injected, asserts `subprocess.run` receives `OPENCODE_CONFIG` and `timeout <= remaining_budget`, and logs stderr on `TimeoutExpired`.
  - `test_captain_cascade_403_logged_as_auth_error_and_continues`: mock 403 `key_model_access_denied` on attempt 1 and 200 on attempt 2 → asserts warning does NOT claim `"retryable status"` and succeeds on attempt 2.
  - `test_captain_key_resolution_prefers_env_then_dedicated_captain_key`: verifies precedence `LITELLM_API_KEY` > `LITELLM_API_KEY_FILE` > `svc-faifo-captain.key` > `litellm_opencode.key`.

---

## 6. Rollout and Rollback

### Deployment Order (Dependencies First)

| Step | Action | Services Restarted | Read-Only Live Verification |
|---|---|---|---|
| **1. Mint & verify LiteLLM key** | Generate `svc-faifo-captain` via LiteLLM `POST /key/generate` with exact allowlist + `router_settings.num_retries=0` + `fallbacks` on `faifo.captain`; write token to `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` (`chmod 600`). | None | `GET http://127.0.0.1:4000/key/info` with `Bearer $(cat svc-faifo-captain.key)` → verify `key_alias == "svc-faifo-captain"`, `num_retries == 0`, and all 9 model aliases present. Run 1 minimal read-only `/v1/chat/completions` ping (`max_tokens: 8`) against each cascade model (`gemini-3.8-flash`, `deepseek`, `groq-speed`, `gemini-flash-paid`, `deepseek-reasoner`) → confirm no 403s. |
| **2. Update `litellm_config.yaml`** | Backup `litellm_config.yaml` (`cp -a litellm_config.yaml litellm_config.yaml.bak-captain-cascade-YYYYMMDD`); apply explicit `timeout` values (`deepseek: 12`, `groq-speed: 8`, `gemini-3.8-flash: 10`, `gemini-3.6-flash: 10`, `gemini-flash-paid: 10`) + optional `faifo.captain` alias. | `docker restart litellm` | Wait for `GET http://127.0.0.1:4000/health/readiness` → `200`; inspect `docker logs --since 1m litellm` for zero YAML/startup errors; re-verify `/key/info` and 1 completion call with `svc-faifo-captain.key`. |
| **3. Land repo code changes** | Implement changes in isolated worktree (`.worktrees/fix-captain-cascade-and-fallback`), pass `python3 -m pytest tests/ -k "not live"` with 0 failures, merge to `master`. | None yet | `git status` clean, `git log -n 3`, full offline pytest suite green. |
| **4. Wire systemd drop-in & restart edge** | Create `/etc/systemd/system/faifo-felix-edge.service.d/override.conf` setting `LITELLM_API_KEY_FILE=/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` and `FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=0`. | `sudo systemctl daemon-reload && sudo systemctl restart faifo-felix-edge.service` | `systemctl status faifo-felix-edge.service` active; verify `/proc/$(pidof ...)/environ` contains `LITELLM_API_KEY_FILE=...svc-faifo-captain.key`; check `journalctl -u faifo-felix-edge -n 50` for clean boot; submit one read-only capability inquiry consult (or verify next live consult) and confirm `degraded_mode: false`, latency <15 s, and zero 403s in `docker logs litellm`. |

### Independent Rollback Procedures
Each layer rolls back independently without unwinding the others:
- **Step 4 rollback (systemd drop-in):** `sudo rm /etc/systemd/system/faifo-felix-edge.service.d/override.conf && sudo systemctl daemon-reload && sudo systemctl restart faifo-felix-edge.service`. Service immediately reverts to previous env (and with Step 3 deployed, still uses bounded timeouts and safe fallback).
- **Step 3 rollback (repo code):** `git revert <merge-commit>` on `master` + `sudo systemctl restart faifo-felix-edge.service`.
- **Step 2 rollback (`litellm_config.yaml`):** `cp -a /home/aylons/knowledge/litellm_config.yaml.bak-captain-cascade-YYYYMMDD /home/aylons/knowledge/litellm_config.yaml && docker restart litellm`.
- **Step 1 rollback (`svc-faifo-captain` key):** Only after Step 4 is reverted, remove `/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key` and delete the virtual key via LiteLLM `POST /key/delete`.

---

---

> *Editor's note (Felix): the section below was written by Neon in a second pass on 2026-11-23, per Gustavo's 07:33 CST steer that the spec must address the model-domain ownership gap, using ground truth Felix checked live on bruno-home at 07:36 CST. It is inserted before the open-questions section; its own open questions appear as its Section 6.*

## Model-Tier Ownership and Continuous Cascade Health

> **Scope Boundary:** This section addresses the systemic **model-domain ownership gap** surfaced by `req_19dc3c618258`. It **builds on — and does not replace —** the point fixes in Sections 1–6. It does **not** reopen or modify Captain consult behavior (Cause-3 gate suppression while degraded, the Nov 18 execution lane, or Nov 9 envelope semantics remain preserved as specified in the main spec).

---

### 1. Evidence-Based Verdict: DESIGNED-BUT-STATIC, OWNERLESS, and INCOMPLETELY FITTED

Live read-only verification on `bruno-home` establishes that the tier architecture does **not** need to be invented from scratch — the static design already exists. The failure behind `req_19dc3c618258` is the absence of a **living ownership function** keeping every service fitted, verified, and routed onto optimal live paths.

| Dimension | Verified Ground Truth (`bruno-home`, 2026-11-23) | Verdict |
|---|---|---|
| **Static Tier Design** | Exists in [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml): L1 semantic tiers in `model_list` (`gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-flash-paid`, `groq-speed`, `deepseek`, `deepseek-reasoner`, `free-fast`, `free-big`, `reasoning`, `scout-judge`, etc.); L2 per-service entrypoints in `router_settings.model_group_alias` (`scout.*`, `opencode.*`, `anythingllm.*`, `operator.chat`, `telegram.*`, `mailbox.chat`, `bancada.*`, `uncleho.reasoning`, `scout.arbitrator`); per-key fallback chains in `/home/aylons/knowledge/litellm_keys/svc-*.key`; unidirectional global `fallbacks` matrix; reactive cooldowns (`allowed_fails: 6`, `cooldown_time: 60`, `num_retries: 3`). | **DESIGNED-BUT-STATIC** |
| **Unfitted-Service Gap (`browser_automation` / `faifo-felix-edge`)** | `model_group_alias` contains **no** `browser_automation.*`, `felix-edge.*`, or `faifo.captain` L2 alias. `/home/aylons/knowledge/litellm_keys/` contains **no** `svc-faifo-captain.key` or `svc-felix-edge.key`. [faifo-felix-edge.service](file:///etc/systemd/system/faifo-felix-edge.service) has **no** systemd override (unlike `faifo-operator-edge.service.d/override.conf`) and sets neither `LITELLM_API_KEY` nor `LITELLM_API_KEY_FILE`. All in-process captains hosted by `faifo-felix-edge` silently fell back to `/home/aylons/knowledge/litellm_opencode.key` (`opencode-desktop`), which lacks `deepseek-reasoner` (`403`) and overrides `router_settings.fallbacks` to `opencode.*` only. Separately, hardcoded `MODEL_ALIASES` in [llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L14-L64) have already drifted from [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L576-L604) (e.g., `bancada.captain` maps to `groq-speed` in LiteLLM but `litellm/gemini-3.8-flash` in `llm_fallback.py`; `scout.judge` maps to `scout-judge` in LiteLLM but `litellm/deepseek-reasoner` in `llm_fallback.py`). | **INCOMPLETELY FITTED** |
| **Living Ownership & Active Monitoring** | No separate model-domain project exists on the box. No system systemd service, system timer, or user `crontab` entry manages tier health, service fit, or routing optimality. `uptime-kuma` (`127.0.0.1:3002`) is running with **zero monitors configured**. LiteLLM has **no** background health-check probing — only reactive cooldowns triggered after live callers fail. **Verified nuance on dormant in-repo prototype:** An unwired prototype (`services/router/`, specified in [ai_router_captain.org](file:///home/aylons/projects/faifo/docs/architecture/ai_router_captain.org)) and a user-level systemd timer (`~/.config/systemd/user/faifo-router-scout.timer`, daily at `06:00 UTC`) exist, running `python3 -m services.router.cli --health`. This does **not** constitute living ownership: (1) `ai_router` is **not** registered in `faifo_hub.db` (`0` rows in `hub_endpoints` / `hub_procedures`), is not seeded by [catalog_sync.py](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py), and has no running worker daemon; (2) [probe.py](file:///home/aylons/projects/faifo/services/router/probe.py#L36-L67) authenticates exclusively with `LITELLM_MASTER_KEY`, making it **structurally blind** to per-service virtual-key allowlists, foreign-key fallbacks, and key-level fallback overrides; (3) [catalog.py](file:///home/aylons/projects/faifo/services/router/catalog.py#L23-L128) holds a stale hardcoded tier table (still citing decommissioned Space Bunny / Cerebras); and (4) its `06:00 UTC` run on 2026-11-23 logged `32/40 tiers HEALTHY (8 failed)` — including `operator.chat` `503 DEAD` and `opencode.main`/`telegram.chat`/`mailbox.chat` `408 DEGRADED` — **exited `0`** ("Non-critical degradation does not fail the timer") and took zero corrective action 7 hours before `req_19dc3c618258` degraded. | **OWNERLESS** |

**Explicit `UNKNOWN`s (not verified in this read-only pass):**
- Whether `~/scripts/notify.sh` successfully delivered the `06:00 UTC` alerts emitted by `faifo-router-scout.service` on Nov 18–23 (or whether `~/knowledge/notify.env` credentials/delivery failed silently): **`UNKNOWN`**.
- Exact live `models`, `router_settings`, and budget caps stored in `litellm_db` for the other 7 existing service keys in `/home/aylons/knowledge/litellm_keys/` (`svc-anythingllm`, `svc-developer`, `svc-mailbox`, `svc-scout`, `svc-scout-operator`, `svc-telegram`, plus `svc-operator` beyond `num_retries: 1`): **`UNKNOWN`**.
- Remaining credit/spend headroom on paid upstream keys (`GEMINI_PAID_KEY`, `DEEPSEEK_API_KEY`) and whether `felix-notify.service` exposes an HTTP/CLI ingress suitable for automated model-domain alerts: **`UNKNOWN`**.
- Whether other host services outside `faifo` (e.g., `anythingllm`, `telegram`, `mailbox`, `opencode`) have unmonitored fit drift against their L2 aliases: **`UNKNOWN`**.

---

### 2. Proposed Ownership: Who Owns Fit, Health, and Routing Optimality?

The owner is accountable for three tightly coupled responsibilities across all captain and production services:
1. **(a) Tier-to-service fit:** Every service has an explicit L2 contract, an isolated virtual key covering its full cascade, aligned timeout budgets, and zero fallback to foreign keys.
2. **(b) Cascade health:** Continuous synthetic verification of L1 pools, L2 aliases, and service-key paths, with proactive detection and bounded failover before live consults degrade.
3. **(c) Routing optimality:** Ongoing latency/cost/availability hygiene — promoting faster/healthier tiers, pruning dead upstream deployments (e.g., 402/404s), and reconciling client cascades with LiteLLM's fallback matrix.

#### Ownership Options & Trade-Offs

| Option | Description | Pros | Cons / Risks |
|---|---|---|---|
| **Option A — Dedicated Model-Domain Captain (`ai_router`, promoted from existing `services/router/`)** | Promote [services/router/](file:///home/aylons/projects/faifo/services/router/) from a dormant daily script into a first-class East-Side domain registered on the AXI bus (`ai_router` / `router.*`), paired with a lightweight deterministic systemd watcher/timer for continuous probing, fit verification, and bounded remediation. | Reuses an existing, already-specified architectural slot ([ai_router_captain.org](file:///home/aylons/projects/faifo/docs/architecture/ai_router_captain.org)); clean separation of concerns; gives peer captains/agents a deterministic AXI surface (`router.request_tier`, `router.fit_audit`, `router.check_health`, `router.status`); avoids bloating another domain. | Adds one more domain endpoint and systemd unit to operate; requires discipline to keep its core control loop **100% deterministic (zero LLM dependency)** so the model owner itself never dies during an LLM outage. |
| **Option B — Absorb into Existing Platform Custodian (`uncle_ho` / `system`)** | Make Uncle Ho (`services/uncle_ho/`) the explicit owner of model-tier fit, cascade health, and routing optimality, folding `services/router/` checks under Uncle Ho's platform governance procedures. | Zero new captain/domain taxonomy; Uncle Ho already owns cross-domain platform invariants and governance arbitration. | Conflates high-level governance/arbitration (`uncleho.reasoning` uses `deepseek-reasoner`) with high-frequency infrastructure health/routing loops; risks Uncle Ho becoming a catch-all monolith; blurs separation between "platform policy" and "LLM routing telemetry/remediation." |
| **Option C — Non-Captain Deterministic Ops Function (Pure SRE)** | Treat model-tier fit and LiteLLM health strictly as host infrastructure: a standalone deterministic CLI + systemd timer (e.g., `litellm-tier-guard.timer`) + deploy preflight hook + Uptime Kuma push monitors. No AXI captain, no `router.*` domain. | Simplest operational footprint; zero LLM/AXI coupling (still works even if `faifo-felix-edge` and LiteLLM are both degraded); directly fixes the Uptime Kuma zero-monitor gap; fastest to build and audit. | Loses federation-native discoverability (`faifo_discover` cannot query tier health or request a tier fit); leaves `services/router/` orphaned unless explicitly deleted; no natural home for higher-level routing optimality reviews (e.g., evaluating new upstream models or auditing `llm_fallback.py` vs. `litellm_config.yaml`). |

#### Neon's Recommendation (Open Decision for Operator)
**Recommend Option A implemented with a strict deterministic-first split (Option A core + Option C execution discipline):**
- **Control plane (zero-LLM, zero-AXI dependency):** A deterministic Python watchdog + systemd timer (replacing the master-key-only `faifo-router-scout.timer`) performs fit audits, key-scoped probes, bounded remediation, and dead-man's-switch heartbeats to Uptime Kuma and `notify.sh`. Because it requires neither an LLM nor `faifo-felix-edge`, it cannot suffer circular failure during an outage.
- **Federation surface (`ai_router` on AXI):** Wire [services/router/connector.py](file:///home/aylons/projects/faifo/services/router/connector.py) into [catalog_sync.py](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py) with deterministic procedures (`router.status`, `router.check_health`, `router.fit_audit`, `router.request_tier`, `router.evaluate_link`) so operators, Butler, and peer captains can inspect fit/health and onboard new services through a single authoritative owner.

*Final ownership selection is explicitly held as an Open Question for Gustavo (Section 6 below).*

---

### 3. Living Functions the Owner Must Perform

Whichever ownership model Gustavo selects, the owner MUST implement four concrete, continuously running functions:

#### 3.1 Fit Verification (Deploy-Time Gate + Recurring Audit)
- **Canonical Fit Manifest:** Maintain a single declarative manifest (e.g., `/home/aylons/knowledge/litellm_service_fit.yaml` or versioned repo fixture) enumerating every production service and captain domain (`faifo-felix-edge`, `faifo-operator-edge`, `faifo-worker-relay`, `faifo-argon-worker`, `developer`/`bancada`, `scout`, `uncle_ho`, `browser_automation`, plus host services like `telegram`, `mailbox`, `anythingllm`). Each entry declares:
  - `systemd_unit` (if daemonized) and expected `key_file` / `key_alias`
  - `l2_aliases` required in `litellm_config.yaml` (`router_settings.model_group_alias`)
  - `cascade_models` reachable from code (e.g., `FALLBACK_CASCADES["captain"]` + `MODEL_ALIASES`)
  - `client_timeout_sec` and `total_budget_sec`
  - `max_cost_tier` (`free` | `cheap` | `paid_overflow` | `unconstrained`)
- **Automated Checks (executed both as a pre-deploy/restart CLI gate returning nonzero on failure AND on a 30-minute recurring schedule):**
  1. **No Foreign/Fallback Key:** Inspect systemd unit + drop-ins (`systemctl show -p Environment,EnvironmentFiles`) and live `/proc/<pid>/environ` (where readable) to verify the service uses its declared key file and **never** falls back to `litellm_opencode.key` or an undeclared key. A service running on a foreign key (the `faifo-felix-edge` failure) is flagged immediately as a **Critical Fit Defect**.
  2. **L2 Alias Presence:** Verify every declared L2 alias exists in `litellm_config.yaml`'s `model_group_alias` and resolves to an active (uncommented) L1 group in `model_list`.
  3. **Allowlist & Fallback Completeness:** Query LiteLLM `GET /key/info` (or `litellm_db`) for each service key and verify:
     - `key.models` is a superset of every model in `l2_aliases` ∪ `cascade_models` ∪ any key-level fallback target.
     - Key-level `router_settings.fallbacks` covers every L2 alias the service invokes (or intentionally scopes retries to `num_retries: 0` when client-side cascading is used).
  4. **Timeout Hierarchy Non-Inversion:** Verify for every model slot in each service's cascade that:
     $$\text{client\_read\_timeout} \ge \text{upstream\_timeout} \times (1 + \text{effective\_num\_retries}) + 2\text{ s}$$
     and that $\sum \text{slot\_budgets} \le \text{total\_budget\_sec}$ (or an explicit shared deadline caps the loop).
  5. **Provider Diversity Invariant:** Verify that no critical service's top-2 cascade/fallback slots share a single upstream provider + API key class (preventing correlated outages like free `gemini-3.8-flash` → free `gemini-3.6-flash`).

#### 3.2 Active Synthetic Health Probing (Key-Scoped, Not Master-Key-Only)
Replace reactive-only cooldowns (`allowed_fails: 6`) and master-key-only daily pings with layered synthetic probes:

| Probe Class | Targets | Auth Identity | Cadence | Probe Shape | Timeout |
|---|---|---|---|---|---|
| **Critical Captain / Edge Canary** | Captain L2 alias (`faifo.captain` / `browser_automation.captain`) + each non-paid L1 cascade slot (`gemini-3.8-flash`, `deepseek`, `groq-speed`) | Service virtual key (`svc-faifo-captain.key`) — **never** `LITELLM_MASTER_KEY` | Every **5 min** | Minimal chat completion (`"Reply with OK"`, `max_tokens: 15`) + every **15 min** one structured JSON canary (`response_format: {"type": "json_object"}`, `"Return {\"ok\": true}"`) to catch JSON-mode stalls | Matched to service client budget (`10–12 s`, not `30 s`) |
| **Full L1 & L2 Tier Sweep** | All active L1 tiers in `model_list` and all L2 aliases in `model_group_alias` | Each L2 alias probed with its **owning service key** (L1 inventory probed with dedicated read-only probe key) | Every **30 min** | `max_tokens: 15` (standard), `max_tokens: 1000` (reasoning tiers, preserving the reasoning headroom invariant in [ai_router_captain.org](file:///home/aylons/projects/faifo/docs/architecture/ai_router_captain.org#L121-L124)), `/v1/embeddings` for `*.embed` | Per-tier configured timeout + 2 s |
| **Paid Overflow & Reasoning Canary** | `gemini-flash-paid`, `deepseek-reasoner`, `gemini-pro` | Owning service key(s) | Every **60 min** (plus immediate on-demand probe whenever Tier 1–3 fail) | Minimal `max_tokens: 15` (or `1000` for reasoning) — caps probe token spend | `12 s` (captain) / `60 s` (deep reasoning) |

- **What Counts as a Probe Failure:**
  - **Immediate Hard Defect (1 sample → fail):** HTTP `401`/`403` (key allowlist/auth misfit), HTTP `402` (provider credits exhausted), HTTP `404` (upstream model deprecated/removed), or non-JSON / empty body on a JSON-mode canary.
  - **Transient / Availability Failure (2 consecutive failed probes within 10 min → state transition to `UNHEALTHY`/`DEAD`):** HTTP `408`/`429`/`5xx`, connect/read timeout exceeding the slot's client timeout budget, or connection refused.
  - **Latency / Optimality Degradation (3 consecutive probes exceeding threshold → `DEGRADED`):** Response succeeds (`200`), but latency exceeds `80%` of the slot's client timeout (e.g., `> 9.6 s` on a `12 s` captain slot), signaling imminent timeout cliff.

#### 3.3 Drift Detection (Config vs. Live vs. Code vs. Upstream)
The owner continuously computes and persists a structured drift report across four surfaces:
1. **Config-vs-Live LiteLLM Drift:** Diff [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml) against live `GET /v1/models` and `GET /key/info` (catches un-reloaded YAML edits, manual Postgres key mutations, or zombie models).
2. **Code-vs-Router Drift:** Diff [llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py) (`MODEL_ALIASES`, `FALLBACK_CASCADES`, timeouts) and [services/router/catalog.py](file:///home/aylons/projects/faifo/services/router/catalog.py) (`STANDARD_TIERS`) against `litellm_config.yaml` (`model_list`, `model_group_alias`, `fallbacks`). Any alias that resolves differently in Python than in LiteLLM is reported as drift.
3. **Runtime-vs-Manifest Drift:** Diff live systemd units, drop-ins, and `/proc/<pid>/environ` against the canonical service fit manifest (catches newly added services launched without key wiring, or edited drop-ins awaiting `daemon-reload`/restart).
4. **Upstream Availability & Optimality Drift:** Track rolling 24h probe success rate and p50/p95 latency per L1 deployment; flag deployments with sustained `402`/`404` (dead upstream) or chronic latency inversion (e.g., primary tier consistently slower or less reliable than its Tier-2/Tier-3 sibling).

**Reporting:** Write every sweep atomically to a state ledger (e.g., `/home/aylons/knowledge/litellm_status.json` + rolling history SQLite/JSONL), expose it via `router.status` / `router.fit_audit`, and emit deduplicated transition diffs to the operator alert channels (Section 4).

#### 3.4 Bounded Correction Path (Proactive Remediation vs. Operator Escalation)
**Hard Operational Invariant:** Detection and bounded correction (or operator escalation) MUST occur on the 5–30 minute probe/audit cycle — **before** a degraded captain consult is the first symptom a human sees.

| Action Class | Permitted Automatically? | Concrete Bounds & Reversibility |
|---|---|---|
| **Re-point an L2 alias within its pre-approved same-or-lower-cost fallback matrix** (e.g., shifting an unhealthy free Gemini primary to healthy `groq-speed` or `deepseek` when `2` consecutive 5-min probes fail) | **YES (if operator approves Tier-1 auto-remediation)** | Strictly bounded to pre-declared fallback targets at `<= service.max_cost_tier`; atomic backup of previous mapping; emits audit log + low-priority notification; **auto-restores** original primary after `3` consecutive healthy probes (15 min hysteresis) to prevent flapping. |
| **Quarantine / shed a `DEAD` (`402`/`404`/sustained `503`) L1 deployment** from a multi-deployment pool | **YES (bounded)** | Only if at least 1 healthy deployment remains in the same L1 group; never empties a pool; reversible via backup snapshot. |
| **Emit pre-degradation warning / open operator gate** when cascade headroom drops to `<= 1` healthy slot | **YES (always)** | Read-only alert dispatch with exact failing tier, error code, and ready-to-run remediation command. |
| **Mint/delete virtual keys, widen key allowlists to paid/frontier tiers, or raise spend budgets** | **NO — Escalate to Operator** | Cost and security boundary; owner prepares the exact `/key/generate` or `/key/update` payload and escalates. |
| **Modify systemd unit files / restart production daemons (`faifo-felix-edge.service`)** | **NO — Escalate to Operator** | Process-lifecycle boundary; owner reports exact missing env var/override and diff, requiring human approval (or explicit deploy step). |
| **Adopt new upstream models or edit repo source (`llm_fallback.py`)** | **NO — Escalate to Operator** | Handled via `router.evaluate_link` / PR review, never live-patched by the watchdog. |

---

### 4. Signals, Thresholds, and Alert Routing

A tier is defined as **dead or mis-fitted** by concrete leading indicators; live degraded consults serve **strictly as a lagging backstop** that signals a monitoring blind spot.

| Signal | Role | Threshold / Trigger | Severity | Required Action |
|---|---|---|---|---|
| **Fit Verification Defect** (foreign key fallback, missing L2 alias, allowlist gap, HTTP `401`/`403` on service-key probe, timeout inversion) | **Leading** | `> 0` violations on deploy gate or any 30-min audit | **Critical (P4/P5)** | Block deploy (at deploy time); alert operator immediately with exact service + offending key/alias. |
| **Upstream Hard Death (`402` credit exhausted / `404` model gone)** | **Leading** | `1` confirmed probe | **High (P4)** | Quarantine deployment (if auto-remediation enabled & sibling healthy) + alert operator immediately. |
| **Primary Tier Probe Failure Rate** | **Leading** | `2` consecutive 5-min probe failures (`100%` failure over 10 min) on a primary L1/L2 tier | **Warning (P3)** | Trigger bounded failover within matrix (if enabled) + notify; do not wait for live traffic. |
| **Cascade Redundancy Exhaustion** | **Leading** | `<= 1` healthy slot remaining in any critical service's cascade (`>= 50%`–`75%` of slots unhealthy) | **Critical (P5)** | Immediate page to operator — next single provider blip will force degraded consults. |
| **Cascade Latency Budget Burn** | **Leading (Optimality)** | Rolling 15-min probe p95 latency `> 80%` of slot timeout (e.g., `> 9.6 s` on `12 s` captain slot) OR healthy-path latency `> 50%` of `45 s` consult budget for `3` consecutive probes | **Warning (P3)** | Flag routing optimality regression; propose or execute bounded primary swap to faster healthy sibling. |
| **Watchdog Dead-Man's Switch** | **Meta-Health** | No heartbeat push received by Uptime Kuma for `> 15 min` (`3×` critical probe interval) | **Critical (P5)** | Uptime Kuma fires external alert — prevents silent failure of the owner itself. |
| **Degraded-Consult Rate (`faifo_hub.db`)** | **Lagging Backstop ONLY** | `>= 1` `hub_requests` row with `degraded_mode=true` or `gate_status="DEGRADED_LLM_UNAVAILABLE"` in a 15-min window | **Critical (P5 — Blind-Spot Alert if probes are green)** | If probes concurrently reported `HEALTHY`, flag a **Probe Coverage Gap** (real traffic hit a failure mode the synthetic probe missed). |

**Alert Destinations & Hygiene:**
- **Primary Operator Push:** [~/scripts/notify.sh](file:///home/aylons/scripts/notify.sh) (already wired to `ntfy.aylons.com` + Telegram; `-p 3` for warnings/auto-failovers, `-p 4`/`-p 5` for critical fit defects, cascade exhaustion, and lagging blind-spot alerts).
- **Dashboard & Dead-Man's Switch:** Configure the currently empty `uptime-kuma` instance (`127.0.0.1:3002`) with push monitors for (1) watchdog heartbeat, (2) LiteLLM `/health/readiness`, and (3) per-service aggregate cascade health (so Gustavo has a live visual status board with zero custom UI build).
- **Tiered/Bus Integration:** Forward structured alerts to Track-A deterministic operator digest and `felix-notify.service` (exact `felix-notify` ingestion interface is **`UNKNOWN`** and must be verified before wiring).
- **Anti-Noise Rules:** Alert on **state transitions** plus periodic re-notification (e.g., every 4 hours while unresolved) and emit an explicit `[RESOLVED]` notice on recovery; never replicate `faifo-router-scout.cli`'s current behavior of logging 8/40 failures and exiting `0` quietly.

---

### 5. Relationship to the Main Spec's Point Fixes

This ownership layer **builds directly on** Sections 1–6 of the main spec and **does not replace them**:
- Sections 1–6 repair the broken captain cascade, timeout inversion, and deterministic fallback defect-templating so `req_19dc3c618258` cannot recur under the same conditions today.
- This section institutionalizes those fixes as **continuously enforced invariants** so future service additions, key rotations, or upstream model deprecations cannot silently recreate the failure.

Specifically, each Cause-1 point fix in the main spec becomes a **first-class check** of the owner's Fit Verification function:

| Main Spec Point Fix (Sections 1–3) | Continuous Fit Verification Rule It Instantiates |
|---|---|
| Mint `svc-faifo-captain.key` and wire `LITELLM_API_KEY_FILE` into `/etc/systemd/system/faifo-felix-edge.service.d/override.conf` | **First Fit Repair** — enforces the *No Foreign/Fallback Key* check across all `faifo-*.service` units (makes `opencode-desktop` fallback impossible to go undetected). |
| Scope `svc-faifo-captain` `models` to all captain cascade models + `faifo.captain` | **Allowlist Completeness Check** — verifies `key.models ⊇ service.cascade ∪ service.l2_aliases` via live `/key/info` + key-scoped probing. |
| Add L2 alias `faifo.captain` (and/or `browser_automation.captain`) to `router_settings.model_group_alias` | **L2 Contract Coverage Check** — enforces that every production domain/service has a declared L2 alias resolving to an active L1 tier. |
| Set `svc-faifo-captain` `num_retries: 0`, align `litellm_config.yaml` timeouts (`10/12/8 s`), and enforce `45 s` client deadline | **Timeout Non-Inversion Check** — mathematically validates `client_timeout >= upstream_timeout * (1 + num_retries) + 2s` on every deploy and audit. |
| Reorder `FALLBACK_CASCADES["captain"]` across Google AI Studio, DeepSeek, Groq, and paid Flash | **Provider-Diversity & Optimality Check** — flags correlated consecutive providers and monitors per-slot latency/availability so optimal fast paths stay at the front. |

---

### 6. Open Questions for the Operator (Gustavo)

These decisions are surfaced for the operator review stop and are **not** decided unilaterally by this spec:

1. **Ownership Model for the Model Domain:**
   - **Option A (Recommended):** Promote `services/router/` (`ai_router`) into a first-class AXI Model-Domain Captain backed by a zero-LLM deterministic watchdog/timer (replaces the dormant `faifo-router-scout.timer`, wires into `catalog_sync.py`, owns fit + health + optimality).
   - **Option B:** Absorb model-tier ownership into `uncle_ho` (existing platform custodian) with no new domain captain.
   - **Option C:** Build a non-captain pure-SRE ops watchdog (`litellm-tier-guard.timer` + deploy CLI + Uptime Kuma) and formally retire `services/router/`.
   - **Recommendation:** **Option A** (with strict zero-LLM deterministic watchdog underneath), giving clean domain ownership without introducing circular LLM dependence.

2. **Auto-Remediation Bounds:**
   - **Option A (Recommended):** **Bounded, reversible within-matrix failover** — owner may automatically shift an L2 alias to a healthy pre-approved sibling at the same or lower cost tier (and quarantine `402`/`404` deployments when healthy siblings remain), with automatic restoration after 15 min of clean probes; all paid-tier promotions, key/allowlist edits, and systemd restarts strictly escalate to Gustavo.
   - **Option B:** **Observe and alert only (zero auto-mutation)** — owner detects, diagnoses, and alerts with exact remediation commands, leaving all routing changes to human approval.
   - **Option C:** **Expanded auto-remediation** — allow temporary auto-promotion to paid Flash overflow (`gemini-flash-paid`) during free-tier outages under a hard daily spend cap (current paid-key spend cap is **`UNKNOWN`**).
   - **Recommendation:** **Option A** — meets the requirement to detect and self-heal dead free/cheap paths before a human sees a degraded consult, without risking unbudgeted spend or unsafe restarts.

3. **Probe Cadence & Token/Cost Budget:**
   - **Option A (Recommended):** **Tiered cadence** — 5-min probes on critical captain/edge free+cheap slots (15-min JSON-mode canary), 30-min full L1/L2 key-scoped sweep, 60-min (or failure-triggered) paid-overflow canary. Negligible cost (free tiers + pennies/month on `deepseek`/`groq`/`gemini-flash-paid`), ≤10-min detection SLA.
   - **Option B:** **Lower-frequency uniform cadence** — 15-min critical / 60-min full sweep, paid tiers probed only on primary failure. Lower request volume, slower detection (up to 30 min).
   - **Option C:** **High-frequency cadence** — 1–2 min critical probes. Sub-5-min detection, but higher risk of burning free-tier RPM/RPD quotas (`gemini-3.8-flash` is capped at `rpm: 5–10` in [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml#L37-L128)).
   - **Recommendation:** **Option A** — respects AI Studio's tight free RPM limits while guaranteeing detection well inside a 10-minute window.

4. **Long-Term Single Source of Truth for Captain Cascades:**
   - **Option A (Recommended — Two-Phase):** Keep client-side `FALLBACK_CASCADES` in [llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py) for the immediate main-spec fix (preserving test pins and per-model journal visibility), while the new owner's drift detector enforces 1:1 parity with `litellm_config.yaml`; evaluate migrating captains to pure L2 alias routing (`faifo.captain` with router-managed fallbacks) in a follow-up once active health probing is proven.
   - **Option B:** Collapse immediately to LiteLLM-only L2 routing (`faifo.captain`) and delete client-side `FALLBACK_CASCADES["captain"]` now.
   - **Recommendation:** **Option A** — avoids coupling the immediate incident fix to a larger refactor while preventing silent Python-vs-YAML drift starting on day one.

5. **Alerting & Uptime Kuma Integration:**
   - **Option A (Recommended):** Wire `uptime-kuma` (`127.0.0.1:3002`) for the watchdog dead-man's-switch + tier/service status dashboard, paired with [~/scripts/notify.sh](file:///home/aylons/scripts/notify.sh) (`ntfy` + Telegram) for transition alerts (and optionally `felix-notify.service` once its interface — currently **`UNKNOWN`** — is verified).
   - **Option B:** Use `notify.sh` + Track-A operator digest only, leaving Uptime Kuma unused.
   - **Recommendation:** **Option A** — `uptime-kuma` is already running on the host and solves the "who watches the watcher?" dead-man's-switch problem for zero additional infrastructure.

---

## 7. Open Questions for the Operator (Gustavo)

1. **Key Ownership for Domain Captains (`faifo-felix-edge.service`):**
   - **Option A (Recommended):** Mint a dedicated `svc-faifo-captain` virtual key (`/home/aylons/knowledge/litellm_keys/svc-faifo-captain.key`) with `num_retries: 0` and an allowlist scoped strictly to captain cascade models, wired via `faifo-felix-edge.service.d/override.conf`.
   - **Option B:** Reuse an existing service key (`svc-scout.key` or `svc-scout-operator.key`) and expand its allowlist/router_settings.
   - **Option C:** Patch `litellm_opencode.key` (`opencode-desktop`) in place to add `deepseek-reasoner` and captain fallbacks.
   - **Recommendation:** **Option A** — clean blast-radius isolation, matches `svc-operator.key` / `svc-telegram.key` precedent, and allows `num_retries: 0` without affecting Scout scrapers or interactive OpenCode.

2. **Paid Overflow (`gemini-flash-paid`) in the Captain Cascade:**
   - **Option A (Recommended):** Include `litellm/gemini-flash-paid` as Tier 4 (after free `gemini-3.8-flash`, `deepseek`, and `groq-speed`), so paid Gemini Flash is only billed if free Gemini, DeepSeek, AND Groq all fail simultaneously.
   - **Option B:** Exclude `gemini-flash-paid` and keep `litellm/gemini-3.6-flash` (free AI Studio) in Tier 4 — lower cost ceiling, but correlated with free `gemini-3.8-flash` 503s.
   - **Recommendation:** **Option A** — Flash-class pricing is pennies and eliminates correlated free-tier Google outages.

3. **OpenCode CLI Fallback Tier in `_live_llm_consult`:**
   - **Option A (Recommended):** Disable by default (`FAIFO_CAPTAIN_ENABLE_CLI_FALLBACK=0`) and retain the code path only as an opt-in with deduplication + dedicated MCP-free `OPENCODE_CONFIG`, OR remove the CLI block from `_live_llm_consult` entirely.
   - **Option B:** Keep enabled by default with strict deduplication (`cli_candidates` excluding `http_failed_models`), MCP-free `faifo-captain.json`, and 15 s cap inside the 45 s total budget.
   - **Recommendation:** **Option A (disable by default, or remove)** — OpenCode CLI hits the exact same local LiteLLM HTTP proxy, so it adds process/startup failure modes with zero transport diversity.

4. **Total Cascade Latency Budget Target:**
   - **Option A (Recommended):** `45 s` hard wall-clock ceiling (`10–12 s` per model, `0` server retries). Normal healthy response stays 1–4 s; single-provider outage fails over in ~2–12 s; total multi-provider blackout degrades cleanly in ≤45 s (down from 135 s).
   - **Option B:** Tighter `25–30 s` ceiling (`6–8 s` per model) — faster fail-to-degraded, but higher risk of cutting off slower valid JSON generations from `gemini-3.8-flash` (measured at 12.9 s in [litellm_status.json](file:///home/aylons/knowledge/litellm_status.json#L146)) or `deepseek-reasoner`.
   - **Recommendation:** **Option A (45 s ceiling, 10–12 s per model)** — matches observed p95 latency on healthy Gemini Flash without false timeouts.

5. **Scope Check on Two Adjacent Findings (Out of Scope by Default — Confirm):**
   - **5a. `req_fe938bfc6634` (`"BUILD REQUEST: create a new browser_automation procedure..."`):** On 2026-11-18, `classify_consult_intent` classified this as `EXECUTION_REQUEST` because `EXPLICIT_BUILD_HEADERS` ([captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L460-L466)) did not include `"build request"` or `"tool request"`, so `"a live run"` in the acceptance line triggered `EXECUTION_WEAK_MARKERS` at Rule 0. Adding `"build request"` and `"tool request"` to `EXPLICIT_BUILD_HEADERS` is a 2-line improvement, but touches the Nov 18 Rule-0 boundary. **Recommendation:** Include it in this PR (with unit tests proving all Nov 18 execution pins stay green), or defer to a separate follow-up if Gustavo wants Rule 0 frozen.
   - **5b. `sync_unbridged_consults` (`dispatcher.py` L1046–1121):** Currently retro-bridges `scout.captain_consult` rows with `gate_status="DEGRADED_LLM_UNAVAILABLE"` (pinned by `test_dispatcher_bridges_build_but_not_execution_consults`). **Recommendation:** Leave untouched in this spec to honor Cause-3 / Nov 18 test pins; open a separate ticket if Gustavo wants degraded `scout.captain_consult` rows excluded from startup bridging too.

---

## 8. Pre-Implementation Evidence Gaps

Hydrogen's assessment noted two unverified runtime items from the 2026-11-23 incident window:

### Gap 1 — Request-level LiteLLM trace for the `deepseek` call (`13:15:30`–`13:15:55` UTC)
- **Does this design depend on it?** **Partially — affects `deepseek`'s `response_format` handling and Tier-2 placement.**
  - Our timeout fix (`timeout: 12` on `deepseek` in `litellm_config.yaml`, `num_retries: 0`, and client read timeout `12 s`) bounds any DeepSeek stall regardless of root cause.
  - However, if `deepseek/deepseek-v4-flash` specifically stalls or degrades when sent `response_format: {"type": "json_object"}` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L675)) on a large Captain system prompt (rather than experiencing a transient upstream outage at 13:15 UTC), then placing `deepseek` at Tier 2 with `response_format={"type": "json_object"}` would consistently burn 12 s before falling through to `groq-speed`.
- **Read-only check to close before implementation:**
  1. Query `litellm_db` for the incident window:
     ```bash
     docker exec litellm_db psql -U llmproxy -d litellm -c \
       "SELECT request_id, model, model_group, status, \"startTime\", \"endTime\", metadata->>'error_information' AS err
        FROM \"LiteLLM_SpendLogs\"
        WHERE \"startTime\" BETWEEN '2026-11-23 13:14:00' AND '2026-11-23 13:17:30'
        ORDER BY \"startTime\";"
     ```
  2. Run one timed read-only completion test against `http://127.0.0.1:4000/v1/chat/completions` with `model: "deepseek"` and `response_format: {"type": "json_object"}` using a realistic ~3 KB system prompt.
  - **Contingency:** If `deepseek` fails or exceeds 10 s specifically with `response_format`, either omit `response_format` for `deepseek` (relying on `_parse_captain_llm_json`) or swap Tier 2 (`groq-speed`) ahead of Tier 3 (`deepseek`).

### Gap 2 — OpenCode CLI internal logs (`/home/aylons/.local/share/opencode/log/`) for `13:15:55`–`13:16:55` UTC
- **Does this design depend on it?**
  - **No** if Gustavo approves disabling/removing the OpenCode CLI fallback tier (Open Question 3, Option A).
  - **Yes (for sizing CLI startup overhead)** only if Gustavo elects to keep the CLI tier enabled (Option B). We already verified from [~/.config/opencode/opencode.json](file:///home/aylons/.config/opencode/opencode.json#L134-L156) that invoking `opencode run` without `OPENCODE_CONFIG` boots two enabled MCP servers (`toam-procurement` and `homeassistant`) and uses `litellm_opencode.key`, which explains a large fraction of the 30 s timeout even apart from Gemini 503s.
- **Read-only check to close before implementation (only if Option B is chosen):**
  ```bash
  ls -lt /home/aylons/.local/share/opencode/log/ | head -n 10
  # Inspect the log slice covering 2026-11-23T13:15:55Z–13:16:55Z to measure MCP boot vs. LiteLLM wait
  ```
