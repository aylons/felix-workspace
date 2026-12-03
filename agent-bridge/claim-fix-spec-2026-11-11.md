# Captain claim-path fix — problem spec (Felix, 2026-11-11)

Directive (Gustavo, 2026-11-11 23:07 CST): "Fix all captains, she should have made this work."
Scope: the SHARED captain/dispatch layer and its build-task claiming machinery, fleet-wide
(browser_automation, developer/bancada, scout, uncle_ho where it shares the layer).
This follows the 2026-11-09 consult-envelope fix program (artifacts in
~/workspace/agent-bridge/consult-fix-2026-11-09/ — read architecture.md and implementation.md first).

## Verified defect (Felix, live from the bridge ledger, 2026-11-11 23:07 CST)

The dispatch half of the Nov 9 fix works. The claim half does not:

- Gate req_e481725aec57 (Papa Johns build): DISPATCHED cleanly via captain_dispatch;
  gate record COMPLETED, attempts=1, {action: DISPATCH}.
- Gate req_0f828e2274e1 (AliExpress build): DISPATCHED cleanly the same way.
- Of the three opencode.execute_task build tasks those flows minted:
  - req_f28a28c6aa7e (Papa Johns build): first lease EXPIRED → requeued → claimed on
    attempt 2 → COMPLETED, exit_code 0, branch feat/task-req_f28a28c6aa7e.
  - req_da4e448723fe (AliExpress build): state EXPIRED, reason "TTL expired",
    attempts=1, never worked, no result.
  - req_5d6a39f54e78 (exit-rule retrofit, minted by Ada's consult handling of Felix's
    2026-11-11 doctrine note — the consult itself behaved CORRECTLY: no gate minted,
    gate_status SPEC_DELIVERED_NO_DISPATCH_REQUESTED): state EXPIRED, "TTL expired",
    attempts=1, never worked.
- Expiry is SILENT: nothing alerted anyone. Felix found both dead tasks ~23 h later by
  manually reading the ledger after Gustavo asked "how's it going."

## Questions the assessment must answer from code + ledger (never from agent prose)

1. Who is supposed to claim opencode.execute_task requests? (faifo-worker-relay?
   a separate opencode worker? per-captain hooks?) Is that claimer running, polling,
   crashed, or nonexistent for some minting paths?
2. What TTL do execute_task requests actually get, per minting path (captain_dispatch
   interceptor vs consult path)? Compare with the post-Nov-9 gate TTLs (86400 s).
3. Why did req_f28a28c6aa7e get a requeue + second attempt while the other two expired
   outright after attempt 1? Different TTLs, different paths, or claimer downtime windows?
4. Does anything watch for impending expiry (lease renewal, watchdog, alert)? Evidence says no.

## Requirements

- R1: No build task expires silently. A task is either claimed within a bounded window
  or its impending expiry escalates visibly (operator/Felix-visible) BEFORE TTL death.
- R2: execute_task TTLs must exceed realistic queue latency by a wide margin, or claiming
  must be lease/push-driven — not dependent on a poller happening to be alive.
- R3: Lease-expiry requeue behavior must be uniform across ALL minting paths.
- R4: The fix lives in the shared layer — one fix, all captains. No per-captain patches.
- R5: Gustavo's OOB rule (2026-11-09) is untouched: no content-triggered behavior changes.
- R6: Do NOT revive the AliExpress build (req_da4e448723fe stays expired — Gustavo's
  explicit decision 2026-11-11 23:07). It is not an acceptance vehicle.

## Acceptance (Felix runs live, post-deploy)

- A1: The exit-rule retrofit is re-minted as a real task and is CLAIMED and COMPLETED
  (it is genuinely wanted work: exit parameter on the Papa Johns procedures).
- A2: Synthetic execute_task probes minted via each minting path are all claimed within
  the bounded window; zero silent expiries.
- A3: Regression: gate dispatch cycle (a fresh consult → gate → captain_dispatch) still
  completes end-to-end; Papa Johns procedures from branch feat/task-req_f28a28c6aa7e are
  unaffected.
- If acceptance would require a protocol redesign (not a claim-path repair), STOP and
  report — Gustavo has a separate architecture discussion pending; this program fixes
  the defect, it does not redesign the protocol under a fix order.

## Process (the Nov 9 playbook)

1. Flash (agy, gemini-3.8-flash-high, plan mode) root-cause assessment from code + ledger.
2. Branch audit BEFORE implementation (unmerged work may already exist — sheath precedent).
3. Argon input (agy gemini-4-argon and/or the argon agent via the bridge) on the fix design.
4. Implement on a branch; full offline test suite; new tests for claim/TTL behavior.
5. Coordinator reports to Felix with evidence. Felix reviews; deploy + live acceptance
   stay Felix-verified. Rollback path recorded before any deploy.
Artifacts to: ~/workspace/agent-bridge/claim-fix-2026-11-11/ (assessment.md, branch-audit.md,
architecture.md, implementation.md).
