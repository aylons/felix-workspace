# Branch Audit — Faifo repo, captain-layer fix work on unmerged branches

**Coordinator audit, 2026-11-09 (at Gustavo's request).** Method: enumerated all refs (`refs/heads` + `refs/remotes`) in `/home/aylons/projects/faifo` on bruno-home; for each branch computed ahead/behind vs `master` (446b2e7) and the three-dot diff restricted to captain-layer files (`captain.py`, `captain_conversation.py`, `llm_fallback.py`, `axi_broker.py`, `operator/dispatcher.py`, `operator/edge.py`, `felix_edge.py`, `browser_automation/connector.py`, `uncle_ho/connector.py`). Raw table: `branch_audit_raw.txt`. **There are no remote refs in this clone — every branch is local.** Nothing was merged, cherry-picked, or modified by this audit.

## Headline

Exactly ONE unmerged branch implements a fix for the D1–D7 defect class: **`fix/captain-gate-loop`**. Every other branch is either fully merged into master (ahead=0), unrelated feature/spec work, or test-only hacker-task output. The defect architecture itself arrived via a merged branch (feat/captain-meaningful-consult), and the one historical in-master fix attempt (1c4343b) missed both mechanisms it aimed at.

## Branches with unmerged commits (ahead > 0)

| Branch | Ahead/behind | Captain-layer files touched | Verdict |
| :--- | :--- | :--- | :--- |
| **fix/captain-gate-loop** (0296cff, 2026-11-09) | +4 / −0 | captain.py, captain_conversation.py, llm_fallback.py, axi_broker.py, operator/dispatcher.py, operator/edge.py, browser_automation/connector.py, developer/captain.py (+5), developer/connector.py, core/axi_worker_relay.py, worker-relay systemd units, tests (meaningful_response +114, two_gate +109, llm_fallback +66) | **THE fix implementation** — of Argon's 2026-11-08 remediation spec (4 commits: verdict/cascade remediation cc89a00; idempotent dispatch + consult interceptor + TTL inheritance b20a39f; standalone relay unit + operator poller 71a6dda; tests 0296cff). Never merged, never deployed; production runs master. Per-defect coverage is audited by the Argon architecture pass. |
| feat/operator-sla-phase1 (1ea6ef3, 2026-10-28) | +7 / −62 | axi_broker.py (±160), captain.py (±40) | **Adjacent, not a fix.** Operator SLA work: clamps the consult triage cascade to a 60s total deadline (timing behavior near D6, different aim), extracts `InProcessLeasedExecutor` from the broker, executes local handlers outside the write transaction (near E5's area), WhatsApp presence, SLA tests. Does not address D1–D5 or D7. Note: its axi_broker.py changes would conflict textually with fix/captain-gate-loop if both were ever merged — flag for whoever sequences merges. |
| feat/task-req_6cb969da127a (04bfa06, 2026-10-28) | +1 / −77 | captain.py (3 lines removed) | **Unrelated.** Hacker-task output: stops PYTHONPATH inheritance from shadowing worktree namespace packages in the hacker runner. Not a consult fix. |
| feat/task-req_1a853e42727b, _91c7db851c1b, _b7605fd64676, _dad6552dc77f | +1 each / −77 | tests/test_captain_hacker.py only | **Unrelated.** Test-only task deliverables. |
| feat/task-req_faf481330626 | +1 / −77 | tests/test_felix_edge_axi.py only | **Unrelated.** Test-only. |
| feat/mudroom-navigator (ebde1c6) | +11 / −33 | none | Unrelated (mudroom build tooling/docs). |
| spec/developer-domain (5b183e4) | +2 / −103 | none | Spec/docs only. |
| spec/domain-captain-conversational-verdict (0713c2a, 2026-11-06) | +1 / −8 | docs/architecture/*.org only | **Design origin of the defect architecture** — the conversational-verdict design doc that feat/captain-meaningful-consult then implemented. Docs only; nothing to reuse as code. |

## Fully merged / ancestor branches (ahead = 0) — no unmerged fix work

Includes feat/captain-meaningful-consult (tip = 1c4343b, master's direct parent), feat/browser-automation, feat/responsive-captains, feat/deploy-responsive-captains, feat/ai-router-captain, feat/phase5-4-live-loop, fix/argon-gdrive-spool, spec/argon-captain-stall, spec/operator-conv-stratification, axi_docs, and the WhatsApp/printer/browser feature branches. Their content is either in master or abandoned at an ancestor; the three-dot diff vs master is empty for captain-layer purposes.

## History of attempts (why the defects have "fix" commits in their past)

1. **2026-11-06** — spec/domain-captain-conversational-verdict designs the "meaningful response" verdict layer.
2. **cc3dc34** — implements it (`feat(captain): implement Domain Captain Conversational Depth & Meaningful Response Architecture`), introducing the hardcoded incident branches in `synthesize_meaningful_verdict` as deterministic fixtures so offline unit tests could pass.
3. **1c4343b** — `fix(captain): eliminate lingering ComEd keyword trap and prioritize gemini-fast for captain triage`. The in-history fix attempt. It (a) added the ("how do i","download","fetch") condition to the ComEd branch — ineffective, because `fetch` is a substring of `comed.fetch_bill` (D2 survives); and (b) reordered `FALLBACK_CASCADES["captain"]` to put gemini-fast first — ineffective, because `FAIFO_CAPTAIN_MODEL_DEFAULT="litellm/groq-speed"` is prepended ahead of the cascade (D4 survives). Merged to master via 446b2e7 on 2026-11-08.
4. **2026-11-08/09** — Flash diagnostic + Argon remediation spec → implemented on fix/captain-gate-loop (above), where it sat unmerged while production kept failing on master (most recently the 2026-11-09 Gemini recycle).

## Appendix — why Argon does not use the captain code (for the record, from the repo)

- **Argon was never built on DomainCaptain.** `services/argon/` was created 2026-10-22 (0a6b471, "implement Argon Gemini Web Connector V1 and AXI catalog sync") — two weeks BEFORE the conversational-verdict captain architecture existed (2026-11-06/08). Its captain persona (Captain Mendeleev) was appointed inside that same standalone design (797f9d6).
- **Different kind of service:** Argon runs as its own leased worker daemon, `faifo-argon-worker.service` (`python3 -m services.argon.cli --worker --lease-sec 600 --poll-interval 2.0`), which polls and leases its own AXI requests. The DomainCaptain domains are in-process LOCAL_DIRECT handlers inside `faifo-felix-edge` (:8472) — no lease, no worker loop.
- **Different reasoning path:** Argon drives a live Gemini Web session via Playwright CDP (`services/argon/cdp_driver.py`, wired 2026-10-28, port 9223) with request/response spooling through Google Drive (`gdrive_spool.py`, `session_manager.py`, `notebook_sync.py`). DomainCaptain instead calls a LiteLLM proxy model cascade (`llm_fallback.py`) with deterministic fallbacks and the `synthesize_meaningful_verdict` wrapper.
- **Shared code is transport-only:** the single scout-side import in `services/argon/connector.py` is `services.scout.faifo.axi_broker` (the request broker). Argon imports neither `captain.py`, nor `captain_conversation.py`, nor `llm_fallback.py`. That is the whole explanation for its observed reliability: every defect D1–D7 lives in code Argon never executes.
