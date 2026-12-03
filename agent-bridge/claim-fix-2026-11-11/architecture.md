# Claim-Path Fix — Architecture (coordinator draft, 2026-11-12)

**Inputs:** Felix's problem spec (`claim-fix-spec-2026-11-11.md`); coordinator assessment (`assessment.md`, defects C1–C7); Nov 9 architecture/implementation records. **Argon design input:** bridge consult `req_33641ca2b2b3` submitted 2026-11-12, answer pending at this draft — §7 is the reconciliation table, to be completed when it lands (Nov 9 pattern). **Flash assessment:** prompt staged (`flash_prompt.txt`), runs when VPS SSH is back. Coordinator decisions below are within the spec's requirements; anything Argon contradicts gets reconciled explicitly in §7, not silently overwritten.

## Strategy in one paragraph

Repair, don't redesign. The broker's lease/TTL state machine and the relay are sound in shape; tonight's deaths come from four mechanical misalignments — the TTL sweep ignores live leases, heartbeats can't renew TTL, the TTL budget equals the worker timeout with the clock starting at mint, and the claim lease is shorter than the pre-heartbeat provisioning window — plus two aggravations (the relay destroys work on a broker-side kill; expiry notifies nobody). Six work items (F1–F6), all in the shared layer (`axi_broker.py`, `axi_worker_relay.py`, `captain.py`'s summon funnel), no schema changes, no per-captain patches.

## Design decisions

- **ARCH-1 — TTL governs the unclaimed; the lease governs the claimed.** A request under a live lease is a supervised process, not a stale row: the TTL sweep must never kill it. TTL remains the reaper for rows nobody claimed or whose lease lapsed. This is the semantic core of the fix; F2/F3 are its margins.
- **ARCH-2 — TTL is an idle/stale bound, not a build-duration bound.** Build duration is bounded by the relay's worker timeout (which settles FAILED loudly), not by the broker TTL. TTL therefore gets set generously (the fleet's existing long constant, 86400 s) and heartbeat-renewed; the timeout gets the tight, honest value.
- **ARCH-3 — Escalation rides existing surfaces.** Sweeps fire the broker's existing completion hooks (the same mechanism `complete()`/`cancel()` already use, and which captains already register against), so a broker-side death reaches the captain's existing settlement handling instead of inventing a new alert channel. The one new submission (relay's pre-expiry FYI to `felix`) uses the ordinary broker submit path Felix's wake hook already polls.
- **ARCH-4 — No schema changes.** Everything below is code + one registration value. Rollback stays code-only (Nov 9 property, preserved deliberately).

## Work items

- **F1 — TTL sweep respects live leases** (`services/scout/faifo/axi_broker.py`, `poll_target` step 1): add `AND (lease_until IS NULL OR lease_until < ?)` to both the select and the update. Rows under a live lease are thereafter governed by step 2 (lease sweep) and the worker timeout. Also enrich the expiry `state_reason` for previously-claimed rows: `TTL expired (attempts=N, last_state=<state>)` — cheap, makes the next silent-death investigation a one-line read.
- **F2 — Heartbeat renews TTL** (`axi_broker.py`, `update_state`): when extending a lease on a non-terminal row, also set `ttl_expires_at = MAX(ttl_expires_at, now + <procedure default_ttl_sec or 1800 fallback>)`. A heartbeating task cannot TTL-die; a task whose supervisor died stops heartbeating, its lease lapses, and step 2 (requeue <3 attempts, then FAILED) resolves it — visibly, via F6 hooks.
- **F3 — Parameter realignment** (three places, deliberately redundant):
  - Relay registration: `default_ttl_sec` for `opencode.execute_task` 1800 → **86400** (`axi_worker_relay.py` `_register_endpoint_and_procedure`; upsert on relay start updates the catalog for new tasks).
  - Relay worker timeout: `default_timeout_sec` 1800 → **3600** (constructor default; 2.75× the largest observed healthy build, 1306 s).
  - Captain funnel: `summon_hacker` passes explicit `ttl_sec=86400` and params `timeout_sec=3600` (`captain.py`), so minting behavior doesn't depend on registration state alone. All minting paths inherit this because all funnel through `summon_hacker` (uniformity, R3).
- **F4 — Claim geometry** (`axi_worker_relay.py`): claim with `lease_sec` 120 → **600** (constructor + `main()` CLI default), and call `broker.update_state(PROCESSING)` immediately after worktree provisioning succeeds, before spawn — the first heartbeat should mark the start of work, not the start of supervision. Provisioning stalls can no longer eat the lease (observed PJ attempt-1 lapse becomes implausible: 600 s vs a pre-spawn phase that once exceeded 120 s).
- **F5 — Work preservation on broker-terminal detection** (`axi_worker_relay.py`, supervision tick + `cancelled_mid_flight` path): before pruning, count commits ahead; if `commits_ahead > 0` **or** the task params carry `keep_worktree_for_qa`, keep the branch (prune only the worktree registration, or leave both) and log at ERROR with the branch name. Mirror the settle path's existing rule (`force_delete_branch=(commits_ahead == 0)`) in the cancel path instead of unconditional `force_delete_branch=True`.
- **F6 — Expiry visibility** (`axi_broker.py` + `axi_worker_relay.py`):
  1. `poll_target` steps 1–2 collect every row they transition to EXPIRED or FAILED and, after the transaction commits, fire registered completion hooks for those req_ids/procedures with the final request dict (same payload shape as `complete()` hooks, L1071–1074 pattern). Captains already register such hooks; broker-side death now reaches `handle_hacker_completion`-adjacent handling instead of vanishing.
  2. Relay pre-expiry scan (in `_run_daemon_loop`, alongside the existing watchdog call): for `opencode` rows still QUEUED with less than 25% of TTL remaining (or unclaimed > 600 s, whichever first), submit one FYI request targeted at `felix` (deduplicated per req_id in relay memory AND by checking the row's `state_reason` marker), naming the task, its age, and its TTL deadline. System-state-triggered only (R5): the trigger is ledger state, never request content.

## Requirements trace

| Req | Satisfied by | Mechanism |
| :--- | :--- | :--- |
| R1 (no silent expiry) | F1, F2, F6 | Claimed tasks can't TTL-die (F1/F2); unclaimed tasks escalate pre-expiry (F6.2); any expiry fires hooks + enriched reason (F6.1, F1) |
| R2 (TTL ≫ queue latency / lease-driven) | F2, F3 | TTL 86400 s + heartbeat renewal; claiming is lease-governed; worker timeout (3600 s) is the real duration bound |
| R3 (uniform requeue across minting paths) | F3 (funnel), F1/F2 (sweep semantics) | One minting funnel with explicit ttl/timeout; sweep outcomes no longer depend on which path minted or which sweep fires first |
| R4 (shared layer, one fix) | F1–F6 | Broker + relay + the single shared summon funnel; zero per-captain code |
| R5 (OOB rule untouched) | — | No content-triggered behavior added; every trigger is ledger/process state |
| R6 (AliExpress stays expired) | — | No replay, no re-mint; acceptance uses the exit-rule retrofit + synthetic probes only |

## Parameters (final)

| Parameter | Was | Now | Where |
| :--- | :--- | :--- | :--- |
| execute_task default TTL | 1800 s | 86400 s | relay registration; captain submit |
| Relay worker timeout | 1800 s | 3600 s | relay default; captain task params |
| Claim lease | 120 s | 600 s | relay constructor + CLI default |
| Heartbeat | 30 s, lease only | 30 s, lease + TTL renewal | broker update_state |
| Max lease attempts before FAILED | 3 | 3 (unchanged) | broker step 2 |

## Tests (implementer's suite additions; full offline suite must stay green)

1. **Tonight's kill, reproduced:** PROCESSING row, fresh lease, heartbeats flowing, wall clock crosses `ttl_expires_at` → row survives (fails on current code, passes after F1+F2).
2. **Unclaimed reaping still works:** QUEUED row, no lease, past TTL → EXPIRED with enriched reason; completion hook fired (F6.1).
3. **Lease-death path:** PROCESSING row, lease lapses, no heartbeat → requeue (attempts<3) then FAILED at attempts≥3; hooks fired on the FAILED transition; never a silent EXPIRED-while-leased.
4. **Heartbeat TTL renewal:** `update_state` pushes `ttl_expires_at` out per F2; terminal rows still reject mutation.
5. **Minting uniformity:** tasks minted via dispatch path and consult path carry identical ttl/timeout (assert submit args in the funnel).
6. **Relay geometry:** claim uses lease 600; provisioning-complete heartbeat precedes spawn; registration asserts TTL (86400) > worker timeout (3600) invariant.
7. **Work preservation:** simulated broker-terminal mid-flight with commits ahead → branch survives, worktree handling per F5, ERROR log emitted.
8. **Pre-expiry FYI:** QUEUED row crossing the threshold produces exactly one felix-targeted notification (dedupe on repeat scans).

## Rollout / rollback (for Felix's deploy step — coordinator does not deploy)

- **Rollout:** branch → full offline suite → Felix review → fast-forward merge → restart `faifo-worker-relay` (picks up new registration TTL + relay changes) → restart `faifo-felix-edge` and `faifo-operator-edge` (broker + captain changes; both edges import the shared layer in-process). Verify: a synthetic execute_task probe is claimed promptly; hub_procedures shows 86400; the Nov 9 checks still pass (captain_dispatch registrations, gate TTLs).
- **Rollback:** `git reset --hard df078b1` on master; restart relay + both edges. No schema changes exist. Caveat: rows minted under the new TTL keep their 86400 s `ttl_expires_at` (row-level values) — under rolled-back code they are again subject to the old lease-blind sweep; the rollback window should be short and announced, same caveat class as Nov 9.

## Risks / deliberately unchanged

- `feat/operator-sla-phase1` (unmerged) also touches `axi_broker.py` — tonight's broker delta is small and localized to `poll_target`/`update_state`; a later SLA merge will conflict textually, as already known since Nov 9. Not merged here.
- Serial claimer (limit=1) stays: with TTL fixed, queue wait is a latency issue, not a correctness/silence issue. Concurrency is a phase-2 question for Gustavo's architecture discussion, not this repair.
- Step-1 sweep remains global (any target's poll reaps stale rows) — that's a feature for reaping; F1 only removes its power over leased rows.
- Captain process isolation, strict envelope: untouched (Nov 9 phase-2 list, Gustavo's discussion).

## §7 — Argon reconciliation

PENDING Argon bridge consult req_33641ca2b2b3. When the answer lands: table of agree/differ/call per point, coordinator's call recorded with reasons, architecture amended before implementation begins.
