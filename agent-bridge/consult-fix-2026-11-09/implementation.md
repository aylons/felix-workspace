# Phase 3 Implementation & Deployment Record — Consult-Envelope / Gate-Loop Fix

**Coordinator record, 2026-11-09/10.** Branch: `fix/captain-gate-loop`. Deployed to production on bruno-home 2026-11-10 00:47–00:53 UTC (2026-11-09 18:47–18:53 CST). Felix's live acceptance (A1–A5 + A6–A10) has NOT been run — that is Felix's step, from the bridge.

## What was deployed

- **Code:** fast-forward merge of `fix/captain-gate-loop` into `master` in `/home/aylons/projects/faifo`: `446b2e7b14651587179078fd6af896f0c98c681d` → **`df078b1b5cbc9a29d616932b647498a350a01097`** (6 commits: the branch's original 4 — cc89a00, b20a39f, 71a6dda, 0296cff — plus the coordinator delta: 5e8363a, df078b1). 20 files, +2112/−476. No database schema changes. No procedure-semantics changes. No historical hub rows modified.
- **Delta contents (W1–W7, per architecture.md):** W1 verdict-layer hygiene (entities incl. Gemini/Takeout, generalized non-subject filter, `[QUERY_ECHO: …]` marking + `query_echo` field, validator fidelity guard, `degraded_reason`); W2 captain core (E2 intent-derived gap detection, defect-detector meta-exclusion, ARCH-4 dispatch hardening — negative-dispatch guard, directive/param + ledger-lineage incl. EXPIRED gates, canonical-spec hydration, lineage idempotency, `gate_prior_ledger_state`, `_check_non_dispatch_gate_reference`, re-spec/no-dispatch guard, `<INBOUND_CALLER_REQUEST>` prompt fencing); W3 connector status preservation; W4 DeveloperCaptain live-LLM wiring + degraded honesty + gate_req_id plumbing (auto_evolve default deliberately unchanged, ARCH-3); W5 UncleHo degraded stamps; W6 broker E5 fix; W7 eight new tests.
- **New service:** `faifo-worker-relay.service` installed from `deploy/systemd/faifo-worker-relay.service` (identical copy also at `systemd/`), enabled + started.
- **Restarts (in order):** faifo-worker-relay (new) → faifo-operator-edge → faifo-felix-edge.

## Incident during deploy (pre-existing, not caused by the fix)

The OLD felix-edge process (pid 281539, master code, up since 2026-11-08) took the SIGTERM at 00:51:20 UTC, logged "Shutting down Felix Edge server…", and did not exit; systemd escalated to SIGKILL at the 90 s stop timeout (00:52:50). The new process (pid 1188682) started immediately and logged the gateway up on 127.0.0.1:8472. So the :8472 ingress was down ~90 s during the restart window. The hang is in the old code's shutdown path; worth a future look, unrelated to this change set.

## Test evidence (W8)

- Implementer (opencode, litellm/gemini-3.8-flash, in the worktree): baseline 843 passed / 31 deselected → after delta **851 passed / 31 deselected**, +8 new W7 tests, 0 failures.
- **Coordinator's independent re-run** of the full offline suite in the worktree before merging: **851 passed, 31 deselected, 3 warnings, 54.06 s** — matches.
- Legacy tests modified by the delta (all disclosed by the implementer, all encoding the OLD buggy behavior): two Ada incident tests now accept `AWAITING_OPERATOR_DISPATCH` as a status (W3 stops the connector from masking it as REVIEWED); `test_incident_2_santos_dumont_numbered_build_brief` assertion updated to the new verdict format; `test_gate1_conversational_spec_edit` query changed to "implement test edit spec" so the E2 intent logic classifies it as a build spec (the old text relied on the always-gap bug).

## Post-deploy verification (all firsthand, 2026-11-10 ~00:53–01:00 UTC)

- `faifo-worker-relay.service`: active; journal: "🚀 AXIWorkerRelay daemon started for repo /home/aylons/projects/faifo" (00:51:14 UTC). Its lease loop has had nothing to claim yet (queue empty) — the first live lease proof arrives with Felix's A1 dispatch, which fails loudly if the relay doesn't claim.
- `faifo-operator-edge.service`: active; journal: "OperatorDispatcher background gate poller started in background (interval: 2.0s)" (00:51:17 UTC); Telegram bot long-polling resumed.
- `faifo-felix-edge.service`: active on new code (pid 1188682).
- Hub ledger (`data/faifo_hub.db`): QUEUED gates = 0; all 7 historical `operator.gate_dispatch` rows remain `EXPIRED`, untouched.
- Registrations (hub_procedures, the catalog source of truth; note `/v2/axi/discover` is not exposed on the public bridge — "Endpoint not found" — so the DB check stands as the verification): `browser_automation.captain_dispatch` ✓, `developer.captain_dispatch` ✓, `scout.captain_dispatch` ✓; TTLs: `operator.gate_dispatch`/`gate_deploy` 86400 s ✓, `operator.request_approval` 604800 s ✓, captain_dispatch procedures 1800 s (as designed in the Argon rollout plan).
- ARCH-2 (OOB rule) deploy condition verified: no systemd unit or service environment sets `FAIFO_OFFLINE_MODE`; the incident/fixture branches remain reachable only under the test-harness environment.

## What came from Argon (per Gustavo's "use Argon to improve the others")

- **agy Argon-model pass** (`argon2_raw.txt`): the branch audit matrices, the entire §2 delta design (interceptor semantics, hydration, echo marking, DeveloperCaptain/UncleHo findings), the §3.2 test list, rollout order, and rollback plan — implemented essentially as designed.
- **Argon-the-agent** (live consult req_fe4ebdac3845, full text `argon_consult_result.md`): root cause (A) → prompt fencing in W2; handler-stamped degradation + `degraded_reason` (its mechanical-trust requirement) → W1/W4/W5 + connector-overwrite ban in W3; its 5 stress checks → acceptance A6–A10 in architecture.md (ARCH-6); its OOB `system_override` shape → adopted as the mandatory spec for any future production fixture channel (ARCH-2); its strict-envelope redesign and captain process isolation → recorded as phase-2 recommendations, NOT implemented in this fix (reconciliation table in architecture.md).

## Rollback (exact)

```bash
sudo systemctl stop faifo-worker-relay.service
sudo systemctl disable faifo-worker-relay.service
sudo rm -f /etc/systemd/system/faifo-worker-relay.service
sudo systemctl daemon-reload
sudo -u aylons git -C /home/aylons/projects/faifo checkout master
sudo -u aylons git -C /home/aylons/projects/faifo reset --hard 446b2e7b14651587179078fd6af896f0c98c681d
sudo systemctl restart faifo-operator-edge.service
sudo systemctl restart faifo-felix-edge.service   # note: expect the ~90 s slow-stop on the way down
```
Branch and worktree remain intact for forensics. Any hacker tasks/gates created while the fix is live can be cancelled via `broker.cancel(..., cascade=True)`; task worktrees pruned with `git worktree remove --force`.

## Open items handed to Felix/Gustavo (not blockers for acceptance)

1. **A1 input shape (Argon's question):** the fix handles the Amazon dispatch with or without the canonical spec text (hydration prefers a valid stored spec; overrides a degraded one from the dispatch payload). Safest A1: re-send the saved dispatch text WITH the canonical spec included, referencing gate req_acb996ac8326 / consult req_f06cb4fd8b6b.
2. **Developer auto_evolve default (Gustavo decision):** `developer.captain_consult` still defaults `auto_evolve=True` (bancada sandbox workflow); not flipped by this fix (ARCH-3).
3. **Template strings still exist** behind the offline gate (ARCH-2 residual). Literal deletion costs rewriting the legacy incident tests; Gustavo's call.
4. **Phase-2 candidates from Argon-the-agent:** strict JSON envelope (execution_status enum + provenance), captain process isolation, token-budget preflight in the cascade, felix-edge graceful-shutdown hang (seen during this deploy).
