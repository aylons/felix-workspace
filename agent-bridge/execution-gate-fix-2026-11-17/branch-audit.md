# Execution-Gate Fix — Branch/State Audit (coordinator, 2026-11-17 ~22:50–23:05 CST)

**Executed live** against git on bruno-home (`/home/aylons/projects/faifo`, as aylons) and the bridge ledger (HTTPS). This audit answers spec R5: what state is the Nov 11 claim-path fix program actually in?

## 1. Master and branches (live git, 2026-11-17 22:52 CST)

- **Master = `909705c`** — unchanged since the 2026-11-12 resume-session audit (`df078b1` → `2f70e3f` capability-title fix → `909705c` tasker fix). No commits since.
- **`fix/captain-claim-path` DOES NOT EXIST.** No branch, no worktree. The claim-path fix (F1–F6 of `claim-fix-2026-11-11/architecture.md`) was **never implemented**. The 2026-11-12 resumed coordinator completed the branch audit (recorded in `claim-fix-2026-11-11/branch-audit.md` §4) and then stopped — implementation.md in that directory still reads "IMPLEMENTATION BLOCKED", which was true of the *first* session; the resume session's audit output was appended to branch-audit.md but no implementation record, branch, or report ever followed.
- **Consequence: the claim-path defect is still live in production.** The broker TTL sweep is still lease-blind, execute_task TTL is still 1800 s, expiry is still silent. Any build task minted today can still die the AliExpress death. This program does NOT fix that (different defect family); Felix should treat the claim-path program as designed-but-unbuilt, its architecture.md still valid and ready to implement.
- `feat/operator-sla-phase1`: still unmerged (worktree present, ahead of master), still touches `axi_broker.py`. Unchanged risk, unchanged handling: not touched here.
- `feat/task-req_f28a28c6aa7e` (Papa Johns build): intact, ahead=1/behind=1. Hands off, per spec.
- Dead-task branches (`feat/task-req_da4e448723fe`, `feat/task-req_5d6a39f54e78`): still gone (C6 evidence stands).
- `.worktrees/` now holds 53 directories (was 52 at the Nov 12 audit) vs ~16 registered worktrees — sprawl unchanged.
- Main checkout: no modified tracked files except `services/scout/.agent/memory.md` (an agent memory file, not code). Untracked files only otherwise. Deploy semantics unchanged.

## 2. Services (live, 2026-11-17 22:52 CST)

- `faifo-worker-relay`: **active**, MainPID 2642412, ActiveEnterTimestamp **Thu 2026-11-12 03:55:08 UTC** — it was restarted during the resume session (consistent with that session's evidence-preservation steps) and has run since. It is running the OLD code (master 909705c has no claim-path changes; the relay binary is the repo code).
- `faifo-operator-edge`, `faifo-felix-edge`: active.
- **Relay journal forensic question (claim-fix spec Q3 residual) is now UNRECOVERABLE:** the systemd journal on bruno-home only retains entries from **2026-11-16 01:00 UTC** (single boot entry listed; journal rotated). The 2026-11-11 windows are gone. The ledger+code evidence in the Nov 11 assessment (both tasks claimed, attempt_count=1, heartbeats implied by lease state, expiry at exactly mint+1800.0 s via the lease-blind sweep code path) stands as the settled answer; the "claimer wedged" alternative was already inconsistent with Papa Johns' successful attempt-2 claim in the same period.

## 3. Ledger state for this program's records (live reads, 2026-11-17)

- `req_c657b9b469bc` (incident consult): COMPLETED, created 1794974481 (= 22:01 CST), completed +70 s. Result: intent BUILD_SPECIFICATION, gap_detected true, gate_req_id req_bb1a1e9dcb76, status AWAITING_OPERATOR_DISPATCH, degraded_mode false. Params carried only {query, caller} — **no auto_evolve** (so the browser_automation connector's default False applied).
- `req_bb1a1e9dcb76` (the gate): state **ACKNOWLEDGED**, attempt_count 1, TTL 86400 s, parent = the incident consult. NOT dispatched (per hard constraint, this program does not dispatch it). Note: ACKNOWLEDGED with a live lease value in the row — the operator edge has picked it up for the Telegram card flow; it will sit until Gustavo acts or it expires (~24 h from mint).
- `req_33641ca2b2b3` (claim-fix program's Argon bridge consult): **FAILED** — `BrowserType.connect_over_cdp: connect ECONNREFUSED 127.0.0.1:9223`. Argon's own browser was down; the consult never ran. **The claim-fix architecture.md §7 Argon reconciliation never happened** — that design has had no Argon review. (This program gets its Argon review via agy directly, per the playbook.)

## 4. Sequencing decision (R5)

This fix branches from **master 909705c** as `fix/captain-execution-lane`. No stacking on the claim-path work is possible (it doesn't exist as code) and none is needed: the two designs touch disjoint regions — claim-path F3 touches `captain.py`'s `summon_hacker` (TTL params); this fix touches `captain.py`'s `consult()` mint block + LLM prompt/parse, `captain_conversation.py`, and connector pass-throughs. If the claim-path fix is implemented later from its architecture.md, the textual overlap with this branch is minimal (same file, different functions). Flagged for Felix: whichever merges second should expect at most a trivial captain.py conflict.
