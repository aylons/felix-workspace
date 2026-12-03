# Problem spec — captains convert live-execution requests into gated build requests

Felix, 2026-11-17 ~22:48 CST. Gustavo's directive (Faifo chat, 22:48): "Identify the root cause of this behavior and fix it for all captains."

## The incident

- 2026-11-17 22:02 CST: Felix sent `browser_automation.consult` req_c657b9b469bc — a bounded LIVE EXECUTION request: run a Walmart fact-check for the SYNCO P2ST mic (item 16580173566, $19.99, ship-to 60640) in felix-browser on bruno-home, guest checkout, hard stop before payment, no order, no account. Deliverables: shipping fee, all-in total, delivery ETA, return terms. No build was requested.
- Ada's result: intent BUILD_SPECIFICATION, feasibility REQUIRES_HACKER_BUILD, action ESCALATE_OPERATOR_GATE, gate req_bb1a1e9dcb76 AWAITING_OPERATOR_DISPATCH. She authored a build spec and executed nothing. Zero of the four facts returned.
- Gustavo was offered dispatch-or-Felix-runs-it at 22:04; instead he ordered the systemic fix (22:48).

## The behavior to root-cause

When a request asks a captain to DO a bounded live task and no registered procedure matches it, the captain forces it into the build lane (classify BUILD_SPECIFICATION → mint operator gate → wait) instead of executing it or honestly reporting it cannot execute. This is the third captain-layer failure family Felix has had to escalate (Nov 9 envelope/template fix; Nov 11 claim-path fix) and the second time an Ada consult turned a doing-request into a building-request (cf. amazon_account_history registration attempt, 2026-11-10).

## Questions the root-cause pass must answer from code + ledger (not inference)

- Q1: Does any captain have a live ad-hoc execution path that actually executes? Felix's 2026-11-02 live tests found browser_automation execution SIMULATED (driver_step records traces, run_procedure returns placeholders in ~1 s). Is that still true at current master? If execution was never wired, the build gate may be the only path the code has — the root cause is then architectural, not classification.
- Q2: Where in the shared captain layer (services/scout/faifo/captain.py, captain_conversation.py, per-domain captains) does a missing-procedure execution request become BUILD_SPECIFICATION? Is there an EXECUTION intent class at all? What are the classifier's buckets and their triggers?
- Q3: The Nov 9 fix (master df078b1) made inquiries conclude ANSWER_COMPLETE with no gate via intent-derived gap detection. Did that change cover execution requests, or only inquiries? Show the code path this incident took, step by step, against the ledger record for req_c657b9b469bc.
- Q4: Is "gap → gate" the designed fallback for every unregistered capability (working-as-designed, design lacks an execution lane), or a misclassification of a request type the design does cover?

## Requirements

- R1: Root cause stated from code + ledger evidence, with file/line citations Felix can re-verify. No LLM-stated thresholds or behaviors without code traces.
- R2: After the fix, a bounded live-execution request to any captain ends in exactly one of: (a) executed, with real results; or (b) an honest CANNOT_EXECUTE (or equivalent) naming the missing capability — never a silent conversion to a build gate.
- R3: Build gates mint ONLY when the requester asked for a durable capability/build, or explicitly accepts a build instead of execution after being told execution is unavailable.
- R4: No regressions: Nov 9 fix behaviors hold (degraded honesty, no content-triggered template branches — the OOB rule is untouched; fixtures stay env-gated). Acceptance A1–A10 from the Nov 9 program are still unrun; do not claim them.
- R5: Before any implementation, establish the claim-path fix state: the 2026-11-12 resumed coordinator never reported back. Branch audit must cover fix/captain-claim-path, master, feat/operator-sla-phase1, feat/task-req_f28a28c6aa7e (hands off), and the relay journal question from the claim-fix spec. If the claim-path fix is implemented-but-unmerged, sequence this fix on top of it or flag the conflict to Felix — do not stack blindly.
- R6: Felix live acceptance (post-deploy, Felix runs it): re-issue the Walmart SYNCO fact-check verbatim and one execution request to a second captain. Pass = facts returned or honest cannot-execute, zero build gates minted for execution requests, plus a regression gate-cycle (a genuine build request still gates and dispatches correctly).

## Process (standing playbook)

Assessment first (Antigravity assessment model — Flash's successor is Hydrogen per Gustavo 2026-11-13; confirm the agy model id live, do not invent one) → Argon (the model, via agy) architecture review of the fix design → implement on a branch via the VPS coding agents (opencode/agy under aylons; Gemini named tiers first, DeepSeek second; never opaque aliases) → full test suite → coordinator report to Felix with evidence. NO merge, NO deploy, NO service restarts: deploy is Felix's step after review. Long VPS work via nohup + log; SSH via ~/workspace/agent-bridge/ssh-vps.sh.

## Hard constraints

- Do not dispatch gate req_bb1a1e9dcb76. Do not re-run the Walmart check as a substitute for the fix.
- Do not touch feat/task-req_f28a28c6aa7e (Papa Johns build). AliExpress build req_da4e448723fe stays EXPIRED.
- Nothing state-changing on network/mission-critical infrastructure.
- Artifacts in ~/workspace/agent-bridge/execution-gate-fix-2026-11-17/ (assessment.md, branch-audit.md, architecture.md, implementation.md, prompts).
