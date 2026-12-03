# Claim-Path Fix — Root-Cause Assessment (coordinator, 2026-11-11/12)

**Status:** Coordinator's assessment from first-hand code reads (master `df078b1`, via the bridge repo file API) and bridge-ledger reads of the actual request rows. Two evidence sources are still outstanding and will be appended when available: (1) the Flash (agy gemini-3.8-flash-high) independent pass, (2) the `faifo-worker-relay` journal + hub-DB aggregates — both need VPS SSH, which was unreachable from Felix's side for the whole session (tailnet proxy: banner-exchange timeouts / CONNECT closed; sshproxy fallback: hang). Every claim below is cited to code or ledger; anything not yet verifiable is marked PENDING.

## Answers to the spec's four questions

### Q1 — Who claims opencode.execute_task? Is the claimer running?

The sole claimer is the **AXIWorkerRelay daemon**: systemd unit `faifo-worker-relay.service` → `python3 -m services.scout.core.axi_worker_relay` (`deploy/systemd/faifo-worker-relay.service`), class `AXIWorkerRelay` in `services/scout/core/axi_worker_relay.py`. It is a **single-threaded serial loop** (`_run_daemon_loop`, relay L1044–1062): watchdog reconcile → `poll_and_execute_once` → sleep. `poll_and_execute_once` (L476+) calls `broker.poll_target("opencode", limit=1, lease_sec=120.0)` — **one task at a time, fleet-wide** — then provisions a git worktree, spawns `opencode run`, and supervises it to settlement before polling again. There is no second claimer: `services/scout/core/heitor_wake.py` explicitly has no Heitor route for `opencode` (its strategy list ends "No Heitor route (e.g. sysid_thermal, system_developer, opencode)"), and no other module instantiates the relay in the code read. (PENDING: journal confirmation of daemon liveness in the two death windows; repo search API was 504ing.)

The claimer was alive and working in the Papa Johns window — it claimed req_f28a28c6aa7e twice and settled it COMPLETED. Both dead tasks show `attempt_count=1`, i.e. **both were claimed once** (attempt_count increments only in poll_target's claim UPDATE, broker L941–953). So the failure is not "no claimer" and not "never claimed": it is **claimed, then lost to TTL**.

### Q2 — What TTL do execute_task requests get, per minting path?

**Uniform 1800.0 s on every path** (ledger-computed for all three tasks: `ttl_expires_at − created_at = 1800.0` exactly). The chain:

1. Both minting paths (captain_dispatch interceptor and consult path) funnel through `DomainCaptain.summon_hacker` (`services/scout/faifo/captain.py` L1517–1546), which calls `broker.submit(...)` with **no `ttl_sec` and no `timeout_sec` param**.
2. `FaifoAXIBroker.submit` (axi_broker.py L661–663): `effective_ttl = ttl_sec if given else proc_row.default_ttl_sec if set else 1800.0`.
3. The registration is the relay's own: `_register_endpoint_and_procedure` registers `opencode.execute_task` with **`default_ttl_sec=1800.0`** (relay L197–218), upserted on every relay start.

Parent TTLs do **not** inherit: Felix's submits carried 172800 s, the gates carry 86400 s (the Nov 9 fix), the minted build tasks still got 1800 s. The Nov 9 TTL fix repaired gate rows and left the execute_task registration untouched.

Compounding geometry: the relay's worker timeout defaults to **`default_timeout_sec=1800.0`** (relay L98) and neither dead task's params carried `timeout_sec` (ledger params inspected: keys are task_prompt/prompt/spec_title/target_files/functional_qa_cmd/origin_caller/role/model/keep_worktree_for_qa; model `litellm/gemini-3.8-flash`, the good named tier). TTL budget therefore equals the worker's own timeout budget, with the TTL clock starting at **mint** — queue wait behind the serial claimer and worktree provisioning burn the same budget the build itself needs. Papa Johns' healthy build consumed 1306 s mint→complete; the margin was 494 s.

### Q3 — Why did one task requeue and the other two expire outright?

The broker's `poll_target` (axi_broker.py L830–965) runs three steps, in this order, **inside any poll call**:

1. **TTL sweep (L838–866) — global, no target filter, lease-blind:** every non-terminal row with `ttl_expires_at < now` → EXPIRED, whatever its state, **including PROCESSING rows under an active, heartbeating lease**.
2. **Lease sweep (L868–925) — target-filtered:** ACKNOWLEDGED/PROCESSING rows for *that target* with `lease_until < now` → FAILED if `attempt_count >= 3`, else QUEUED with reason "Lease expired, requeued".
3. **Claim (L927–960):** QUEUED rows for the target → ACKNOWLEDGED, `attempt_count += 1`, `lease_until = now + lease_sec` (relay passes 120 s).

And `update_state` (the heartbeat, broker L958–1014) extends **only `lease_until`** — nothing anywhere extends `ttl_expires_at`.

Emergent outcomes, matching the ledger exactly:

- **req_f28a28c6aa7e (Papa Johns):** claimed (attempt 1, lease +120 s), but the relay's first heartbeat only happens *inside* the supervision loop after worktree provisioning + process spawn (`poll_and_execute_once` steps 1–5 precede the loop at L661+); provisioning includes `reconcile_orphaned_worktrees` (full `.worktrees` scan under the global git flock). The lease lapsed pre-heartbeat; a later `poll_target("opencode")` ran step 2 → requeue → step 3 re-claim (attempt 2); the build then heartbeated normally and completed at mint+1306 s, 494 s before the TTL wall.
- **req_da4e448723fe / req_5d6a39f54e78:** claimed once (attempt 1); the relay's supervision heartbeats (every 30 s, relay L711–729) kept the *lease* fresh, so step 2 never fired; at mint+1800.0 s step 1 of somebody's poll (the operator-edge gate poller polls every 2 s and step 1 is global) expired the row mid-work. The relay's 2 s supervision tick (relay L683–699) then saw a terminal broker state, **killed the worker process group, and force-pruned the worktree and branch** (`cancelled_mid_flight` path, `force_delete_branch=True` — ignoring the tasks' `keep_worktree_for_qa=True` param), returning "cancelled". Both expiries landed within 0.4 s of the +1800.0 boundary, consistent with a 2 s poll cadence running the global sweep.
- **Residual alternative (PENDING journal):** the relay crashed/wedged after claiming one or both dead tasks (then: no heartbeats, lease lapses at +120 s, row sits ACKNOWLEDGED until the global TTL sweep kills it at +1800 — the same terminal state). The journal distinguishes "heartbeating then TTL-killed" from "claimer died"; both hypotheses implicate the same defects below (a wedged claimer has no watchdog either way, and a heartbeating task still dies at the wall).

### Q4 — Does anything watch impending expiry?

**No.** Exhaustively: heartbeats renew lease only; there is no TTL-renewal primitive in the broker; the relay's queue watchdog (`reconcile_unhandled_domain_requests`, relay L937+) covers QUEUED *non-opencode* domain requests, not execute_task; broker-side expiry performs only `_check_parent_auto_resume` — no notification to caller, captain, or operator, and the captains' `handle_hacker_completion` hook fires only on relay settlement, never on broker expiry. Felix found both bodies by manually reading the ledger (AliExpress ~23 h later, per the spec).

## Defect list (for the architecture trace)

- **C1 — TTL budget structurally impossible:** execute_task TTL 1800 s from mint == relay worker timeout 1800 s; queue + provisioning burn build budget. (Relay registration L216; relay L98; captain summon passes neither ttl nor timeout.)
- **C2 — TTL sweep is lease-blind:** broker poll_target step 1 expires PROCESSING rows under live leases/heartbeats. A claimed, progressing build has no defense against the wall. (Broker L838–866.)
- **C3 — No TTL renewal primitive:** `update_state` extends lease only; `ttl_expires_at` is immutable after submit. (Broker L958–1014; submit L661–664.)
- **C4 — Claim/lease geometry churn:** 120 s claim lease vs a pre-spawn phase (orphan reconcile + worktree provisioning under global flock) that precedes the first heartbeat → spurious lease lapse and requeue (observed on the one task that survived). (Relay L483, L505–660; broker claim L941–953.)
- **C5 — Serial claimer + mint-anchored TTL:** limit=1 blocking supervision serializes all captains' builds; every queued task's TTL runs while it waits. (Relay L483, L1044–1062.)
- **C6 — TTL kill destroys the work:** on broker-terminal detection the relay kills the worker and force-deletes worktree **and branch** even with commits present, ignoring `keep_worktree_for_qa=True`. Evidence and partial work are incinerated silently. (Relay L683–699, L741–752.)
- **C7 — Silence by construction:** no pre-expiry escalation, no expiry notification on any surface. (Broker expiry path L838–866; relay settlement-only hook.)

**Uniformity note (spec Q3/R3):** TTL *values* are already uniform — one funnel (`summon_hacker`), one registration. The non-uniform *outcomes* Felix observed are emergent from the C2/C4 race geometry: Papa Johns hit the lease path before the TTL path; the other two hit TTL first. The fix must make the outcome independent of which sweep fires first.

## What this is not

Not a protocol redesign: the broker's lease/TTL state machine, the relay, and the captain funnel are all serviceable. The defect set is claim-path mechanics (TTL anchoring/renewal, sweep ordering and lease respect, timeout/TTL margin, claim-time heartbeat, work preservation, expiry visibility) in the shared layer — one fix, all captains (R4). No content-triggered behavior is involved anywhere (R5 untouched).

## Forensic findings (appended 2026-11-12, resume session — journal + hub DB + git, all read-only)

**The Q3 residual is SETTLED: heartbeating-then-killed.** The claimer did not die. Evidence chain:

- The relay daemon (pid 2021435) ran continuously from 2026-11-11 05:50:19Z through both death windows (next restart: 2026-11-12 03:55:08Z). It provably settled req_f28a28c6aa7e COMPLETED at 06:09:29Z, inside the AliExpress task's lifetime.
- Both dead tasks show `attempt_count=1` and **no lease requeue ever fired for them** — had a lease lapsed, poll_target step 2 would have requeued (attempts would be ≥2 or the reason would show it). Leases stayed fresh ⇒ supervision heartbeats (30 s, relay code) were flowing. At exactly mint+1800.0 s the global, lease-blind TTL sweep (fired by other processes' polls — the edges poll every 1–2 s) expired both rows mid-work. The relay journal contains **zero** operational lines for either task (no claim/spawn/cancel entries at all — the relay's claim/supervision/cancel paths effectively do not log; the day's entire relay journal is 13 lines). Silence is total: broker, relay, and edges log nothing on expiry (reinforces C7).
- **Timeline reconstruction (UTC, 2026-11-11):** 05:47:43 PJ minted → claimed attempt 1 by relay pid 1187249 → **05:49:24–31 Felix deploys `fix/captain-capability-title` (ff-merge, as aylons); 05:50:15 the relay is SIGTERM'd for that deploy, restarted 05:50:19 (pid 2021435)** → PJ's attempt-1 lease lapses unheartbeated (supervisor dead) → new relay requeues + claims attempt 2 → supervises to COMPLETED 06:09:29 (494 s before its TTL wall). So PJ's attempt-1 lease lapse was caused primarily by a **mid-flight relay restart for an unrelated deploy**, not merely slow provisioning (C4's geometry made it unrecoverable-by-design either way; F4's 600 s lease + provisioning heartbeat plus F1/F2 make restarts survivable).
- 05:53:51 **a fourth task, req_2a0767560c6c** (browser_automation captain build, parent req_a48f0e291a96), minted behind PJ in the serial queue; claimed once; EXPIRED 06:23:52 at its +1800 wall. 06:04:11 AliExpress minted; claimed once (after the 06:09:29 settlement freed the relay, serial limit=1); EXPIRED 06:34:11 at its wall. Whichever of the two the relay supervised first, both died the same death: claimed, heartbeating, TTL-killed. **3 of the 4 build tasks minted that night were killed by the sweep** — only the one that finished inside 1306 s survived.
- 18:29:15 exit-rule task minted against an idle relay; claimed promptly (attempt 1); EXPIRED 18:59:15 (row updated 18:59:16) — the cleanest case: no queue, no restart, still dead at exactly +1800.0 s.
- **C6 CONFIRMED concretely:** branches `feat/task-req_da4e448723fe`, `feat/task-req_5d6a39f54e78`, and `feat/task-req_2a0767560c6c` **do not exist** (checked 2026-11-12, `git branch --list`). Only `feat/task-req_f28a28c6aa7e` survives (ahead=1, behind=1 — untouched). The killed tasks' work was destroyed exactly as C6 describes (relay cancel path and/or the 2026-11-12 03:55 restart's orphan reconcile — either way, gone).
- **Hub aggregates (all-time, target=opencode):** COMPLETED 75, FAILED 39, EXPIRED 6, CANCELLED 1, REJECTED 2. The 6 EXPIRED: two on 2026-10-19 with attempt_count=0 (never claimed — the older unclaimed-death mode), req_5f65209215c5 (2026-10-22, attempts=2), and the three from 2026-11-11 (attempts=1 each).
- **Registration:** `hub_procedures.opencode.execute_task` default_ttl_sec = **1800.0** (upserted 2026-11-12 03:55:08Z by the relay restart — registration upsert on start confirmed). `developer.execute_task` (bancada) also 1800.0.
- **Adjacent defect observed (NOT in F1–F6 scope; flagging for Felix):** at PJ's settlement, the relay's `_universal_on_task_settled` threw `TypeError: DomainCaptain.__init__() missing 1 required positional argument: 'capsule_dir'` (axi_worker_relay.py L1095) — the WAITING_APPROVAL/QA completion-hook leg errored. Same family as the known Nov sheath-era hook bug; it is in the relay's settle path, separate from the broker-hook mechanism F6a uses. Not fixed by this program; recommend Felix track it separately.
- DB caveat: final rows carry `lease_until=NULL` and `updated_at` = terminal-transition time for all terminal rows (settle/expiry overwrites), so heartbeat flow is proven by the no-requeue + claimer-liveness geometry above, not by row fields directly.
