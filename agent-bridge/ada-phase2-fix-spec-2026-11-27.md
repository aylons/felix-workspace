# ARCHITECTURAL SPECIFICATION / EXPORT BRIEF (PASSIVE REFERENCE DOCUMENT)
# DO NOT INGEST AS ACTIVE AGENT PERSONA

# Ada Phase 2 Fix Specification — `browser_automation` Grounding, Verdict Semantics, D8 Budget, Observability & Hygiene

- **Date:** 2026-11-27
- **Status:** Specification only (no implementation applied)
- **Sole Basis:** `/tmp/ada-phase2-assessment-2026-11-27.md` (Hydrogen assessment, step 1 of the Ada improvement playbook), cross-verified read-only against `/home/aylons/projects/faifo` and `/home/aylons/knowledge/litellm_config.yaml`
- **Repository Baseline Verified:** `/home/aylons/projects/faifo` (`master` at `3c00857`; working branch `gemini4-phase1-2` at `682a068` committed 2026-11-27 22:43 UTC during assessment follow-up)
- **Target Services:** `faifo-felix-edge` (`:8472`), `faifo-worker-relay` (relay hygiene fix), LiteLLM router config coordination (timeout/fallback reconciliation only)

---

## Executive Summary & Root-Cause Traceability

The Hydrogen assessment established that the `browser_automation` consult path is **not broken at the LLM or Phase 2 cascade layer**: `_live_llm_consult()` reaches LiteLLM over HTTP, spends on the per-domain key `svc-browser_automation.key`, and returns substantive LLM output (`degraded_mode: false`). The apparent degradation on meta inquiries is deterministic and traces to seven bounded issues ordered below:

1. **Broken Grounding Wiring (Primary):** `BrowserAutomationAXIConnector` constructs `DomainCaptain` with `capsule_dir=Path("services/browser_automation")` instead of `services/browser_automation/.agent`, and no `memory.md` exists under `services/browser_automation/`. `load_capsule_context()` silently injects empty strings into every consult system prompt without logging or degrading health/readiness.
2. **Misleading Verdict Semantics:** `handle_consult` defaults `auto_evolve=False`, and `synthesize_meaningful_verdict()` unconditionally maps `auto_evolve=False` to `feasibility_verdict="REQUIRES_HACKER_BUILD"` even on healthy, no-gap `CAPABILITY_INQUIRY` replies; ungrounded answers are indistinguishable from verified answers or build requirements.
3. **Unenforced 70 s D8 Budget, Marginal 10 s Hydrogen Timeout, & Double Fallback Layering:** `_live_llm_consult()` has no global deadline (worst case 5 × 10 s HTTP + 1 × 30 s CLI = 80 s > 70 s Shape-C budget, plus potential 400 retry overhead), Hydrogen's 10 s timeout fired on 1 of 2 real consults (even with empty grounding), and client-side cascade fallbacks race LiteLLM's server-side `router_settings.fallbacks` / per-key fallbacks.
4. **Insufficient Observability:** Key-source logging is at `DEBUG` (invisible under `INFO` in `faifo-felix-edge`), winning model and per-attempt latencies are neither logged nor included in consult payloads, preventing stage-by-stage attribution.
5. **Uncommitted / Unmerged Production State & Missing Grounding Gate Test:** At assessment time, §3 + Phase 2 were uncommitted atop 2026-11-18 `master` (`3c00857`). While commit `682a068` subsequently pinned the 6 Phase 1/2 files onto branch `gemini4-phase1-2`, `master` remains at `3c00857` and 2 unrelated tracked files remain modified in the production tree. No test asserts non-empty capsule loading across all domains.
6. **Stale/Inaccurate `MEMORY.md` Notes:** The standing probe lesson wrongly states that inquiries skip the LLM, and the §3 note wrongly claims the patch is live at HEAD `3c00857`.
7. **Hygiene Defects:** `services/scout/core/axi_worker_relay.py:1095` (and identically `services/scout/operator/dispatcher.py:795`) constructs `DomainCaptain` without required `capsule_dir` (latent `TypeError`), and `services/scout/api/felix_edge.py:1652-1660` calls `ThreadingHTTPServer.shutdown()` from inside the main-thread `SIGTERM` handler while `serve_forever()` is paused on the same thread — causing a 100% deterministic deadlock until systemd `SIGKILL`.

---

## Global Invariants — What Must NOT Change

Unless explicitly stated inside an item below, the implementation MUST preserve the following invariants:

- **No model-family changes:** The Phase 2 Shape-C model families (`gemini-4-hydrogen`, `groq-speed`, `gemini-4-neon`, `deepseek`, `gemini-flash-paid`) and all other role cascades (`hacker`, `developer`, `developer_architect`, `governance`, `judge`) remain unchanged.
- **No key rotations or re-minting:** Existing LiteLLM virtual keys (`/home/aylons/knowledge/litellm_keys/svc-*.key`, `litellm_opencode.key`) must not be rotated, deleted, or logged.
- **No operator gate dispatch:** Do **not** dispatch test artifact gate `req_c49ad257cd21` (canary 2 `fetch_utc_time` spec) or any other pending gate.
- **No deployment beyond what the fix requires:** Only restart `faifo-felix-edge` (and `faifo-worker-relay` if deployed; LiteLLM container only if `litellm_config.yaml` is modified in Item 3). Do not touch merchant scrapers (`services/scout/merchants/*`) or unrelated services.
- **Zero offline test regressions:** `python3 -m pytest tests/ -k "not live"` must pass with 0 failures and 0 errors before and after implementation.
- **Preserve execution-lane semantics (`3c00857`):** `EXECUTION_REQUEST` without a matching registered procedure must continue terminating in `CANNOT_EXECUTE` without minting build gates.

---

## Priority 1 — Fix Grounding Wiring (Primary Root Cause)

### Domain Capsule Audit (Verified Read-Only Across All 9 `services/*` Directories)

| Domain (`services/<dir>`) | Captain Runtime Class | `capsule_dir` Wiring Verified | `.agent/CAPTAIN.md` | `.agent/memory.md` | Audit Verdict |
|---|---|---|---|---|---|
| `browser_automation` | `DomainCaptain` (`services/browser_automation/connector.py:80-86`) | `Path("services/browser_automation")` (relative, **missing `/.agent`**) | Present (`4,137 B`, 2026-11-02) | **MISSING** | **BROKEN — fix path + create `memory.md`** |
| `scout` | `DomainCaptain` (`services/scout/api/server.py:1545-1553`, `catalog_sync.py:200`) | `Path(repo_root) / "services" / "scout" / ".agent"` & `Path(__file__).resolve().parent.parent / ".agent"` | Present (`1,864 B`) | Present (`1,118 B`) | **OK** |
| `developer` | `DeveloperCaptain(DomainCaptain)` (`services/developer/captain.py:58-65`) | `Path(__file__).resolve().parent / ".agent"` | Present (`3,768 B`) | Present (`1,345 B`) | **OK** |
| `uncle_ho` | `UncleHoAXIConnector` (custom, not `DomainCaptain`) | Does not call `load_capsule_context()` | Present (`1,482 B`) | Present (`570 B`) | Capsule files present; out of `DomainCaptain` scope (keep files asserted in test) |
| `hoan_kiem` | `HoanKiemAXIConnector` (deterministic storage connector, no `DomainCaptain`) | N/A | Present (`2,974 B`) | Present (`872 B`) | Capsule files present; no `DomainCaptain` wiring needed |
| `argon` | `ArgonAXIConnector` (CDP Gemini Web connector, no `DomainCaptain`) | N/A | Present (`4,526 B`) | Present (`1,832 B`) | Capsule files present; no `DomainCaptain` wiring needed |
| `router` | `RouterCaptain` (custom deterministic prober, not `DomainCaptain`) | N/A | Present (`1,956 B`) | Present (`1,398 B`) | Capsule files present; no `DomainCaptain` wiring needed |
| `mcdvoice` | `McDVoiceAXIConnector` (deterministic survey connector, no `DomainCaptain`) | N/A | None (no `.agent/`) | None (no `.agent/`) | Deterministic-only service; no captain runtime |
| `printer` | `ThermalPrinterAXIConnector` (deterministic ESC/POS connector, no `DomainCaptain`) | N/A | None (no `.agent/`) | None (no `.agent/`) | Deterministic-only service; no captain runtime |

*Additional grounding-path bug verified in `services/scout/faifo/captain_conversation.py:1026`:* fallback `domain_grounding_refs` uses `[f"services/{domain}/CAPTAIN.md"]` instead of `[f"services/{domain}/.agent/CAPTAIN.md"]` (inconsistent with lines 1191, 1234, and 1265 in the same file).

### Exact Files & Functions to Change

1. **`services/browser_automation/connector.py`** — `BrowserAutomationAXIConnector.__init__` (lines 76–86):
   - Replace `capsule_dir = Path("services/browser_automation")` with `capsule_dir = Path(__file__).resolve().parent / ".agent"` so the path matches `services/developer/captain.py:58` and `services/scout/faifo/catalog_sync.py:200` and is immune to working-directory drift.
2. **`services/browser_automation/.agent/memory.md`** *(NEW)*:
   - Author an initial institutional memory file grounded in `services/browser_automation/.agent/CAPTAIN.md`:
     - Header `# Browser Automation Domain Institutional Memory`
     - `## Operational Baseline` (canonical endpoint `browser_automation`, founding procedure `comed.fetch_bill` over `us_home` residential exit `homeassistant` `100.90.175.98`, read-only billing guardrails, CDP `:9224` / Xvfb `:99` / noVNC `:6082` / Remote Viewer `:8097` surfaces, 5-tier anti-bot escalation ladder, driver/captain separation with Felix as driver and Ada Lovelace as captain).
     - `## Active Merchant Quirks` section header (preserved for compatibility with `DomainCaptain.heal()` append logic at `services/scout/faifo/captain.py:1688`).
3. **`services/scout/faifo/captain.py`**:
   - Add module-level helper `resolve_domain_capsule_dir(domain: str, repo_root: Optional[Path] = None) -> Path`:
     - Maps domain aliases (`"development" -> "developer"`, `"hoankiem" -> "hoan_kiem"`, `"ai_router" -> "router"`) and returns `root / "services" / mapped / ".agent"`.
   - **`DomainCaptain.__init__` (lines 254–292):**
     - If `capsule_dir` is provided and `(capsule_dir / "CAPTAIN.md").exists()` is `False` while `(capsule_dir / ".agent" / "CAPTAIN.md").exists()` is `True`, log a `WARNING` identifying the misconfigured parent path and normalize `self.capsule_dir` to `(capsule_dir / ".agent").resolve()` (defense-in-depth; callers must still pass `.agent` directly).
     - Run startup validation `self.validate_capsule(strict=False)` at the end of `__init__` (logging `ERROR` if `CAPTAIN.md` is missing/empty and `WARNING` if `memory.md` is missing/empty; when `strict=True` or `os.environ.get("FAIFO_STRICT_CAPSULE") == "1"`, raise `RuntimeError` if `CAPTAIN.md` is missing or empty).
   - **`DomainCaptain.load_capsule_context` (lines 339–387):**
     - Compute and attach a `grounding_health` dictionary to the returned context:
       ```python
       {
           "status": "HEALTHY" | "PARTIAL" | "UNGROUNDED",
           "capsule_dir": str(self.capsule_dir),
           "captain_spec_loaded": bool(cap_spec.strip()),
           "captain_spec_bytes": len(cap_spec.encode("utf-8")),
           "memory_loaded": bool(mem_text.strip()),
           "memory_bytes": len(mem_text.encode("utf-8")),
           "missing_files": [...],  # subset of ["CAPTAIN.md", "memory.md"]
       }
       ```
       where `"HEALTHY"` requires non-empty `CAPTAIN.md` and non-empty `memory.md`; `"PARTIAL"` means non-empty `CAPTAIN.md` with missing/empty `memory.md`; `"UNGROUNDED"` means missing/empty `CAPTAIN.md`.
     - Fail loud on every load when degraded:
       - Missing/empty `CAPTAIN.md`: `logger.error("Captain %s: UNGROUNDED — missing or empty %s", self.domain, cap_md)`
       - Missing/empty `memory.md`: `logger.warning("Captain %s: PARTIAL grounding — missing or empty %s", self.domain, mem_md)`
   - Add `DomainCaptain.grounding_status() -> Dict[str, Any]` returning the current `grounding_health` dict without invoking MCP tool loading.
4. **`services/scout/faifo/catalog_sync.py` (lines 98–204) & `services/scout/api/felix_edge.py` (`FelixEdge.health`, lines 230–231, 403–404):**
   - In `sync_hub_catalog()`, record each initialized `DomainCaptain`'s grounding check (for `scout`, `browser_automation`, and `developer`) into an in-memory registry on the broker (e.g., `broker.captain_grounding_registry: Dict[str, Callable[[], Dict[str, Any]]]` or `Dict[str, DomainCaptain]`).
   - In `FelixEdge.health` (`GET /health` and `GET /v1/health`) and a new readiness route `GET /ready` (unauthenticated, alongside `/health` in `self.routes` at line 231):
     - Evaluate live `grounding_status()` for every registered `DomainCaptain`.
     - Include `"grounding_ok": bool`, `"captains_grounding": {domain: grounding_health}` in `/health` response while keeping HTTP 200 and `"ok": True` for liveness probes, setting `"status": "healthy" if grounding_ok else "degraded_ungrounded"`.
     - On `GET /ready`, return HTTP `200` with `{"ok": True, "ready": True, "captains_grounding": ...}` when all registered captains have `status != "UNGROUNDED"`, and HTTP `503` with `{"ok": False, "ready": False, "captains_grounding": ...}` if any registered captain is `"UNGROUNDED"`.
5. **`services/scout/faifo/captain_conversation.py` (line 1026):**
   - Change `[f"services/{domain}/CAPTAIN.md"]` to `[f"services/{domain}/.agent/CAPTAIN.md"]`.
6. **`tests/test_captain_grounding.py`** *(NEW — also satisfies Item 5 test requirement)*:
   - Assert `BrowserAutomationAXIConnector`, `DeveloperAXIConnector`, and `scout` (`sync_hub_catalog`) each instantiate a captain whose `load_capsule_context()` returns `grounding_health["status"] == "HEALTHY"`, `captain_spec_bytes > 0`, and `memory_bytes > 0`.
   - Assert every existing `services/*/.agent` directory (`scout`, `browser_automation`, `developer`, `uncle_ho`, `hoan_kiem`, `argon`, `router`) contains non-empty `CAPTAIN.md` and non-empty `memory.md`.
   - Assert `DomainCaptain` pointed at an empty temp dir logs `ERROR` for missing `CAPTAIN.md`, logs `WARNING` for missing `memory.md`, returns `status == "UNGROUNDED"`, and causes `FelixEdge` `/ready` to return `503`.
   - Assert parent-dir fallback (`capsule_dir` missing `CAPTAIN.md` while `capsule_dir/.agent/CAPTAIN.md` exists) logs `WARNING` and resolves `.agent`.

### Acceptance Criteria (Verifiable Live)

- **Offline tests:**
  ```bash
  python3 -m pytest tests/test_captain_grounding.py -v
  ```
  Expected: all tests pass, 0 skipped.
- **Direct capsule inspection:**
  ```bash
  python3 -c "from services.scout.faifo.axi_broker import FaifoAXIBroker; from services.browser_automation.connector import BrowserAutomationAXIConnector; b=FaifoAXIBroker(':memory:'); c=BrowserAutomationAXIConnector(broker=b); ctx=c.captain.load_capsule_context(); print(ctx['capsule_dir'], ctx['grounding_health'])"
  ```
  Expected: `capsule_dir` ends with `/services/browser_automation/.agent`; `grounding_health['status'] == 'HEALTHY'`, `captain_spec_bytes == 4137`, `memory_bytes > 0`, `missing_files == []`.
- **Live edge readiness & health (post-restart):**
  ```bash
  curl -fsS http://127.0.0.1:8472/health | python3 -m json.tool
  curl -fsS http://127.0.0.1:8472/ready | python3 -m json.tool
  ```
  Expected: HTTP 200 on both; `status == "healthy"`, `grounding_ok == true`, and `captains_grounding.browser_automation.status == "HEALTHY"` with `captain_spec_bytes > 0` and `memory_bytes > 0`.
- **Live meta-inquiry probe (read-only, no dispatch):**
  Submit a `CAPABILITY_INQUIRY` to `browser_automation.consult` asking about current domain subsystems/health.
  Expected: response does **not** report empty `CAPTAIN.md`/`memory.md`, cites real subsystems from `services/browser_automation/.agent/CAPTAIN.md`, has `degraded_mode == false`, and `grounding_health.status == "HEALTHY"`.

### What Must NOT Change

- Do not add `DomainCaptain` wrappers to purely deterministic connectors (`mcdvoice`, `printer`, `hoan_kiem`, `argon`) or rewrite `UncleHoAXIConnector` / `RouterCaptain` into `DomainCaptain` subclasses.
- Do not change model families or LiteLLM keys.

---

## Priority 2 — Fix Verdict Semantics

### Root Cause Confirmed in Code

- `services/browser_automation/connector.py:557` sets `auto_evolve = bool(params.get("auto_evolve", False))`, while `browser_automation.consult`'s AXI procedure schema (`connector.py:371–390`) omits `auto_evolve` and `request_kind` entirely.
- `services/scout/faifo/captain_conversation.py:1027` (live-LLM branch) and `1236` (offline fallback) compute:
  ```python
  feasibility = feasibility_verdict or ("ACTIONABLE_NOW" if auto_evolve else "REQUIRES_HACKER_BUILD")
  ```
  This stamps every `auto_evolve=False` reply with `REQUIRES_HACKER_BUILD`, even when `intent == "CAPABILITY_INQUIRY"`, `gap_detected == False`, and `action_type == "ANSWER_COMPLETE"`.
- No verdict field distinguishes "unverified due to missing grounding" from "healthy inquiry" or "real capability gap requiring Hacker build".

### Exact Files & Functions to Change

1. **`services/scout/faifo/captain_conversation.py`**:
   - **`MEANINGFUL_CONSULT_VERDICT_SCHEMA` (lines 123–138, 189–214):**
     - Add `"UNVERIFIED_MISSING_GROUNDING"` to `properties.technical_analysis.properties.feasibility_verdict.enum` (retaining all 5 existing values: `ACTIONABLE_NOW`, `REQUIRES_HACKER_BUILD`, `CANNOT_EXECUTE`, `BLOCKED_NEEDS_INFO`, `OUT_OF_DOMAIN_SCOPE`).
     - Add optional top-level `grounding_health` object schema (`status`: enum `["HEALTHY", "PARTIAL", "UNGROUNDED", "UNKNOWN"]`, `capsule_dir`: string|null, `captain_spec_loaded`: boolean, `memory_loaded`: boolean, `missing_files`: array of strings).
   - **`synthesize_meaningful_verdict` (lines 931–1034, 1230–1242, 1312–1360):**
     - Add optional parameter `grounding_health: Optional[Dict[str, Any]] = None`.
     - Replace the unconditional line 1027 (and line 1236) feasibility assignment with intent- and gap-aware logic:
       1. Compute `gap = bool(llm_output.get("gap_detected")) if isinstance(llm_output, dict) else False` and `is_ungrounded = bool(grounding_health and grounding_health.get("status") == "UNGROUNDED")`.
       2. If `feasibility_verdict` was explicitly supplied by caller, honor it.
       3. Else if `is_ungrounded` and not `gap` and `intent in ("CAPABILITY_INQUIRY", "ARCHITECTURAL_CONSULT", "GOVERNANCE_ARBITRATION")`:
          - `feasibility = "UNVERIFIED_MISSING_GROUNDING"`
          - Append `"Domain capsule CAPTAIN.md missing or empty; inquiry verdict cannot be verified against domain grounding."` to `identified_risks`.
       4. Else if not `gap` and `intent in ("CAPABILITY_INQUIRY", "ARCHITECTURAL_CONSULT", "GOVERNANCE_ARBITRATION")`:
          - `feasibility = "ACTIONABLE_NOW"` (regardless of `auto_evolve` — a healthy answered inquiry requires no Hacker build).
       5. Else if `gap`:
          - `feasibility = "ACTIONABLE_NOW" if auto_evolve else "REQUIRES_HACKER_BUILD"` (build gap detected; awaiting operator dispatch when `auto_evolve=False`).
       6. Else (no gap on non-inquiry intents such as answered `DEFECT_DIAGNOSIS` / `BUILD_SPECIFICATION` with no gap):
          - `feasibility = "ACTIONABLE_NOW"`.
     - Preserve `action_type` semantics at lines 1028–1031 (`SUMMON_HACKER` if `gap and auto_evolve`, `ESCALATE_OPERATOR_GATE` if `gap and not auto_evolve`, `ANSWER_COMPLETE` if `not gap`).
     - Attach `"grounding_health": grounding_health` to `candidate_verdict` when provided (and surface any accumulated `identified_risks` in `candidate_verdict["technical_analysis"]["identified_risks"]` instead of hardcoding `[]` at line 1334).
     - Remove the dead duplicate `return validated` on line 1361 while editing the function.
2. **`services/scout/faifo/captain.py`** — `DomainCaptain.consult` (lines 1510–1617):
   - Pass `grounding_health=capsule_ctx.get("grounding_health")` into `synthesize_meaningful_verdict(...)`.
   - Include `"grounding_health": capsule_ctx.get("grounding_health")` in `res_payload` (lines 1579–1612).
3. **`services/developer/captain.py`** — `DeveloperCaptain.consult` (lines 285–360):
   - Store `capsule_ctx = self.load_capsule_context()` once before `_live_llm_consult` / fallback, pass `grounding_health=capsule_ctx.get("grounding_health")` into `synthesize_meaningful_verdict(...)`, and include `"grounding_health"` in `res`.
4. **`services/browser_automation/connector.py`** — `BrowserAutomationAXIConnector.register` (lines 371–390):
   - Expose `auto_evolve` and `request_kind` explicitly at the AXI procedure layer:
     - `signature_compact="(query: str, caller?: str, subject?: str, auto_evolve?: bool, request_kind?: str) -> Dict[str, Any]"`
     - Add `auto_evolve` (`type: "boolean"`, default `false`, description explaining that `false` stages an operator gate on detected build gaps while `true` summons Hacker directly) and `request_kind` (`type: "string"`, enum `["build", "defect", "inquiry", "execute"]`) to `params_schema.properties`.
     - Set `returns_schema=MEANINGFUL_CONSULT_VERDICT_SCHEMA` (matching `scout.captain_consult` at `services/scout/faifo/catalog_sync.py:269`).
   - Retain `auto_evolve = bool(params.get("auto_evolve", False))` in `handle_consult` (line 557) so build gaps still require operator approval by default.
5. **`services/scout/faifo/catalog_sync.py`** (`scout.captain_consult`, lines 253–269):
   - Add `request_kind` alongside `auto_evolve` in `params_schema.properties` and `signature_compact` for AXI schema parity across domains.

### Acceptance Criteria (Verifiable Live)

- **Offline unit tests** (extend `tests/test_captain_meaningful_response.py` or add `tests/test_captain_verdict_semantics.py`):
  ```bash
  python3 -m pytest tests/test_captain_meaningful_response.py tests/test_captain_execution_lane.py -v
  ```
  Verify all four cases:
  1. Live-LLM `CAPABILITY_INQUIRY`, `gap_detected=False`, `auto_evolve=False`, `grounding_health.status="HEALTHY"` → `feasibility_verdict == "ACTIONABLE_NOW"`, `action_type == "ANSWER_COMPLETE"`.
  2. Live-LLM `CAPABILITY_INQUIRY`, `gap_detected=False`, `auto_evolve=False`, `grounding_health.status="UNGROUNDED"` → `feasibility_verdict == "UNVERIFIED_MISSING_GROUNDING"`, non-empty `identified_risks`.
  3. Live-LLM `BUILD_SPECIFICATION`, `gap_detected=True`, `auto_evolve=False`, `grounding_health.status="HEALTHY"` → `feasibility_verdict == "REQUIRES_HACKER_BUILD"`, `action_type == "ESCALATE_OPERATOR_GATE"`.
  4. `EXECUTION_REQUEST` without registered procedure → still `feasibility_verdict == "CANNOT_EXECUTE"`, `action_type == "CANNOT_EXECUTE"`.
- **Live AXI schema discovery (post-restart):**
  ```bash
  curl -fsS -X POST http://127.0.0.1:8472/v2/axi/discover \
    -H "Authorization: Bearer $FELIX_BRIDGE_TOKEN" \
    -H "Content-Type: application/json" \
    -d '{"level": 2, "procedure": "browser_automation.consult"}' | python3 -m json.tool
  ```
  Expected: `params_schema.properties` includes both `auto_evolve` and `request_kind`.
- **Live inquiry consult (post-restart, `auto_evolve=False`):**
  Expected: broker `result_json` has `technical_analysis.feasibility_verdict == "ACTIONABLE_NOW"`, `proposed_action.action_type == "ANSWER_COMPLETE"`, `grounding_health.status == "HEALTHY"`, `gap_detected == false`, and `gate_req_id == null`.

### What Must NOT Change

- Do **not** flip `browser_automation.handle_consult`'s default `auto_evolve` from `False` to `True`.
- Do **not** alter `CANNOT_EXECUTE` execution-lane behavior or X3 mint guard (`services/scout/faifo/captain.py:1394–1423`).
- Do **not** change model families or keys.

---

## Priority 3 — Enforce 70 s D8 Global Deadline, Retune Hydrogen Timeout, & Reconcile Double Fallback Layering

### Problem Verified in Code & LiteLLM Config

- **No global budget:** `services/scout/faifo/captain.py:728–824` tries 5 HTTP models × `timeout=10` (plus a second `timeout=10` retry on HTTP 400 at lines 747–753) + 1 OpenCode CLI attempt × `timeout=30` = **80 s+ worst case** vs the decided **70 s** Shape-C budget (D8).
- **Marginal Hydrogen timeout:** Canary 2 timed out on `gemini-4-hydrogen` at 10 s even with an empty capsule prompt. Restoring `CAPTAIN.md` (4.1 KB) + `memory.md` increases system prompt tokens, making a 10 s client read timeout more likely to trip prematurely.
- **Double fallback race:**
  - Client cascade (`services/scout/core/llm_fallback.py:67–74`): `gemini-4-hydrogen → groq-speed → gemini-4-neon → deepseek → gemini-flash-paid`.
  - LiteLLM `/home/aylons/knowledge/litellm_config.yaml:170–181`: `gemini-4-hydrogen` has `timeout: 10`, `gemini-4-neon` has `timeout: 10`.
  - LiteLLM `router_settings.fallbacks` (`litellm_config.yaml:642–643`) AND per-key scoped fallbacks (`svc-browser_automation`) configure `gemini-4-hydrogen → [gemini-4-neon, deepseek]` and `gemini-4-neon → [gemini-4-hydrogen, deepseek]`.
  - Because both client and LiteLLM time out at **10 s**, the client drops the HTTP connection and tries `groq-speed` at the exact instant LiteLLM begins a server-side fallback to `gemini-4-neon` (duplicate paid call), and a server-side `Neon → Hydrogen` fallback can loop back to an already-failed model.

### Exact Files & Functions to Change

1. **`services/scout/core/llm_fallback.py`**:
   - Add D8 Shape-C timeout and budget configuration constants (no changes to `FALLBACK_CASCADES["captain"]` model list or order):
     - `CAPTAIN_CONSULT_GLOBAL_BUDGET_SEC = 70.0` (overridable via env `FAIFO_CAPTAIN_CONSULT_BUDGET_SEC`, clamped to a sane positive float).
     - `CAPTAIN_HTTP_CONNECT_TIMEOUT_SEC = 3.0`
     - `CAPTAIN_MIN_HTTP_REMAINING_SEC = 2.0`
     - `CAPTAIN_MIN_CLI_REMAINING_SEC = 5.0`
     - `CAPTAIN_CLI_MAX_TIMEOUT_SEC = 20.0` (bounded so CLI fallback fits inside remaining 70 s budget)
     - Per-model HTTP read timeout table `CAPTAIN_HTTP_READ_TIMEOUTS_SEC`:
       - `"gemini-4-hydrogen": 15.0` (raised from 10 s to accommodate grounded consult payloads while strictly exceeding LiteLLM's upstream timeout so LiteLLM returns a clean error before client socket drop)
       - `"groq-speed": 10.0`
       - `"gemini-4-neon": 15.0`
       - `"deepseek": 12.0`
       - `"gemini-flash-paid": 12.0`
       - Default for any other model: `12.0`
       *(Sum of all 5 HTTP read timeouts = 15 + 10 + 15 + 12 + 12 = 64 s ≤ 70 s, leaving budget for fast-path or partial CLI fallback while guaranteeing total elapsed wall time never exceeds 70 s.)*
     - Add helper `get_captain_attempt_timeout(model_name: str, remaining_sec: float) -> Optional[Tuple[float, float]]` returning `(min(3.0, remaining_sec), min(read_timeout, remaining_sec))` or `None` if `remaining_sec < CAPTAIN_MIN_HTTP_REMAINING_SEC`.
2. **`services/scout/faifo/captain.py`** — `DomainCaptain._live_llm_consult` (lines 656–825):
   - Accept optional `budget_sec: Optional[float] = None` defaulting to `CAPTAIN_CONSULT_GLOBAL_BUDGET_SEC` (70.0 s).
   - Compute `t_start = time.monotonic()` and `deadline = t_start + effective_budget`.
   - Before every HTTP attempt in `for cand_model in candidate_models:` — AND before the HTTP 400 retry without `response_format` (lines 747–753):
     - Compute `remaining = deadline - time.monotonic()`.
     - Call `timeout_tuple = get_captain_attempt_timeout(bare_model, remaining)`. If `None`, log `WARNING` (`"Captain %s: global consult budget (%.1fs) exhausted before %s"`, ...) and break out of the HTTP loop.
     - Pass `timeout=timeout_tuple` to `requests.post(...)`.
   - Before the OpenCode CLI fallback (lines 786–822):
     - Compute `remaining = deadline - time.monotonic()`.
     - If `remaining < CAPTAIN_MIN_CLI_REMAINING_SEC`, skip CLI tier and log `WARNING` (`"Captain %s: skipping OpenCode CLI fallback; %.1fs remaining of %.1fs budget"`).
     - Otherwise pass `timeout=min(CAPTAIN_CLI_MAX_TIMEOUT_SEC, remaining)` to `subprocess.run(...)`.
3. **Reconcile Double Fallback Layering (Single Fallback Owner = Captain Client for Consults):**
   - **Rule:** For captain consult requests, `DomainCaptain._live_llm_consult` is the sole cascade owner (it enforces the D8 Shape-C order `Hydrogen → groq-speed → Neon → deepseek → flash-paid`, tracks per-attempt telemetry, and enforces the 70 s deadline). LiteLLM must not silently run overlapping cross-model fallbacks behind a captain call.
   - **Two coordinated adjustments (no key rotation):**
     1. **LiteLLM upstream timeout < client read timeout** (`/home/aylons/knowledge/litellm_config.yaml:170–181`):
        - Set `gemini-4-hydrogen` `litellm_params.timeout: 13` (strictly `< 15 s` client read timeout; up from `10` so real grounded consults stop prematurely timing out at 10 s).
        - Set `gemini-4-neon` `litellm_params.timeout: 13` (strictly `< 15 s` client read timeout; up from `10`).
        - Because LiteLLM returns HTTP 408/504 at 13 s while the client socket stays open until 15 s, the client receives the structured error cleanly without stranding an in-flight upstream request.
     2. **Disable competing server-side fallbacks on captain virtual keys (without rotating keys):**
        - Clear per-key `fallbacks` (`[]`) on `svc-<domain>` captain keys (which already have `num_retries: 0` verified on `svc-browser_automation`) via LiteLLM `/key/update` (preserving the exact existing token, alias, and allowed `models` list), OR pass request-level fallback suppression if supported by the running LiteLLM version; also break the circular `gemini-4-neon → gemini-4-hydrogen` cycle in `/home/aylons/knowledge/litellm_config.yaml:643` (`gemini-4-neon: ["deepseek-reasoner"]` or remove server-side cross-fallbacks on `gemini-4-hydrogen`/`gemini-4-neon` if no non-captain caller relies on them).
        - Because `/home/aylons/knowledge/litellm_config.yaml` is bind-mounted read-only (assessment §6), apply the config change with a coordinated LiteLLM container restart; verify `/health` and `/key/info` afterward.

### Acceptance Criteria (Verifiable Live)

- **Offline unit tests** (add to `tests/test_llm_fallback.py` or `tests/test_captain_budget.py`):
  ```bash
  python3 -m pytest tests/test_llm_fallback.py -v
  ```
  Verify:
  1. `FALLBACK_CASCADES["captain"]` remains `["litellm/gemini-4-hydrogen", "litellm/groq-speed", "litellm/gemini-4-neon", "litellm/deepseek", "litellm/gemini-flash-paid"]`.
  2. With `budget_sec=2.0` and mocked slow HTTP calls, `_live_llm_consult` stops at `<= 2.5 s`, clamps `timeout` passed to `requests.post` to remaining budget, and skips OpenCode CLI when remaining `< 5.0 s`.
  3. HTTP 400 retry draws from the same `deadline` and does not exceed `budget_sec`.
- **Live verification (post-restart):**
  - Inspect key info (safe fields only, no secret printed):
    ```bash
    sudo -n -u aylons python3 /tmp/litellm_key_admin.py info /home/aylons/knowledge/litellm_keys/svc-browser_automation.key
    ```
    Expected: same alias `svc-browser_automation`, same allowed model list, `num_retries: 0`, `fallbacks: []` (or no overlapping Hydrogen/Neon loop).
  - Run a grounded consult probe and check edge journal (`journalctl -u faifo-felix-edge --since "5 minutes ago"`): Hydrogen answers within 13 s (or fails cleanly with HTTP status before 15 s without orphaned LiteLLM server-side fallback in LiteLLM container logs), and total consult LLM elapsed time is strictly `<= 70.0 s`.

### What Must NOT Change

- Do **not** change model families, remove any model from `FALLBACK_CASCADES["captain"]`, or modify `hacker`/`developer`/`governance`/`judge` cascades.
- Do **not** rotate any LiteLLM virtual key or alter key spend limits / allowed model sets.

---

## Priority 4 — Observability (Key-Source INFO, Per-Attempt Latency, Payload Telemetry)

### Problem Verified in Code & Edge Journal

- `services/scout/faifo/captain.py:722` logs `logger.debug("Captain %s: LiteLLM key source=%s", self.domain, key_source)` while `faifo-felix-edge` runs at `logging.INFO` (`services/scout/api/felix_edge.py:1642`).
- Neither `_live_llm_consult()` nor `DomainCaptain.consult()` logs which model won, per-attempt latencies/outcomes, HoanKiem recall latency, or total consult latency, nor are latencies included in the returned consult payload (blocking root-cause attribution of canary 1's ~34 s wall time).

### Exact Files & Functions to Change

1. **`services/scout/faifo/captain.py`**:
   - **Key-source INFO logging (`resolve_captain_api_key`, lines 178–246, and `_live_llm_consult`, line 722):**
     - Add module-level `_KEY_SOURCE_LOGGED: Dict[str, bool] = {}` (alongside `_LITELLM_KEY_CACHE` and `_FALLBACK_WARNED`).
     - Inside `resolve_captain_api_key(domain)` right before caching `(api_key, source)`, when `not _KEY_SOURCE_LOGGED.get(domain)`:
       ```python
       _KEY_SOURCE_LOGGED[domain] = True
       logger.info("Captain %s: LiteLLM key source=%s", domain, source)
       ```
       (Logs once per domain per process at `INFO`; **never** logs `api_key` or any substring of it.)
     - Keep `logger.debug(...)` at line 722 for per-request trace visibility.
   - **Per-attempt & winning-model telemetry (`_live_llm_consult`, lines 656–825):**
     - Record an `attempts: List[Dict[str, Any]] = []` list with one entry per HTTP or CLI attempt:
       ```python
       {
           "model": bare_model,
           "transport": "http" | "cli",
           "status": "ok" | "timeout" | "parse_error" | "request_error" | f"http_{code}" | f"rc_{returncode}",
           "latency_ms": round((time.monotonic() - t_attempt) * 1000.0, 1),
       }
       ```
     - On winning attempt, emit a single structured `INFO` log line:
       ```python
       logger.info(
           "Captain %s: consult answered by model=%s transport=%s key_source=%s attempt=%d/%d llm_latency_ms=%.1f attempts=%s",
           self.domain, winner_model, transport, key_source, len(attempts), len(candidate_models), llm_latency_ms, compact_attempts,
       )
       ```
     - On total exhaustion, emit a `WARNING` log with `total_ms`, `budget_sec`, `budget_exhausted`, and `attempts`.
     - Attach `"_consult_telemetry"` to the returned dict from `_live_llm_consult`:
       ```python
       {
           "model_used": winner_model,
           "transport": transport,
           "key_source": key_source,
           "llm_latency_ms": round(llm_latency_ms, 1),
           "budget_sec": round(effective_budget, 1),
           "budget_exhausted": False,
           "attempts": attempts,
       }
       ```
   - **Consult-level timing & payload fields (`DomainCaptain.consult`, lines 1189–1617):**
     - Record `consult_t0 = time.monotonic()` at method entry.
     - Measure `hoankiem_recall_ms` around lines 1261–1273.
     - Extract `telemetry = runner_resp.pop("_consult_telemetry", None)` (or copy non-destructively so `runner_response` stays clean) and build:
       ```python
       consult_latency_ms = round((time.monotonic() - consult_t0) * 1000.0, 1)
       consult_telemetry = {
           **(telemetry or {}),
           "total_latency_ms": consult_latency_ms,
           "hoankiem_recall_ms": round(hoankiem_recall_ms, 1),
           "grounding_status": (capsule_ctx.get("grounding_health") or {}).get("status", "UNKNOWN"),
       }
       ```
     - Add `"consult_latency_ms": consult_latency_ms` and `"consult_telemetry": consult_telemetry` to `res_payload` (lines 1579–1612).
     - Emit a completion `INFO` log summarizing `domain`, `consult_req_id`, `intent`, `feasibility`, `grounding_status`, `model_used`, `total_latency_ms`, `hoankiem_recall_ms`, and `llm_latency_ms`.
2. **`services/developer/captain.py`** — `DeveloperCaptain.consult` (lines 258–360):
   - Measure `consult_latency_ms` and `hoankiem_recall_ms`, propagate `_consult_telemetry` from `_live_llm_consult`, and include `"consult_latency_ms"` and `"consult_telemetry"` in `res`.
3. **`services/scout/faifo/captain_conversation.py`** — `MEANINGFUL_CONSULT_VERDICT_SCHEMA` (lines 189–214):
   - Document optional `consult_latency_ms` (`number`) and `consult_telemetry` (`object`) properties so Level-2 schema validation accepts them cleanly.
4. **`tests/test_captain_key_resolution.py`**:
   - Clear `cap._KEY_SOURCE_LOGGED` in `_clean_env` fixture (lines 16–24).
   - Add a test using pytest `caplog` at `logging.INFO` asserting `Captain scout: LiteLLM key source=domain-file` is logged exactly once across two cached calls and the secret key string (`sk-domain-test`) never appears in any log record.

### Acceptance Criteria (Verifiable Live)

- **Offline tests:**
  ```bash
  python3 -m pytest tests/test_captain_key_resolution.py tests/test_llm_fallback.py -v
  ```
  Expected: all tests pass, including INFO log & no-secret-leak assertion and `consult_latency_ms` / `consult_telemetry.attempts` assertions.
- **Live edge journal verification (post-restart + 1 live consult):**
  ```bash
  journalctl -u faifo-felix-edge --since "5 minutes ago" --no-pager | grep -E "LiteLLM key source=|consult answered by model="
  ```
  Expected:
  - One `INFO` line: `Captain browser_automation: LiteLLM key source=domain-file` (zero `sk-` values anywhere in journal).
  - One `INFO` line: `Captain browser_automation: consult answered by model=... transport=http key_source=domain-file attempt=... llm_latency_ms=... attempts=[...]`.
- **Live broker payload verification:**
  Read the completed consult row's `result_json` in `data/faifo_hub.db`:
  Expected: `consult_latency_ms > 0`, `consult_telemetry.model_used` is a non-empty model string, `consult_telemetry.attempts` is a non-empty list with `latency_ms` per attempt, and `consult_telemetry.hoankiem_recall_ms >= 0`.

### What Must NOT Change

- Never log API key values, headers, or partial key prefixes at any log level.
- No model-family changes, no key rotations.

---

## Priority 5 — Commit / Pin Working Tree & Add Multi-Domain Grounding Gate Test

### Verified Git State & Delta Since Assessment

- At assessment time (2026-11-27 22:23 UTC), `HEAD` was `3c00857` (2026-11-18, `master`) and all §3 + Phase 2 edits were uncommitted working-tree changes.
- At 2026-11-27 22:43:29 UTC, commit `682a068` was created on branch `gemini4-phase1-2` committing the 6 Phase 1 §3 + Phase 2 files (`services/developer/captain.py`, `services/scout/core/llm_fallback.py`, `services/scout/faifo/captain.py`, `tests/developer/test_developer_sandbox.py`, `tests/test_captain_key_resolution.py`, `tests/test_llm_fallback.py`).
- **Remaining repository hygiene gaps verified right now:**
  1. `master` is still at `3c00857` — `gemini4-phase1-2` (`682a068`) is not yet merged to `master`, so any checkout of `master` drops the live Phase 1/2 code.
  2. Two tracked files remain uncommitted in the production checkout:
     - `services/scout/.agent/memory.md` (+1 line appended 2026-11-17 by `heal()`)
     - `services/scout/api/remote_viewer.py` (1-line JS `\r` -> `\\r` escape fix at line 491)
  3. Untracked files (`docs/agent_sync/*`, `deploy_mudroom_navigator.py`, `speak-felix.prj.xml`, `.execfix/`) exist in the checkout and must **not** be bulk-staged.

### Exact Steps & Files

1. Create an isolated colocated worktree branching from `gemini4-phase1-2` (`682a068`) per `AGENTS.md §3`:
   ```bash
   mkdir -p .worktrees && git worktree add .worktrees/fix-ada-phase2-grounding -b fix/ada-phase2-grounding gemini4-phase1-2
   ```
2. Implement Items 1, 2, 3, 4, and 7 in atomic, logically grouped commits on `fix/ada-phase2-grounding`, including `tests/test_captain_grounding.py` (which enforces non-empty `CAPTAIN.md` and `memory.md` across every domain capsule).
3. Explicitly triage the 2 unrelated dirty tracked files on the production checkout (`services/scout/api/remote_viewer.py` and `services/scout/.agent/memory.md`) by either committing them in their own small atomic commit(s) or explicitly reverting/stashing them with operator confirmation — never leave them dirty.
4. After the full offline test suite passes, fast-forward/merge `fix/ada-phase2-grounding` (which descends from `682a068`) into `master`, check out the pinned commit on the production working tree, and restart `faifo-felix-edge` so **"live at HEAD"** is literally true.

### Acceptance Criteria (Verifiable Live)

```bash
git status --short -uno
git rev-parse --short HEAD && git rev-parse --short master
python3 -m pytest tests/test_captain_grounding.py tests/test_captain_key_resolution.py tests/test_llm_fallback.py -q
python3 -m pytest tests/ -k "not live" -q
```
Expected:
- `git status --short -uno` outputs nothing (0 uncommitted tracked files).
- `HEAD` equals `master` and contains `682a068` plus the new fix commits (`git merge-base --is-ancestor 682a068 HEAD` exits 0).
- All targeted tests and the full offline test suite pass with 0 failures and 0 errors.

### What Must NOT Change

- Never run `git add -A` or commit untracked files under `docs/agent_sync/`, `.execfix/`, root scratch files, `.db`/`.sqlite` files, or key files.
- No force pushes; no history rewrites of `3c00857` or `682a068`.

---

## Priority 6 — Correct the Probe Lesson and §3 HEAD Claim in `MEMORY.md`

### Verified Location & Exact Corrections Required

Read-only inspection confirmed `MEMORY.md` does not reside inside `/home/aylons/projects/faifo` (it is the coordinator/operator persistent memory file on the orchestration host, e.g., `bruno-home`). Do not confuse it with domain capsule files (`services/*/.agent/memory.md`).

Update two specific entries in the operator/coordinator `MEMORY.md`:

1. **Correct the standing "probe lesson" (mechanism & probe guidance):**
   - **Remove / replace:** Any statement claiming that inquiry questions are answered deterministically with no LLM call.
   - **Replace with (traced to assessment §1 & `services/scout/faifo/captain.py:1361–1378`):**
     - `DomainCaptain.consult()` invokes `_live_llm_consult()` for every non-ambiguous, non-offline consult regardless of intent (`CAPABILITY_INQUIRY` included; canary 1's `runner_response` was written by `gemini-4-hydrogen` with `degraded_mode: false`).
     - Meta/health inquiry probes looked degraded because `browser_automation` loaded empty grounding (`CAPTAIN.md`/`memory.md` path mismatch), not because the LLM was skipped.
     - Acceptance probes should validate **both**: (a) a grounded inquiry/meta probe verifying `grounding_health.status == "HEALTHY"`, `feasibility_verdict == "ACTIONABLE_NOW"`, and substantive domain references, and (b) a build-spec probe verifying `BUILD_SPECIFICATION` / `gap_detected: true` (marking any resulting operator gate as a test artifact and never dispatching it).
2. **Correct the §3 Shape A HEAD claim:**
   - **Remove / replace:** `"patch live at faifo HEAD 3c00857"` and the stale gap `"key-source debug line not visible at INFO logging"` / stale un-dated spend figure (`$0.032`).
   - **Replace with:**
     - Clarify that `3c00857` is the 2026-11-18 execution-lane commit (`CANNOT_EXECUTE` terminus), that §3 + Phase 2 were initially live as uncommitted working-tree state, were pinned at `682a068` (`gemini4-phase1-2`), and after Item 5 are live at the exact new `master` HEAD commit SHA `<NEW_HEAD_SHA>`.
     - Record the closed gaps (grounding wired to `.agent/`, `memory.md` created, INFO key-source logging + per-attempt latency telemetry active, 70 s D8 budget enforced, SIGTERM deadlock fixed).

### Acceptance Criteria (Verifiable Live)

On the host storing `MEMORY.md`:
```bash
grep -n "3c00857" <PATH_TO_MEMORY.md>
grep -ni "no LLM call\|answered deterministically" <PATH_TO_MEMORY.md>
```
Expected:
- `3c00857` is no longer cited as the §3 Shape A live HEAD (referenced only, if at all, as the pre-Phase-2 2026-11-18 commit).
- No remaining claim that inquiry consults skip the LLM; the corrected grounding mechanism and the actual merged `HEAD` SHA are present.

### What Must NOT Change

- Preserve all unrelated operational memory entries (D8 Shape-C decision, Phase 0/1 key architecture, host inventory, etc.).

---

## Priority 7 — Hygiene: Fix Latent `DomainCaptain` `TypeError` & `faifo-felix-edge` SIGTERM Deadlock

### 7a. Missing `capsule_dir` Latent `TypeError` (Relay + Dispatcher)

- **Verified Defects:**
  1. `services/scout/core/axi_worker_relay.py:1095` inside `_universal_on_task_settled`:
     `cap = DomainCaptain(domain=domain, broker=broker, repo_root=root)` omits required positional/keyword `capsule_dir` (`services/scout/faifo/captain.py:257`), raising `TypeError` whenever the standalone relay settles a Hacker task.
  2. `services/scout/operator/dispatcher.py:795` inside Telegram Gate 1 approval dispatch:
     `captain = DomainCaptain(domain=domain, broker=self.broker)` has the exact same latent `TypeError`.

- **Exact Files & Functions to Change:**
  1. **`services/scout/faifo/captain.py`** — `DomainCaptain.__init__` (lines 254–292):
     - Change `capsule_dir: Union[str, Path]` to `capsule_dir: Optional[Union[str, Path]] = None` (keeping `broker` passable by keyword or position — either place `capsule_dir` with default `None` carefully or keep parameter order `(self, domain: str, capsule_dir: Optional[Union[str, Path]] = None, broker: Optional[FaifoAXIBroker] = None, ...)` so existing positional calls `DomainCaptain(domain, capsule_dir, broker)` remain 100% backward-compatible while keyword calls omitting `capsule_dir` auto-resolve via `resolve_domain_capsule_dir(domain, self.repo_root)`).
  2. **`services/scout/core/axi_worker_relay.py`** — `main._universal_on_task_settled` (line 1095):
     - Import `resolve_domain_capsule_dir` and pass `capsule_dir=resolve_domain_capsule_dir(domain, root)` explicitly to `DomainCaptain(...)`.
  3. **`services/scout/operator/dispatcher.py`** — Gate 1 callback handler (line 795):
     - Import `resolve_domain_capsule_dir` and pass `capsule_dir=resolve_domain_capsule_dir(domain)` explicitly to `DomainCaptain(...)`.

### 7b. `faifo-felix-edge` Restart SIGTERM Deadlock (SIGKILL Root Cause)

- **Verified Root Cause (`services/scout/api/felix_edge.py:1603–1660`):**
  - `main()` installs `_sig_handler` for `SIGINT` and `SIGTERM` (lines 1652–1658) and then calls `daemon.start_server(blocking=True)` (line 1660), which runs `self._server.serve_forever()` **on the main thread** (line 1609).
  - On `SIGTERM`, Python invokes `_sig_handler` **on the main thread**, interrupting `serve_forever()`. `_sig_handler` calls `daemon.stop()` → `self._server.shutdown()` (line 1624).
  - Python's `socketserver.BaseServer.shutdown()` blocks waiting for `serve_forever()` to exit and set `__is_shut_down` — which can never happen while the main thread is blocked inside `_sig_handler`. Every `systemctl restart faifo-felix-edge` therefore deadlocks for systemd's `TimeoutStopSec` (90 s) until systemd sends `SIGKILL` (observed at 22:22:15 UTC in assessment §2).

- **Exact Files & Functions to Change:**
  1. **`services/scout/api/felix_edge.py`**:
     - Define a small subclass `_ReusableThreadingHTTPServer(ThreadingHTTPServer)` with `allow_reuse_address = True` and `daemon_threads = True`, and use it in `FelixEdgeDaemon.start_server` (line 1605) so active handler threads or `TIME_WAIT` sockets never delay shutdown or restart bind on `:8472`.
     - In `main()` (lines 1652–1660):
       - Start the HTTP server in its background listener thread (`daemon.start_server(blocking=False)` — already implemented at lines 1613–1618).
       - Use a `stop_event = threading.Event()` loop on the main thread (matching `services/scout/core/axi_worker_relay.py:1108–1120`):
         ```python
         stop_event = threading.Event()

         def _sig_handler(sig, frame):
             stop_event.set()

         signal.signal(signal.SIGINT, _sig_handler)
         signal.signal(signal.SIGTERM, _sig_handler)

         daemon.start_server(blocking=False)
         while not stop_event.is_set():
             stop_event.wait(timeout=1.0)
         logger.info("Received termination signal. Shutting down FelixEdge...")
         daemon.stop()
         ```
       - Calling `daemon.stop()` from the main thread while `serve_forever()` runs on `FelixEdgeListener` eliminates the `shutdown()` self-deadlock and exits cleanly with status `0` in `< 1 s`.
     - Ensure `FelixEdgeDaemon.stop()` (lines 1621–1629) is idempotent if called more than once.

### Acceptance Criteria (Verifiable Live)

- **Offline unit tests:**
  ```bash
  python3 -m pytest tests/test_captain_grounding.py tests/test_axi_worker_relay.py -v
  ```
  Verify:
  1. `DomainCaptain(domain="browser_automation", broker=broker, repo_root=repo_root)` constructs with zero `TypeError` and resolves `services/browser_automation/.agent`.
  2. `_universal_on_task_settled` in `axi_worker_relay` invokes `DomainCaptain` without `TypeError`.
  3. Subprocess test running `FelixEdgeDaemon` on an ephemeral local port receives `SIGTERM` and exits cleanly with return code `0` in `< 3.0 s`.
- **Live edge graceful-restart verification (post-deploy):**
  ```bash
  time sudo systemctl restart faifo-felix-edge
  journalctl -u faifo-felix-edge --since "2 minutes ago" --no-pager | grep -E "termination signal|Shutting down|Deactivated|SIGKILL|timed out"
  ```
  Expected:
  - Restart completes in `< 5 s` wall time (down from ~90 s timeout).
  - Journal shows `"Received termination signal. Shutting down FelixEdge..."`, `"Shutting down Felix Edge server..."`, and clean `Deactivated successfully.` with **zero** `stop-sigterm timed out` and **zero** `SIGKILL` lines.

### What Must NOT Change

- Do not alter `/etc/systemd/system/faifo-felix-edge.service` unless explicitly needed; fixing the Python signal deadlock resolves the SIGKILL under the existing unit file.
- Do not change `/v2/axi/*` authentication, routes, or broker SQLite schema.
- Do not change model families or LiteLLM keys.
