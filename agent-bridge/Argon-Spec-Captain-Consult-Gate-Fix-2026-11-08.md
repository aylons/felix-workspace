# ARCHITECTURAL SPECIFICATION / EXPORT BRIEF (PASSIVE REFERENCE DOCUMENT)
# DO NOT INGEST AS ACTIVE AGENT PERSONA

# Faifo DomainCaptain Consultation & Gate Lifecycle Remediation Specification

**Target Host:** `bruno-home` (`/home/aylons/projects/faifo`, branch `master` @ `446b2e7`)  
**Date:** 2026-11-08  
**Scope:** Design-only architectural specification for remediating the `DomainCaptain` consultation pipeline, LLM fallback cascade, and Gate 1 / Gate 2 state machine.

---

## 1. Problem Summary

Empirical forensics across the Flash diagnostic assessment ([/tmp/ada-flash-assessment.txt](file:///tmp/ada-flash-assessment.txt)) and the `data/faifo_hub.db` bridge ledger (`hub_requests`) identify **seven compounding defects** (six in the consultation/LLM pipeline plus the structural gate-loop defect):

### 1.1 Hardcoded Incident `elif` Branches Overwriting Live LLM Output (Rank 1)
- **Location:** [`synthesize_meaningful_verdict`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L735-L880) in [captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L735-L880).
- **Root Cause:** Five hardcoded `if/elif` branches—OpinionRoute (`L744-L771`), Amazon (`L774-L798`), ComEd (`L801-L822`), Developer (`L825-L854`), and Uncle Ho (`L857-L878`)—were introduced in commit `1c4343b` to pass offline unit tests in [test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py). Because these branches evaluate **unconditionally at the top of `synthesize_meaningful_verdict`** before inspecting `llm_output` (`L922`), any matching keyword clobbers a valid, substantive live LLM response (`runner_resp`) and replaces `intent_classification`, `summary`, `diagnosis`, `target_files`, and `functional_qa_cmd` with static fixture strings.
- **Empirical Evidence:**
  - In `req_64dd52b64814` (Chicago Tool Library `ctl.*` build request, 22:11:09 UTC), [`DomainCaptain._live_llm_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L469-L643) **succeeded** in ~4s and produced a 13-procedure `ctl.*` specification targeting `services/browser_automation/ctl.py` (persisted in `hub_requests.result_json -> runner_response` and child gate `req_32ac20a8c354`). Line `L801` then matched `"comed"` + `"fetch"` in the prompt text and overwrote the caller-facing verdict with the ComEd template.
  - In `req_b0987212158b` (Amazon resend, 12:54:06 UTC), the live LLM timed out after 45s on OpenCode CLI (`12:54:53 UTC`), fell back to [`_deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309-L352), and matched line `L774` (`"amazon"` + `"asin"`), returning the static unit-test fixture string from commit `1c4343b` disguised as a live LLM response.

### 1.2 The ComEd Substring Trap (Rank 2)
- **Location:** [`synthesize_meaningful_verdict`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L801) in [captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L801).
- **Root Cause:** Line `L801` tests:
  ```python
  elif domain == "browser_automation" and ("comed" in query.lower() or "electricity bill" in query.lower()) and any(k in query.lower() for k in ("how do i", "download", "fetch")):
  ```
  Any prompt to `browser_automation` that mentions `comed.fetch_bill` once as an architectural analogy (as `req_64dd52b64814` did: *"the same way Felix calls `comed.fetch_bill`"*) or even warns against ComEd template bleed (as dispatch consult `req_95d2460ee4cb` did: *"the ComEd / comed.fetch_bill text in your envelope... is template bleed"*) satisfies `"comed"` + `"fetch"` and hijacks `intent` from `BUILD_SPECIFICATION` (correctly computed at [`classify_consult_intent`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L354-L462)) to `CAPABILITY_INQUIRY`.

### 1.3 Static `RE_KNOWN_ENTITIES` Whitelist Missing New Domains (Rank 3)
- **Location:** [`RE_KNOWN_ENTITIES`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L222-L252) and [`extract_grounded_entities`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L255-L347) in [captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L222-L347).
- **Root Cause:** Entity extraction relies on a static 30-item string list (`RE_KNOWN_ENTITIES`) plus `https?://` URLs (`RE_URL`) and slash-delimited file paths (`RE_PATH`). It lacks patterns for bare domain hostnames (`app.chicagotoollibrary.org`), dotted procedure namespaces (`ctl.search`, `ctl.loans`, `ctl.*`), and `req_<hex>` identifiers.
- **Empirical Evidence:** On `req_64dd52b64814`, `referenced_entities` extracted only `["ComEd", "Ada Lovelace", "Felix"]`, omitting `"Chicago Tool Library"`, `"app.chicagotoollibrary.org"`, and all 13 `ctl.*` procedure names.

### 1.4 `FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/groq-speed"` Prepending a 429-Prone Model (Rank 4)
- **Location:** [`FAIFO_CAPTAIN_MODEL_DEFAULT`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L11), [`MODEL_ALIASES`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L14-L64), [`FALLBACK_CASCADES`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L67-L99), and [`get_fallback_chain`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L152-L181) in [llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L11-L181).
- **Root Cause:** Although `FALLBACK_CASCADES["captain"]` (`L68-L72`) was edited in `1c4343b` to list `"litellm/gemini-fast"` first, `FAIFO_CAPTAIN_MODEL_DEFAULT` at `L11` remained `"litellm/groq-speed"`. In [`DomainCaptain.__init__`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L53), `self.model` resolves to `FAIFO_CAPTAIN_MODEL_DEFAULT`, and [`get_fallback_chain`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L172-L174) prepends `resolved_primary` (`litellm/groq-speed`) ahead of `base_chain`.
- **Empirical Evidence:** Every captain consult hits `groq-speed` (`openai/gpt-oss-120b`, 8,000 TPM limit) first and fails with `HTTP 429 RateLimitError` whenever the assembled `CAPTAIN.md` + `memory.md` + query exceeds 8,000 tokens (e.g., `10,355 tokens` on `req_64dd52b64814`).

### 1.5 `degraded_mode` Falsely Reported as `False` on Deterministic Fallback (Rank 5)
- **Location:** [`DomainCaptain._deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309-L352) and [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L791-L881) in [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309-L881).
- **Root Cause:** When `_live_llm_consult` raises an exception (`L806-L808`), `consult()` catches it and calls `runner_resp = self._deterministic_consult(query)`. However, `_deterministic_consult` (`L331-L352`) does **not** set `"degraded_mode": True` in the returned dictionary. At `L881`, `degraded_mode=runner_resp.get("degraded_mode", False) or (is_offline_flag and not self.runner_fn)` evaluates to `False` in production (`is_offline_flag == False`). Furthermore, [`BrowserAutomationAXIConnector.handle_consult`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L534) unconditionally overwrites `res["status"] = "REVIEWED"`.
- **Empirical Evidence:** Both `req_b0987212158b` (12:54:53 UTC timeout) and `req_95d2460ee4cb` (22:19:21 UTC timeout) failed all live LLM tiers, executed `_deterministic_consult`, and returned `"degraded_mode": false` to Felix.

### 1.6 OpenCode CLI Fallback Stalling on Opaque Alias Models (Rank 6)
- **Location:** [`DomainCaptain._live_llm_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L617-L642) in [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L617-L642) and [`FALLBACK_CASCADES`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L67-L99) in [llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L67-L99).
- **Root Cause:** Step 3 of `_live_llm_consult` invokes `/home/aylons/.opencode/bin/opencode run --auto --model <cli_model>` with a 45s timeout using opaque router aliases (`litellm/gemini-fast`, `litellm/free-fast`). Inside OpenCode's agentic CLI loop, these multi-backend router aliases stall until `subprocess.TimeoutExpired` fires at 45s—which is not caught inside the `for cand_model in candidate_models[:2]:` loop (`L621-L640`), aborting `_live_llm_consult` and dropping straight into `_deterministic_consult`.

### 1.7 The Gate-Loop Defect (Compound Architectural Defect)
- **Locations:**
  - [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L814-L864) and [`DomainCaptain.dispatch`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1076-L1122) in [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L814-L1122)
  - [`BrowserAutomationAXIConnector.register`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L92-L407) and [`BrowserAutomationAXIConnector.handle_consult`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L518-L538) in [connector.py](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L518-L538)
  - [`FaifoAXIBroker.submit`](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L635-L656) and [`FaifoAXIBroker.complete`](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L1014-L1080) in [axi_broker.py](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L635-L1080)
  - [`OperatorEdge.start_background`](file:///home/aylons/projects/faifo/services/scout/operator/edge.py#L311-L358) in [edge.py](file:///home/aylons/projects/faifo/services/scout/operator/edge.py#L311-L358) and [`FelixEdgeDaemon.__init__`](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L1569-L1602) in [felix_edge.py](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L1569-L1602)
- **Root Cause Breakdown (Why Dispatching Mints a Brand-New Gate):**
  1. **No Domain Dispatch Procedure & Consult-Path Re-Entry:** `browser_automation` registers `browser_automation.consult` with `auto_evolve = bool(params.get("auto_evolve", False))` ([connector.py#L524](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L524)), which forces every gap-detecting consult to submit an `operator.gate_dispatch` child request ([captain.py#L842-L848](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L842-L848)). Unlike `scout` (which registers `scout.captain_dispatch` at [catalog_sync.py#L274-L303](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py#L274-L303)), `browser_automation` exposes **no** `browser_automation.captain_dispatch` or gate-settlement procedure. Consequently, when Gustavo instructed Felix to dispatch `req_acb996ac8326` (Amazon) and `req_32ac20a8c354` (CTL), Felix had to send follow-up `browser_automation.consult` requests (`req_49731f47b74e` and `req_95d2460ee4cb`) containing natural-language prose (*"consider gate req_32ac20a8c354 DISPATCHED, effective now, and proceed to build"*).
  2. **`DomainCaptain.consult` Is Blind to Existing Gates and Dispatch Directives:** [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L676-L864) treats every incoming call as a brand-new consultation. It neither parses `gate_req_id` / dispatch intent from the request nor checks `hub_requests` for an existing open gate for the same spec/parent. When `req_95d2460ee4cb` arrived at 22:18:33 UTC:
     - `_live_llm_consult` timed out after 45s on OpenCode CLI (`22:19:21 UTC`) and degraded to [`_deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309-L352).
     - `_deterministic_consult` (`L342-L352`) returned `gap_detected: True` with the hardcoded fallback `"target_files": ["services/browser_automation/core/probes.py"]` (`L350`) and `"spec_title": "Implement For Ada Lovelace..."` (`L347`), wiping out the original `req_64dd52b64814` spec's `["services/browser_automation/ctl.py", ...]`.
     - Because `auto_evolve` was `False`, `consult()` at `L842-L848` minted a **second** `operator.gate_dispatch` (`req_b647c3bf8b6b`) with `target_files: ["services/browser_automation/core/probes.py"]`, while `synthesize_meaningful_verdict` (`L801`) again matched `"comed"` + `"fetch"` in Felix's warning about ComEd template bleed.
  3. **Cross-Process Ephemeral `_completion_hooks` & Unpolled `operator` / `opencode` Queues:**
     - [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L863) registers `_on_gate_dispatch_settled` in `self.broker._completion_hooks` ([axi_broker.py#L220](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L220)), which is an **in-memory Python dict** local to a single `FaifoAXIBroker` object.
     - Inside [`FelixEdge.axi_submit`](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L477-L509), non-deterministic local handlers run in a daemon thread (`_bg_local_runner`), while `faifo-operator-edge.service` ([edge.py#L117](file:///home/aylons/projects/faifo/services/scout/operator/edge.py#L117)) runs in a **separate OS process** (PID 280161) with its own `FaifoAXIBroker` instance whose `_completion_hooks` dict is empty.
     - Neither [`OperatorEdge.start_background`](file:///home/aylons/projects/faifo/services/scout/operator/edge.py#L311-L358) nor [`FelixEdgeDaemon`](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L1569-L1620) starts `dispatcher.start_background_poller()` or `AXIWorkerRelay.start_background()` (both were only wired in the retired monolith [services/scout/api/server.py#L1539-L1576](file:///home/aylons/projects/faifo/services/scout/api/server.py#L1539-L1576)). As a result, `req_32ac20a8c354`, `req_55096087f607`, and `req_b647c3bf8b6b` remained permanently stuck in `state = 'QUEUED'` on `faifo_hub.db`.
  4. **Broker TTL Override Bug Ignoring Procedure `default_ttl_sec`:** In [`FaifoAXIBroker.submit`](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L645-L655), `ttl_sec: float = 1800.0` is hardcoded in the method signature and `ttl_expires_at = now + ttl_sec` is computed **before** reading `proc_row["default_ttl_sec"]`. Even though `operator.gate_dispatch` is registered with `default_ttl_sec=86400.0` ([dispatcher.py#L171](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py#L171)), `captain.py#L842` omits `ttl_sec`, causing every gate to expire in 1800s (30 minutes)—which is why Amazon gate `req_acb996ac8326` (created `12:54:53 UTC`) transitioned to `EXPIRED` at `13:24:53 UTC`.

---

## 2. Design Principles

1. **Live LLM Output Is Authoritative When Present:** Whenever `llm_output` contains a non-empty `analysis` from a live LLM (`not degraded_mode`), [`synthesize_meaningful_verdict`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L692) must use the LLM's `analysis`, `spec_title`, `target_files`, and `functional_qa_cmd` directly. It must never overwrite live LLM output with pattern-matched templates.
2. **Test Fixtures Must Never Run in Production Paths:** Hardcoded incident synthesis branches in [captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L743-L879) exist solely for deterministic offline pytest suites (`PYTEST_CURRENT_TEST` or `FAIFO_OFFLINE_MODE=1`). In live production (`not is_offline`), they must be completely unreachable.
3. **Named Gemini Tiers First, DeepSeek Fallback, Zero Opaque Aliases in CLI:** Captain LLM calls must use explicit named Gemini tiers (`litellm/gemini-3.8-flash`, `litellm/gemini-3.6-flash`) followed by `litellm/deepseek` and `litellm/deepseek-reasoner`. Opaque multi-provider router aliases (`free-fast`, `gemini-fast`, `groq-speed`) must never be used as the Captain default or passed to `opencode run --model`.
4. **Honest Degraded Signaling:** Any fallback to [`_deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309) or offline synthesis must set `degraded_mode: True` in both `runner_resp` and the top-level verdict, and must never overwrite `res["status"]` to mask gate or degraded states.
5. **A Gate Is a Durable SQLite State Machine, Not a Conversational Message or In-Memory Closure:** Gate state transitions must be persisted in `faifo_hub.db` (`hub_requests`) and `pending_approvals`, driven by deterministic broker state transitions rather than process-local Python closures (`_completion_hooks`) that vanish across processes or service restarts.
6. **Idempotent, Terminal Gate Dispatch:** Dispatching a gate (whether via `operator.gate_dispatch` settlement, `<domain>.captain_dispatch`, or a follow-up `<domain>.consult` referencing an existing `gate_req_id` / `consult_req_id`) must transition the **existing** gate to `COMPLETED (DISPATCH)` and launch **at most one** `opencode.execute_task` build per `consult_req_id`. Re-dispatching an already-dispatched gate or consult must return the existing `hacker_task` idempotently and must **never** mint a second `operator.gate_dispatch`.

---

## 3. Detailed Design Per Defect

### 3.1 Defect 1 & 2: Gate Hardcoded Incident Branches to Offline Mode & Prioritize Live `llm_output`
- **File & Symbol:** [`synthesize_meaningful_verdict`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L692-L981) in [services/scout/faifo/captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py).
- **Lines to Modify:** `L737-L972`.
- **New Logic:**
  1. Compute two flags at the entry of `synthesize_meaningful_verdict`:
     ```python
     is_offline_test = bool(
         os.environ.get("PYTEST_CURRENT_TEST")
         or os.environ.get("FAIFO_OFFLINE_MODE") == "1"
     )
     has_live_llm = bool(
         llm_output
         and isinstance(llm_output, dict)
         and not llm_output.get("degraded_mode", False)
         and not degraded_mode
         and str(llm_output.get("analysis") or "").strip()
         and not str(llm_output.get("analysis") or "").startswith("Evaluated query ")
     )
     ```
  2. **Branch 1 — Authoritative Live LLM Path (`if has_live_llm:`):**
     - Preserve `intent = classify_consult_intent(query, extracted)` (if `llm_output.get("gap_detected")` is `True` and `intent == "CAPABILITY_INQUIRY"`, promote `intent = "BUILD_SPECIFICATION"`).
     - Set `diagnosis = str(llm_output["analysis"]).strip()`.
     - Set `spec_title = str(llm_output.get("spec_title") or "").strip()`.
     - Build `summary` from `spec_title` and primary grounded entities (`f"{resolved_persona} completed {intent.lower().replace('_', ' ')} for {caller}: {spec_title or ent_label}."`, ensuring `len(summary) >= 40`).
     - Set `tgt_files = list(llm_output.get("target_files") or target_files or [f"services/{domain}/"])`.
     - Set `qa_cmd = llm_output.get("functional_qa_cmd") or functional_qa_cmd or "python3 -m pytest tests/ -k 'not live' -q"`.
     - Set `grounding = list(domain_grounding_refs or tgt_files or [f"services/{domain}/CAPTAIN.md"])`.
     - Set `feasibility = feasibility_verdict or ("ACTIONABLE_NOW" if auto_evolve else "REQUIRES_HACKER_BUILD")`.
     - Set `action_type = proposed_action_type or ("SUMMON_HACKER" if (llm_output.get("gap_detected") and auto_evolve) else ("ESCALATE_OPERATOR_GATE" if llm_output.get("gap_detected") else "ANSWER_COMPLETE"))`.
     - Preserve `target_files` and `functional_qa_cmd` in `candidate_verdict["proposed_action"]` whenever `final_action_type in ("SUMMON_HACKER", "ESCALATE_OPERATOR_GATE")` (fixing `L970-L971`, which currently clears `target_files` and `functional_qa_cmd` when `auto_evolve=False`).
  3. **Branch 2 — Offline Test Fixtures (`elif is_offline_test:`):**
     - Execute the five incident `if/elif` blocks (`L744-L878`) **only** when `is_offline_test` is `True` and `not has_live_llm`.
     - **Fix the ComEd condition at `L801` even in offline mode:**
       - Do **not** match ComEd if `intent == "BUILD_SPECIFICATION"` or if `"comed"` appears only as an analogy (`"same way"`, `"like comed"`, `"as with comed"`, `"template bleed"`, `"not part of this build"`), or when another domain subject (`ctl.`, `chicagotoollibrary`, `amazon`, `menards`, `homedepot`, `temu`) is present.
  4. **Branch 3 — Production Degraded Deterministic Fallback (`else:`):**
     - Used when `not has_live_llm` in production (LLM outage/timeout). Synthesizes a grounded degraded verdict with `degraded_mode = True`.
- **What Must NOT Change:**
  - `MEANINGFUL_CONSULT_VERDICT_SCHEMA` ([captain_conversation.py#L33-L187](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L33-L187)) field names, required keys, and minimum string lengths (`summary >= 40`, `diagnosis_or_critique >= 60`).
  - All 5 offline tests in [tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py#L31-L248) must continue to pass without modification under pytest.

### 3.2 Defect 3: Grounded Entity Extraction for New Domains, FQDNs, and Dotted Procedures
- **File & Symbol:** [`extract_grounded_entities`](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L255-L347) in [services/scout/faifo/captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py).
- **Lines to Modify:** `L205-L347`.
- **New Logic:**
  Add three deterministic regex extractors (<1ms overhead) to [captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L205-L225) and invoke them in `extract_grounded_entities`:
  1. `RE_FQDN = re.compile(r"\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:org|com|net|io|gov|edu|ai|local)\b", re.IGNORECASE)` — extracts bare hostnames such as `app.chicagotoollibrary.org`.
  2. `RE_DOTTED_PROC = re.compile(r"\b([a-z][a-z0-9_]{1,30})\.(?:\*|[a-z][a-z0-9_*]{1,40})\b")` — extracts dotted procedure names and wildcard suites (`ctl.*`, `ctl.search`, `ctl.loans`, `browser_automation.amazon_lookup`), excluding file extensions matched by `RE_PATH`.
  3. `RE_AXI_ID = re.compile(r"\b(?:req|trace|conv)_[a-f0-9]{8,16}\b", re.IGNORECASE)` — extracts AXI request/gate IDs (`req_32ac20a8c354`, `req_64dd52b64814`).
  4. **Analogy Exclusion Filter:** In `extract_grounded_entities` (`L283-L286`), if a known entity (`"ComEd"`) appears solely inside an analogy clause (`r"(?:same way .*? calls|like|as with|template bleed)[^.\n]{0,60}\bcomed\b"`) while primary domain entities (`ctl.*`, `app.chicagotoollibrary.org`, `Amazon`, etc.) exist, omit `"ComEd"` from `referenced_entities` (or place it last so it never headlines `summary`).
- **What Must NOT Change:**
  - Return dict shape `{"referenced_entities": List[str], "observed_symptoms_or_criteria": List[str]}` and existing extractors (`RE_CRITERIA_NUM`, `RE_ASIN`, `RE_UA`, `RE_PORT`, `RE_PATH`, `RE_ERROR_SIG`).

### 3.3 Defect 4 & 6: Captain Model Cascade (`gemini-3.8-flash` Named Tiers First, DeepSeek Fallback, No Opaque Aliases)
- **Files & Symbols:**
  - [`FAIFO_CAPTAIN_MODEL_DEFAULT`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L11), [`FAIFO_HACKER_MODEL_DEFAULT`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L12), [`MODEL_ALIASES`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L14-L64), [`FALLBACK_CASCADES`](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L67-L99) in [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py).
  - [`DomainCaptain._live_llm_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L517-L642) in [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py).
- **Lines to Modify:**
  - [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L11-L99)
  - [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L517-L642)
- **New Logic:**
  1. In [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L11-L99), apply Gustavo's standing model rule (named Gemini tiers first, DeepSeek fallback, never opaque aliases `free-fast` / `gemini-fast` / `groq-speed` as Captain primary or CLI fallback):
     ```python
     FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/gemini-3.8-flash"
     FAIFO_HACKER_MODEL_DEFAULT = "litellm/gemini-3.8-flash"

     # Update captain & hacker role aliases in MODEL_ALIASES (L16-L52):
     # mendeleev.captain, kimquy.captain, hoankiem.captain, bancada.captain,
     # faifo-captain, developer.captain -> "litellm/gemini-3.8-flash"
     # faifo-hacker, bancada.fast, developer.fast -> "litellm/gemini-3.8-flash"

     FALLBACK_CASCADES: Dict[str, List[str]] = {
         "captain": [
             "litellm/gemini-3.8-flash",
             "litellm/gemini-3.6-flash",
             "litellm/deepseek",
             "litellm/deepseek-reasoner",
         ],
         "hacker": [
             "litellm/gemini-3.8-flash",
             "litellm/deepseek",
             "litellm/gemini-3.6-flash",
         ],
         ...
     }
     ```
  2. Define `OPENCODE_BANNED_OPAQUE_ALIASES = {"free-fast", "gemini-fast", "groq-speed", "fast", "casabot-fast"}` in [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py) and add `filter_opencode_cli_models(models: List[str]) -> List[str]` to strip banned opaque aliases before any `opencode run` invocation.
  3. In [`DomainCaptain._live_llm_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L519-L642):
     - **Remove Step 1 (`import litellm` unconfigured SDK call at `L519-L536`)** so execution goes directly to the local LiteLLM HTTP proxy (`http://127.0.0.1:4000/v1/chat/completions`, `L538-L615`).
     - In Step 2 (`L579-L600`), wrap `self._parse_captain_llm_json(raw_output, query)` in `try ... except (ValueError, KeyError): continue` so a malformed JSON output on one model falls back to the next named model in `candidate_models`.
     - In Step 3 (OpenCode CLI fallback, `L617-L640`), iterate over `filter_opencode_cli_models(candidate_models)[:2]` (`["litellm/gemini-3.8-flash", "litellm/deepseek"]`) and wrap `subprocess.run(..., timeout=30)` in `try ... except subprocess.TimeoutExpired: continue` so a CLI hang on one model tries the next instead of aborting.
- **What Must NOT Change:**
  - `resolve_model`, `strip_litellm_prefix`, `ensure_litellm_prefix`, `is_retryable_http_status`, `is_retryable_stderr` function signatures in [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L130-L197).

### 3.4 Defect 5: Honest `degraded_mode` Signaling & Preserving Consult Status
- **Files & Symbols:**
  - [`DomainCaptain._deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L309-L352) and [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L791-L935) in [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py).
  - [`BrowserAutomationAXIConnector.handle_consult`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L518-L538) in [services/browser_automation/connector.py](file:///home/aylons/projects/faifo/services/browser_automation/connector.py).
- **Lines to Modify:**
  - [services/scout/faifo/captain.py#L331-L352](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L331-L352) and [services/scout/faifo/captain.py#L795-L890](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L795-L890)
  - [services/browser_automation/connector.py#L534-L538](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L534-L538)
- **New Logic:**
  1. In [`DomainCaptain._deterministic_consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L331-L352), add `"degraded_mode": True` and `"degraded": True` to both return dicts (`L331` and `L343`).
  2. In [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L814), when `runner_resp.get("degraded_mode")` is `True` in live production (`not is_offline_flag and not self.runner_fn`), **do not** submit an `operator.gate_dispatch` with the bogus fallback `target_files: ["services/<domain>/core/probes.py"]`. Set `gate_status = "DEGRADED_LLM_UNAVAILABLE"` and `degraded_mode = True` so LLM outages never mint corrupt gates.
  3. In [`BrowserAutomationAXIConnector.handle_consult`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L534-L538), do not overwrite `res["status"]` when `res.get("status") == "DISPATCHED"`, and do not inject `"recommended_procedure": "browser_automation.list_procedures"` when `res.get("gap_detected")` is `True`.

---

## 4. Gate Lifecycle State Machine

### 4.1 States & Lifecycle Transitions

A Gate 1 (`operator.gate_dispatch`) and its associated consultation (`<domain>.consult`) and build (`opencode.execute_task`) progress through a strict, monotonic state machine stored in `faifo_hub.db` (`hub_requests`) and `operator_sessions.db` (`pending_approvals`):

```mermaid
stateDiagram-v2
    [*] --> SPEC_GATED: Captain consult (gap_detected=True, auto_evolve=False)<br/>mints operator.gate_dispatch (QUEUED -> ACKNOWLEDGED)
    SPEC_GATED --> DISPATCHED_EXECUTING: 1. Telegram Card [Launch Hacker] (g1:tok:go)<br/>2. Explicit <domain>.captain_dispatch(gate_req_id/consult_req_id)<br/>3. Follow-up <domain>.consult with dispatch intent + gate_req_id
    SPEC_GATED --> DROPPED: Operator clicks [Dismiss] (g1:tok:drop) or /reject
    SPEC_GATED --> EXPIRED: TTL elapsed (86400s for gates, 604800s for governance)
    DISPATCHED_EXECUTING --> DISPATCHED_EXECUTING: Duplicate dispatch call (Idempotent No-Op:<br/>returns existing hacker_task req_id, 0 new gates)
    DISPATCHED_EXECUTING --> GATE2_AWAITING_DEPLOY: AXIWorkerRelay finishes worktree build +<br/>Captain verify_hacker_worktree QA passes -> operator.gate_deploy
    DISPATCHED_EXECUTING --> BUILD_FAILED: Max hacker retries exceeded or firewall/regression violation
    GATE2_AWAITING_DEPLOY --> DEPLOYED: Operator clicks [Deploy] (g2:tok:deploy) -> AutonomousDeployer
    GATE2_AWAITING_DEPLOY --> DISPATCHED_EXECUTING: Operator clicks [Retry] (g2:tok:retry) with feedback
    GATE2_AWAITING_DEPLOY --> REJECTED_CLEANED: Operator clicks [Reject] (g2:tok:reject) -> worktree/branch pruned
```

| State | `hub_requests` (`operator.gate_dispatch`) | `hub_requests` (`opencode.execute_task`) | Triggering Actor & Surface | Transition Action |
| :--- | :--- | :--- | :--- | :--- |
| **`SPEC_GATED`** (`AWAITING_OPERATOR_DISPATCH`) | `QUEUED` $\to$ `ACKNOWLEDGED` | *(None)* | `DomainCaptain.consult` (`gap_detected=True`, `auto_evolve=False`, `degraded_mode=False`) | Mints **at most one** active `operator.gate_dispatch` child per `(domain, capability_title)` or `consult_req_id`. |
| **`DISPATCHED_EXECUTING`** (`EXECUTING`) | `COMPLETED` (`result.action = "DISPATCH"`) | `QUEUED` $\to$ `PROCESSING` (claimed by `AXIWorkerRelay`) | **1. Operator via Telegram Card:** `g1:<tok>:go`<br/>**2. Operator via Felix RPC:** `<domain>.captain_dispatch`<br/>**3. Operator via Felix Consult:** `<domain>.consult` referencing `gate_req_id` | Settles `operator.gate_dispatch` to `COMPLETED`, resolves `pending_approvals` to `APPROVED`, and submits **one** `opencode.execute_task` (`parent_req_id = consult_req_id`). |
| **`DROPPED`** | `REJECTED` (`result.action = "DROP"`) | *(None)* | Operator via Telegram `g1:<tok>:drop` or `/reject <gate_req_id>` | Terminal rejection; no Hacker task spawned. |
| **`EXPIRED`** | `EXPIRED` (`state_reason = "TTL expired"`) | *(None)* | Broker TTL sweep (`ttl_expires_at < now`) | Explicit late operator dispatch via `<domain>.captain_dispatch(gate_req_id=...)` may still hydrate from `consult_req_id`. |
| **`GATE2_AWAITING_DEPLOY`** (`AWAITING_OPERATOR_DEPLOY`) | `COMPLETED` | `WAITING_APPROVAL` (child `operator.gate_deploy` queued) | `AXIWorkerRelay` completion $\to$ `DomainCaptain.handle_hacker_completion` $\to$ `verify_hacker_worktree` | Runs offline pytest baseline + `functional_qa_cmd`; emits Gate 2 card (`operator.gate_deploy`). |
| **`DEPLOYED`** | `COMPLETED` | `COMPLETED` (`operator.gate_deploy` settled `DEPLOY`) | Operator via Telegram `g2:<tok>:deploy` | `AutonomousDeployer.deploy` merges branch, syncs catalog, restarts daemon. |

### 4.2 The Dispatch Contract (Procedures, Payload, Idempotency Key)

All three operator dispatch surfaces converge on [`DomainCaptain.dispatch`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1076-L1122):

1. **Canonical RPC Procedure (`<domain>.captain_dispatch`):**
   - Register `browser_automation.captain_dispatch` in [`BrowserAutomationAXIConnector.register`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L92-L407) (and `developer.captain_dispatch` in [`DeveloperAXIConnector.register_all`](file:///home/aylons/projects/faifo/services/developer/connector.py#L72-L350), matching `scout.captain_dispatch` in [catalog_sync.py#L274-L303](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py#L274-L303)).
   - **Parameters:** `{"gate_req_id"?: str, "consult_req_id"?: str, "model"?: str, "custom_instructions"?: str, "caller"?: str}`.
   - **Idempotency Key:** `consult_req_id` (resolved directly or via `gate_req.params["consult_req_id"]` / `gate_req["parent_req_id"]`).
2. **Consult-Path Dispatch Interceptor in [`DomainCaptain.consult`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L693):**
   - At the start of `DomainCaptain.consult`, before calling `_live_llm_consult` or `_deterministic_consult`, run `_detect_and_handle_gate_dispatch(query, caller, consult_req_id)`:
     - Match explicit `gate_req_id` in params OR regex `r"\b(?:gate|consult(?:_result)?)\s+(req_[a-f0-9]{12})\b"` in `query` accompanied by dispatch markers (`"dispatched"`, `"operator dispatch"`, `"proceed to build"`, `"build now"`).
     - Resolve the referenced `gate_req_id` and its parent `orig_consult_id` from `faifo_hub.db`.
     - **Short-Circuit to `self.dispatch(gate_req_id=target_gate_id, consult_req_id=orig_consult_id, caller=caller, custom_instructions=query)`:**
       - Hydrate `spec_title`, `hacker_prompt`, `target_files`, and `functional_qa_cmd` from `orig_consult_id`'s stored `runner_response` (e.g., `["services/browser_automation/ctl.py", ...]`).
       - Settle `target_gate_id` to `COMPLETED` (if non-terminal) and spawn (or return existing) `opencode.execute_task`.
       - Return `status = "DISPATCHED"`, `gate_status = "DISPATCHED"`, `gate_req_id = target_gate_id`, `hacker_task = dispatch_res["hacker_task"]`—**never** calling `_deterministic_consult` and **never** minting a new `operator.gate_dispatch`!
3. **Database-Backed Idempotency in [`DomainCaptain.dispatch`](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1076-L1122):**
   - Query `hub_requests` for any existing `opencode.execute_task` row with `parent_req_id = consult_req_id` and `state NOT IN ('CANCELLED', 'REJECTED', 'FAILED', 'EXPIRED')`.
   - If found, settle `gate_req_id` to `COMPLETED` (if not already terminal) and return the existing `hacker_task` with `"idempotent_replay": True` (**0 new tasks, 0 new gates**).
   - When hydrating from `consult_req_id` (`L1095-L1100`), read `spec_rec = res.get("runner_response") or res` so `target_files`, `spec_title`, `hacker_prompt`, and `functional_qa_cmd` come from the authoritative LLM output rather than any top-level envelope field.
4. **Cross-Process Settlement in [`OperatorDispatcher.handle_gate_callback`](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py#L741-L786):**
   - When `g1:<tok>:go` settles `operator.gate_dispatch` to `COMPLETED` inside `faifo-operator-edge.service`, `handle_gate_callback` directly invokes `DomainCaptain(domain=domain, ...).dispatch(gate_req_id=req_id, consult_req_id=consult_req_id, model=model)` rather than relying on in-memory `broker._completion_hooks` across separate OS processes. Because `dispatch()` is idempotent, even if an in-process completion hook also fires, only one `opencode.execute_task` is ever created.

### 4.3 TTL / Expiry Handling & Daemon Poller Wiring

1. **Fix `FaifoAXIBroker.submit` Default TTL Inheritance ([axi_broker.py#L645-L715](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py#L645-L715)):**
   - Change `ttl_sec: Optional[float] = None` in `FaifoAXIBroker.submit`.
   - After loading `proc_row` (`L684-L687`), compute `effective_ttl = float(ttl_sec) if ttl_sec is not None else (float(proc_row["default_ttl_sec"]) if (proc_row and proc_row["default_ttl_sec"]) else 1800.0)` and `ttl_expires_at = now + effective_ttl`.
   - Set `default_ttl_sec=604800.0` (7 days) on `operator.request_approval` ([dispatcher.py#L109-L130](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py#L109-L130)) and keep `default_ttl_sec=86400.0` (24 hours) on `operator.gate_dispatch` and `operator.gate_deploy`.
2. **Start Background Gate Poller in `OperatorEdge` ([services/scout/operator/edge.py#L353-L358](file:///home/aylons/projects/faifo/services/scout/operator/edge.py#L353-L358)):**
   - Call `self.dispatcher.start_background_poller(interval_sec=2.0)` in `OperatorEdge.start_background()` and `self.dispatcher.stop_background_poller()` in `OperatorEdge.stop()`.
3. **Start `AXIWorkerRelay` in `FelixEdgeDaemon` ([services/scout/api/felix_edge.py#L1598-L1630](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L1598-L1630)):**
   - Start `AXIWorkerRelay(broker=self.edge.broker, repo_root=self.edge.root, on_task_settled=...)` when `FelixEdgeDaemon` starts with `sync_catalog=True` so `opencode.execute_task` jobs are polled and executed in `.worktrees/task-<req_id>`.

### 4.4 Composition with Planned Per-Captain Telegram Bots (`DomainCaptainBot`)

Aligning strictly with [docs/agent_sync/argon_prompt_captain_telegram_bot_architecture.txt](file:///home/aylons/projects/faifo/docs/agent_sync/argon_prompt_captain_telegram_bot_architecture.txt):
- **Domain Tagging on All Gate Requests:** Include `"domain": self.domain` in both `operator.gate_dispatch` ([captain.py#L833](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L833)) and `operator.gate_deploy` ([captain.py#L1393-L1402](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1393-L1402)).
- **Per-Captain Transport Lookup:** In [`OperatorDispatcher.poll_and_dispatch_gates`](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py#L589-L596), prefer `transport_telegram_gustavo_<domain>` when registered in `OperatorSessionStore` by a `DomainCaptainBot` instance, falling back to `transport_telegram_gustavo` (`@bruno_vps_bot`) when unconfigured.
- **Unified Settlement Path:** Whether Gustavo taps `[🚀 Launch Hacker]` on a `DomainCaptainBot` card, on `@bruno_vps_bot`, or instructs Felix to dispatch via AXI, all paths call the same idempotent `DomainCaptain.dispatch(gate_req_id=..., consult_req_id=...)`.

---

## 5. Test & Acceptance Plan

### 5.1 Unit & Regression Tests (`python3 -m pytest tests/ -k "not live"`)

1. **`test_incident_branches_inert_when_live_llm_output_present`** ([tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py)):
   - Call `synthesize_meaningful_verdict` with `domain="browser_automation"`, `degraded_mode=False`, the CTL query (`req_64dd52b64814`, containing `"comed.fetch_bill"`), and `llm_output` containing the 13-procedure `ctl.*` plan (`target_files=["services/browser_automation/ctl.py"]`).
   - **Assert:** `verdict["intent_classification"] == "BUILD_SPECIFICATION"`, `"ComEd"` is absent from `summary` and `diagnosis_or_critique`, `diagnosis_or_critique == llm_output["analysis"]`, and `proposed_action["target_files"] == ["services/browser_automation/ctl.py"]`.
2. **`test_comed_analogy_does_not_hijack_subject_or_intent`** ([tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py)):
   - Pass the `req_64dd52b64814` CTL query (`"the same way Felix calls comed.fetch_bill"`) to `extract_grounded_entities`, `classify_consult_intent`, and `synthesize_meaningful_verdict`.
   - **Assert:** `classify_consult_intent` returns `"BUILD_SPECIFICATION"`; `referenced_entities` includes `"app.chicagotoollibrary.org"` and `"ctl.*"`; verdict does not match the ComEd inquiry branch.
3. **`test_degraded_mode_true_whenever_deterministic_fallback_runs`** ([tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py)):
   - Mock `_live_llm_consult` to raise `RuntimeError("LLM timeout")` with `PYTEST_CURRENT_TEST` unset.
   - **Assert:** `captain.consult(...)` returns `degraded_mode is True`, `runner_response["degraded_mode"] is True`, and spawns **zero** `operator.gate_dispatch` requests targeting `core/probes.py`.
4. **`test_captain_model_cascade_named_gemini_first_no_opaque_cli_aliases`** ([tests/test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py)):
   - **Assert:** `FAIFO_CAPTAIN_MODEL_DEFAULT == "litellm/gemini-3.8-flash"`, `get_fallback_chain(role="captain") == ["litellm/gemini-3.8-flash", "litellm/gemini-3.6-flash", "litellm/deepseek", "litellm/deepseek-reasoner"]`, and `filter_opencode_cli_models` strips `gemini-fast`, `free-fast`, and `groq-speed`.
5. **`test_dispatch_gate_twice_yields_one_transition_and_no_new_gate`** ([tests/test_two_gate_operator_hmi.py](file:///home/aylons/projects/faifo/tests/test_two_gate_operator_hmi.py)):
   - Create a gated consult (`consult_req_id`, `gate_req_id`) with `target_files=["services/browser_automation/ctl.py"]`.
   - Dispatch first via `browser_automation.captain_dispatch(gate_req_id=gate_req_id)` and second via `browser_automation.consult(query=f"consider gate {gate_req_id} DISPATCHED, effective now, and proceed to build")` (`req_95d2460ee4cb` pattern).
   - **Assert:** Exactly **one** `opencode.execute_task` row exists in `hub_requests`; both calls return the same `hacker_task["req_id"]`; **zero** new `operator.gate_dispatch` rows are minted; `gate_req_id` is `COMPLETED`; and `target_files` is `["services/browser_automation/ctl.py"]`.

### 5.2 Live Acceptance Re-Runs on `bruno-home`

1. **Replay CTL Consult (`req_64dd52b64814` exact text):** Must return in `<10s` via `gemini-3.8-flash` with `intent_classification: "BUILD_SPECIFICATION"`, `degraded_mode: false`, a CTL-grounded `summary` and `analysis` (zero ComEd bleed), `target_files: ["services/browser_automation/ctl.py", ...]`, and a 24h `operator.gate_dispatch`.
2. **Replay Amazon Brief (`req_b0987212158b` exact text):** Must return a genuine live `gemini-3.8-flash` analysis (`degraded_mode: false`), verified distinct from the static unit-test fixture string in `captain_conversation.py#L780-L787`.
3. **Live Gate Dispatch Transition:** Dispatching the CTL gate must transition the existing gate row to `COMPLETED`, spawn exactly one `opencode.execute_task` targeting `services/browser_automation/ctl.py` claimed by `AXIWorkerRelay`, and mint **zero** new gates.

---

## 6. Rollout Plan

### 6.1 Files Touched
- [services/scout/core/llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py) (`L11-L99`: named Gemini tiers first, DeepSeek fallback, `filter_opencode_cli_models`)
- [services/scout/faifo/captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py) (`L205-L347`: `RE_FQDN`, `RE_DOTTED_PROC`, `RE_AXI_ID`; `L735-L972`: prioritize live `llm_output`, gate incident branches to `is_offline_test`, fix ComEd trap)
- [services/scout/faifo/captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py) (`L309-L352`: `degraded_mode: True`; `L519-L642`: named CLI models & timeout catch; `L693-L864`: consult-path gate-dispatch interceptor & gate deduplication; `L1076-L1122`: idempotent `dispatch()`)
- [services/scout/faifo/axi_broker.py](file:///home/aylons/projects/faifo/services/scout/faifo/axi_broker.py) (`L645-L715`: inherit `proc_row["default_ttl_sec"]` when `ttl_sec is None`)
- [services/browser_automation/connector.py](file:///home/aylons/projects/faifo/services/browser_automation/connector.py) (`L92-L407`, `L518-L605`: register `browser_automation.captain_dispatch`, preserve gate/dispatch status)
- [services/scout/operator/dispatcher.py](file:///home/aylons/projects/faifo/services/scout/operator/dispatcher.py) (`L109-L130`: 7-day approval TTL; `L589-L596`: per-captain transport lookup; `L741-L786`: direct cross-process `captain.dispatch()` call)
- [services/scout/operator/edge.py](file:///home/aylons/projects/faifo/services/scout/operator/edge.py) (`L353-L358`: start `dispatcher.start_background_poller()`)
- [services/scout/api/felix_edge.py](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py) (`L1598-L1630`: start `AXIWorkerRelay.start_background()`)
- [tests/test_captain_meaningful_response.py](file:///home/aylons/projects/faifo/tests/test_captain_meaningful_response.py), [tests/test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py), [tests/test_two_gate_operator_hmi.py](file:///home/aylons/projects/faifo/tests/test_two_gate_operator_hmi.py)

### 6.2 Service Restarts & Queue Cleanup
1. Cancel duplicate/corrupt re-gates `req_55096087f607` and `req_b647c3bf8b6b` in `data/faifo_hub.db`.
2. Restart active perimeter services:
   ```bash
   sudo systemctl restart faifo-felix-edge.service
   sudo systemctl restart faifo-operator-edge.service
   ```

### 6.3 Migration / Compat Risks & Parked Builds
- **Compat Risk:** Update unit assertions in [tests/test_llm_fallback.py](file:///home/aylons/projects/faifo/tests/test_llm_fallback.py#L28-L65) that assert `FAIFO_CAPTAIN_MODEL_DEFAULT == "litellm/groq-speed"`.
- **Parked Until Acceptance Passes:** Both the Amazon lookup build (`browser_automation.amazon_lookup`) and the Chicago Tool Library 13-procedure build (`services/browser_automation/ctl.py`), plus backlog items P1–P5, remain **PARKED** until the offline test suite and all three live acceptance re-runs pass.

---

## 7. Open Questions for Gustavo (Maximum 3)

1. **`auto_evolve` Default for `browser_automation.consult` When Called by Felix:**
   [`BrowserAutomationAXIConnector.handle_consult`](file:///home/aylons/projects/faifo/services/browser_automation/connector.py#L524) currently defaults `auto_evolve=False` (pausing at Gate 1 before spawning Hacker), whereas `scout.captain_consult` ([catalog_sync.py#L206-L211](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py#L206-L211)) defaults `auto_evolve=True` for non-operator callers (building immediately in a worktree and gating only at Gate 2 pre-deploy). Under your standing order for Felix + Ada, should `browser_automation.consult` keep Gate 1 (`auto_evolve=False` by default) or default `auto_evolve=True` for `caller="felix"`?
2. **`AXIWorkerRelay` Process Placement (`faifo-felix-edge` vs. Dedicated Unit):**
   Should `AXIWorkerRelay` (which polls `target="opencode"` and supervises Hacker git worktrees) run as a background thread inside `faifo-felix-edge.service`, or in its own `faifo-worker-relay.service` systemd unit so active Hacker builds survive `faifo-felix-edge` restarts?
3. **Existing CTL Gate `req_32ac20a8c354` Disposition:**
   `req_32ac20a8c354` in `faifo_hub.db` already holds the valid 13-procedure `ctl.*` specification from `gemini-3.8-flash` (`req_64dd52b64814`). Once the fix is deployed, should we dispatch `req_32ac20a8c354` directly (after canceling duplicate `req_b647c3bf8b6b`), or cancel both and have Felix re-submit `req_64dd52b64814` from scratch as the live acceptance test?
