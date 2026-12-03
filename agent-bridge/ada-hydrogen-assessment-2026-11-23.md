### Diagnostic Assessment: `req_19dc3c618258` (`browser_automation.consult`)

All incident timestamps in `data/faifo_hub.db`, `journalctl` (`faifo-felix-edge.service`, PID 1004), and `docker logs litellm` are in UTC (`07:14:40`–`07:16:55` CST = `13:14:40`–`13:16:55` UTC). `req_19dc3c618258` ran in-process inside `faifo-felix-edge.service` via `_bg_local_runner` ([felix_edge.py](file:///home/aylons/projects/faifo/services/scout/api/felix_edge.py#L477-L509)) registered by [catalog_sync.py](file:///home/aylons/projects/faifo/services/scout/faifo/catalog_sync.py#L100-L103) with `attempt_count=0` and `duration=135.299s`.

---

### Ranked Candidate Causes

#### 1. **Confirmed Primary Cause (Degraded Mode Entry): Upstream LiteLLM timeouts/503s + key/timeout mismatch across every model in the Captain cascade (135.0s total)**
- **Mechanism:** `DomainCaptain._live_llm_consult` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L633-L756)) walks `FALLBACK_CASCADES["captain"]` ([llm_fallback.py](file:///home/aylons/projects/faifo/services/scout/core/llm_fallback.py#L68-L73)): `["litellm/gemini-3.8-flash", "litellm/gemini-3.6-flash", "litellm/deepseek", "litellm/deepseek-reasoner"]`.
  1. `faifo-felix-edge.service` has no `LITELLM_API_KEY` or `LITELLM_API_KEY_FILE` in its unit environment (`/etc/systemd/system/faifo-felix-edge.service`, confirmed in `/proc/1004/environ`), so `_live_llm_consult` falls back to `/home/aylons/knowledge/litellm_opencode.key` (`key_alias="opencode-desktop"`) ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L648-L656)).
  2. That key's `router_settings.fallbacks` overrides global fallbacks (`opencode.main`, `opencode.small`, `opencode.code` only), so LiteLLM emits `No fallback model group found` for `gemini-3.8-flash` and `gemini-3.6-flash` and does not fail over to `free-fast` or `groq-speed`.
  3. Because `router_settings.num_retries: 3` and `gemini-3.8-flash` (`timeout: 20`) / `gemini-3.6-flash` (`timeout: 15`) exceed `_live_llm_consult`'s client `timeout=25` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L681)), the first three HTTP attempts all hit `requests` read timeout at 25.0s each (`gemini-3.8-flash`, `gemini-3.6-flash`, `deepseek`), while the 4th model (`deepseek-reasoner`) is not in the `opencode-desktop` key's allowlist (`403 Forbidden` in 36 ms).
  4. The OpenCode CLI tier then selects `filter_opencode_cli_models(candidate_models)[:2]` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L724)), which are the **same two broken Gemini models** (`litellm/gemini-3.8-flash`, `litellm/gemini-3.6-flash`), hitting `subprocess.TimeoutExpired` at 30s each ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L732)).
  5. Total time: `25.05s + 25.02s + 25.02s + 0.04s + 30.06s + 30.07s = 135.26s`, raising `RuntimeError("No LLM runner succeeded or returned output")` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L756)), caught at [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1308-L1310) to enter `_deterministic_consult`.
- **Code / Config / Log Evidence:**
  - Exact `journalctl _PID=1004` sequence on `2026-11-23`:
    - `13:14:40,149`: `POST /v2/axi/submit` `202` (`msg=req_19dc3c618258`)
    - `13:15:05,203`: `LiteLLM HTTP proxy request failed for model gemini-3.8-flash: ... Read timed out. (read timeout=25)`
    - `13:15:30,226`: `LiteLLM HTTP proxy request failed for model gemini-3.6-flash: ... Read timed out. (read timeout=25)`
    - `13:15:55,250`: `LiteLLM HTTP proxy request failed for model deepseek: ... Read timed out. (read timeout=25)`
    - `13:15:55,286`: `LiteLLM HTTP proxy returned retryable status 403 for model deepseek-reasoner: {"error":{"message":"key not allowed to access model...`
    - `13:16:25,347`: `OpenCode CLI timed out after 30s for model litellm/gemini-3.8-flash; trying next fallback`
    - `13:16:55,413`: `OpenCode CLI timed out after 30s for model litellm/gemini-3.6-flash; trying next fallback`
    - `13:16:55,414`: `Live Captain LLM triage failed (No LLM runner succeeded or returned output); degrading gracefully to deterministic fallback`
  - `docker logs litellm` at `13:15:42` and `13:15:50` shows `litellm.ServiceUnavailableError: GeminiException ... 503 UNAVAILABLE` for `gemini-3.8-flash`, `litellm.Timeout: Connection timed out. Timeout passed=15.0 ... LiteLLM Retried: 3 times` for `gemini-3.6-flash`, and at `13:15:55` `ProxyException: key not allowed to access model ... Tried to access deepseek-reasoner` -> `403 Forbidden`.
  - [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml) confirms `gemini-3.8-flash` (`timeout: 20`), `gemini-3.6-flash` (`timeout: 15`), `router_settings.num_retries: 3`, and `/key/info` for `litellm_opencode.key` confirms `deepseek-reasoner` is omitted from `models` and `router_settings.fallbacks` only covers `opencode.main` / `opencode.small` / `opencode.code`.
- **What would refute it:** Journal or LiteLLM logs showing a `200 OK` JSON body from any of the 6 attempts in that window, or `FAIFO_OFFLINE_MODE=1` set in `/proc/1004/environ` (which would skip `_live_llm_consult` in `<1s`, inconsistent with 135.3s).

---

#### 2. **Confirmed Primary Cause (Defect Mis-Templating in Degraded Fallback): Substring `_detect_defect` pre-empts `classify_consult_intent` inside `_deterministic_consult`**
- **Mechanism:** When `_live_llm_consult` fails, `DomainCaptain.consult` calls `self._deterministic_consult(effective_query)` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L401-L459)). Inside `_deterministic_consult`:
  1. Line 404 runs `is_defect = self._detect_defect(query)`, which performs a raw **case-insensitive substring scan** (`any(term in q_lower for term in defect_terms)`) against 27 terms ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L392-L399)), without word boundaries or structural precedence.
  2. Line 406 runs `intent = classify_consult_intent(query, extracted)` (which correctly classifies this brief as `"BUILD_SPECIFICATION"`).
  3. Line 409 immediately branches on `if is_defect:` and **returns early at lines 426–438 without ever consulting `intent`**. That early return hardcodes `is_defect=True`, `gap_detected=True`, `degraded_reason="DETERMINISTIC_FALLBACK"`, `spec_title=f"Repair {proc_label}"`, `target_files=[f"services/{self.domain}/"]`, and `analysis="Defect diagnosed in ..."` (matching `runner_response` verbatim).
  4. Because no registered `browser_automation` procedure short-name matched `q_lower` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L411-L421)), `proc_label` defaulted to `f"{self.domain}.service"` -> `"Repair browser_automation.service"`.
  5. Note: In `synthesize_meaningful_verdict` ([captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L1243-L1272)), the production degraded path (the `else:` branch gated off from `elif is_offline_test:` at L1035 by Nov 9 commit `cc89a00`) keeps `intent="BUILD_SPECIFICATION"` from `classify_consult_intent`, while reading `diagnosis = llm_output.get("analysis")` (the `"Defect diagnosed..."` string from `_deterministic_consult`) and building `res_payload` legacy fields (`spec_title`, `hacker_prompt`, `target_files`, `runner_response`) directly from `runner_resp` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1531-L1543)).
  - **Cross-captain recurrence:** `services/developer/captain.py` ([captain.py](file:///home/aylons/projects/faifo/services/developer/captain.py#L510-L558)) inherits `_detect_defect` from `DomainCaptain` and also branches `elif is_defect:` before intent-aware paths. Historical `faifo_hub.db` records show the exact same `Repair browser_automation.service` / `is_defect=True` / `DETERMINISTIC_FALLBACK` signature on `req_fe938bfc6634` (`2026-11-18 12:43:17 UTC`, `EXECUTION_REQUEST`, 116.3s) and `req_63d14874c0c2` (`2026-11-10 06:20:19 UTC`, `BUILD_SPECIFICATION`, 103.2s).
- **Code / Empirical Evidence:**
  - Running `_detect_defect`'s exact `defect_terms` list against the verbatim `req_19dc3c618258` query matches **4 substrings**:
    - `'fail'` and `'failure'` in `"(the Nov 23 failure was a worker claiming completion..."`
    - `'drop'` in `"ALSO drop each fetch as raw files..."`
    - `'echo'` inside `"kecho is the first exit option"` (`k` + `echo`)
  - Meanwhile, `classify_consult_intent` returns `"BUILD_SPECIFICATION"` on the exact same string (via numbered criteria / build terms).
  - Note on `req_0b93cd1bb28b` (`2026-11-09 20:32:09 UTC`): an earlier build-request mis-templating (`spec_title="Repair browser_automation.service"`, `is_defect=True`) occurred right around the Nov 9 `cc89a00`/`b20a39f` rollout before `5e8363a` (Nov 10) added the degraded gate suppression.
- **What would refute it:** `_deterministic_consult` returning `is_defect=False` on this query, or `synthesize_meaningful_verdict` overwriting `runner_response.spec_title` / `runner_response.is_defect`. (Directly refuted by inspecting lines 409–438 and 1531–1543 of `captain.py`.)

---

#### 3. **Confirmed Primary Cause (Gate Suppression with `gap_detected=True` and `REQUIRES_HACKER_BUILD`): Intentional Nov 9–18 guard in `DomainCaptain.consult` + default in `synthesize_meaningful_verdict`**
- **Mechanism (Question 3):**
  1. `_deterministic_consult` returns `gap_detected=True` (line 427 via `is_defect=True`, and line 443 would also set `gap_detected=True` via `intent == "BUILD_SPECIFICATION"`).
  2. In `DomainCaptain.consult`, lines 1355–1366 check `if gap_detected and ... and may_mint:`, then immediately hit the explicit "Defect 5" guard ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1361-L1366)):
     `if is_degraded and not is_offline_flag and not self.runner_fn:` -> logs `"LLM unavailable; suppressing corrupt gate dispatch"` and skips both `summon_hacker` and `self.broker.submit(..., procedure="operator.gate_dispatch")`. Thus `gate_dispatch_sub` and `hacker_task` remain `None`, making `gate_req_id=None` and `proposed_action.spawned_req_id=None`.
  3. At line 1484–1485 ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1484-L1485)), the same condition sets `gate_status_val = "DEGRADED_LLM_UNAVAILABLE"`, while `resolved_status` falls through to `"REVIEWED"` (line 1480).
  4. At lines 1498–1503 ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L1498-L1503)), `mint_suppressed_for_kind` is `False` (since `may_mint` is `True` for `effective_kind == "build"`), so `res_gap_detected` stays `True` (explicitly documented in the comment at lines 1496–1497: *"Degraded-suppressed BUILD asks keep `gap_detected=True` (Nov 9 semantics)."*). Because `mint_suppressed_for_kind` is `False` and `intent != "EXECUTION_REQUEST"`, `build_offer` stays `None`.
  5. Inside `synthesize_meaningful_verdict`'s production-degraded `else:` branch ([captain_conversation.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain_conversation.py#L1267-L1268)), `feasibility_verdict` was not overridden (`None`), so it defaults to `"REQUIRES_HACKER_BUILD"`, while `action_type` defaults to `"ANSWER_COMPLETE"` (which flows into `action_taken="ANSWER_COMPLETE"`).
- **Code / Log / Test Evidence:**
  - `journalctl _PID=1004` at `13:16:55,424` confirms the Defect-5 branch executed: `DomainCaptain browser_automation: LLM unavailable; suppressing corrupt gate dispatch for query 'TOOL REQUEST — reddit-proxy.aylons.com (read-only Reddit rou'`.
  - [tests/test_captain_execution_lane.py](file:///home/aylons/projects/faifo/tests/test_captain_execution_lane.py#L321-L337) (`test_degraded_build_brief_suppresses_gate`) explicitly asserts this exact combination (`degraded_mode is True`, `gate_req_id is None`, `gap_detected is True`, `gate_status == "DEGRADED_LLM_UNAVAILABLE"`).
- **What would refute it:** `is_offline_flag` being `True` or `self.runner_fn` being non-`None` in production `felix_edge` (both verified false).

---

#### 4. **Ruled-Out / Lower-Ranked Candidates for Degraded Mode Entry (Question 1)**
- **4a. LiteLLM endpoint unreachable (`ConnectionRefused` / service down) — RULED OUT:**
  - *Mechanism/Evidence:* LiteLLM container (`litellm`, `127.0.0.1:4000`) has been up 16 hours (`Up 16 hours`), `/health/liveliness` and `/health/readiness` return `200`, and `journalctl` + `docker logs` confirm HTTP connections succeeded and waited for upstream responses (`Read timed out` after 25s, and `403` in 36 ms for `deepseek-reasoner`).
  - *Refuted by:* `docker logs litellm` showing active requests at `13:14:40`–`13:15:55` and `403` response.
- **4b. `PYTEST_CURRENT_TEST` or `FAIFO_OFFLINE_MODE=1` env gate forcing deterministic fixtures — RULED OUT:**
  - *Mechanism/Evidence:* `/proc/1004/environ` has neither `PYTEST_CURRENT_TEST` nor `FAIFO_OFFLINE_MODE`. Furthermore, an offline env gate returns immediately in `<1s` and sets `degraded_reason="OFFLINE_TEST_MODE"` / `gate_status != "DEGRADED_LLM_UNAVAILABLE"` (because `not is_offline_flag` is checked at `captain.py:1363,1484`), whereas `req_19dc3c618258` took `135.3s` and set `gate_status="DEGRADED_LLM_UNAVAILABLE"`.
- **4c. Exception in `_parse_captain_llm_json` (`ValueError`/`KeyError`/`JSONDecodeError`) — RULED OUT:**
  - *Mechanism/Evidence:* When `_parse_captain_llm_json` fails, `_live_llm_consult` logs `"Failed parsing LLM JSON for model ..."` ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L700-L702), [L738-L740](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L738-L740)). No such warning appeared in `journalctl _PID=1004`; every attempt failed on network read timeout (`25s`), HTTP `403`, or CLI `30s` timeout.

---

### Read-Only Checks to Distinguish Any Remaining Sub-Questions (Question 4)

1. **Isolate why `deepseek` (`deepseek/deepseek-v4-flash`) timed out at `13:15:30`–`13:15:55` UTC:**
   - Query `litellm_db` (Postgres container `litellm_db`) or check full `docker logs litellm` for `deepseek-v4-flash` / `13:15:30`–`13:15:55` (see "Evidence still missing" below), or run a single read-only `curl` / `POST /v1/chat/completions` against `http://127.0.0.1:4000/v1/chat/completions` with `model: "deepseek"` and `response_format: {"type": "json_object"}` (using `litellm_opencode.key`) to observe whether `deepseek/deepseek-v4-flash` stalls >25s or errors on `response_format`.
2. **Isolate why `opencode run --auto --model litellm/gemini-3.8-flash` and `litellm/gemini-3.6-flash` hit the 30s subprocess timeout ([captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L728-L733)):**
   - Inspect `/home/aylons/.local/share/opencode/log/` around `2026-11-23T13:15:55`–`13:16:55` to separate `opencode` startup/DB lock overhead from the same `15s * 3 retries = 45s` LiteLLM Gemini upstream timeout.
3. **Verify exact `_detect_defect` / `_deterministic_consult` behavior on any input (read-only):**
   - `python3 -c 'from services.scout.faifo.captain import DomainCaptain; ...'` (or inspect [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L387-L459)).

---

### Evidence Still Missing

- **LiteLLM request-level trace for the `deepseek` call (`13:15:30`–`13:15:55` UTC):** `general_settings.debug: false` in [litellm_config.yaml](file:///home/aylons/knowledge/litellm_config.yaml) and `captain.py`'s 25s client read-timeout meant LiteLLM did not log a `LiteLLM Proxy:ERROR` line for `deepseek` before the client closed the socket (unlike `gemini-3.8-flash` 503 and `gemini-3.6-flash` 15s timeout). Checking `litellm_db`'s `LiteLLM_SpendLogs` table or DeepSeek upstream latency was not done here.
- **OpenCode CLI internal stderr/logs for `13:15:55`–`13:16:55` UTC:** [captain.py](file:///home/aylons/projects/faifo/services/scout/faifo/captain.py#L752-L754) discards partial `stdout`/`stderr` on `subprocess.TimeoutExpired`, and `/home/aylons/.local/share/opencode/log/` was not inspected, so the split between `opencode` startup vs. upstream LiteLLM wait inside those two 30s timeouts is inferred rather than directly observed.
- **Journal logs for historical incidents (`req_fe938bfc6634` on 2026-11-18, `req_63d14874c0c2` on 2026-11-10, `req_e566c968be88` on 2026-11-12):** We verified their `faifo_hub.db` `result_json` payloads, but did not query older `journalctl` / `docker logs` slices for those dates to confirm whether the exact same models timed out in those windows.
