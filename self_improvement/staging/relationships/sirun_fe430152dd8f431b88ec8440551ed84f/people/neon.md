---
display_name: "Neon"
first_name: "Neon"
summary: "Antigravity/Gemini lineup model replacing Argon on Nov 18; on Nov 27 the Gemini 4 rule put Neon on consult-grade work via agy, and Gustavo approved the Faifo Gemini 4 plan Neon's review improved."
---

# Neon

## Facts
- On 2026-11-18 Gustavo said Argon is out and Neon is replacing it between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- Neon replaces Argon in the Antigravity/Gemini lineup (memory/2026-11-18.md#L1120).
- Neon's agy model id was verified live on 2026-11-27 (NEON_OK), closing the Nov 18 open item; the id value itself is not recorded here (MEMORY.md).
- Gemini 4 rule (Gustavo, 2026-11-27): Felix uses Neon via agy for consult-grade work (specs, assessments, second opinions); Hydrogen via agy for fast execution; Carbon only for the hardest architecture (MEMORY.md).
- In the Ada improvement playbook run on 2026-11-23, Neon took the spec step after Hydrogen's assessment (message:assistant-msg-1f63014a-8cbb-42d8-98ba-519a2e89553e).
- On 2026-11-25 Gustavo asked whether to run a Neon session with a challenging evaluation of the Capital One complaints to be submitted and the rationale (message:e13b35bd-5cd0-4476-be36-624bb242a7d6).
- On 2026-11-27 Neon reviewed the Faifo Gemini 4 plan draft and caught two real holes — cascade budget arithmetic and in-process key isolation — both folded into the plan (MEMORY.md).

## History
- 2026-11-18: Gustavo announced the lineup change — Argon out, Neon in, sitting between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- 2026-11-23: Neon's fix spec for Ada's degraded consult was completed, and the playbook stopped at Gustavo's desk with nothing implemented or submitted (message:assistant-msg-fac69327-1028-6b1a-efb8-c82746441991). The spec proposes: a dedicated `svc-faifo-captain` key with an allowlist covering the whole cascade and retries off at the key level, a provider-diverse order and a hard 45-second budget; intent resolved before the defect branch with word-boundary matching, fixed at the shared layer so Santos Dumont's captain is covered too; and gate suppression while degraded preserved unchanged, pinned by regression tests (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- 2026-11-23: Neon's spec also found a dormant prototype (`services/router/`) with a daily health-probe timer that ran that morning, logged 8 failed tiers, exited 0, and did nothing — and because it probes with the master key it is blind to the per-key mis-fit that killed Ada's consult. Its ownership recommendation is promoting that prototype into an `ai_router` captain with a deterministic, zero-LLM watchdog core — fit verification at deploy time plus a recurring audit, key-scoped health probing, drift detection, and bounded auto-correction with escalation to Gustavo (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). Gustavo had directed that the spec address the model-domain ownership gap — a standing function ensuring tiers fit the services and stay on optimal paths — and whether such a function already ran outside Faifo (message:fcc7aa32-b00b-455d-aac8-70cdffa88c51; message:66b5ac9e-91af-4989-b75b-4e0d5cd0751a).
- 2026-11-25: a Neon session (xhigh, ~10 minutes, three chairs: Capital One's response team, a CFPB analyst, and an honest strategist) gave a challenging evaluation of the complaints to be submitted and returned a verdict of EDIT FIRST on all three texts; Félix then verified its load-bearing claims against the actual record, conceding several catches were real — including that Exhibit F impeaches the CFPB complaint, that "at the support team's invitation" is unsupported, and that the money framing hides the waiting period (message:assistant-msg-5144196f-e0e8-4694-828f-2bcd12cca414; message:assistant-msg-f9400eb4-4a42-4b14-920a-ca89752f896a).
- 2026-11-27: Gustavo said Gemini got really good in the last few weeks and he wants it more integrated with Faifo, and Felix to use it more (message:d8385b25-d328-4269-b856-eee71bcc2ac8). The Gemini 4 rule followed the same day (see Facts), and Neon's agy id was verified live (NEON_OK) (MEMORY.md).
- 2026-11-27: Neon reviewed the Faifo Gemini 4 plan draft (~/workspace/agent-bridge/faifo-gemini-4-plan-2026-11-27.md) and caught two real holes — cascade budget arithmetic and in-process key isolation — both folded in; decisions D1–D8 still awaited Gustavo at that point (MEMORY.md). Later the same day Gustavo decided D1 + D2 ("yes"): the plan is approved as the basis to act, with per-captain keys via Shape A (key-file lookup, keys cached in-memory, passed explicitly per request), not process isolation first; each phase's state change still needs its own exact-change go (MEMORY.md).

## The relationship
- The user has named no personal relationship with Neon, so none is stated.
- What the interaction shows: Gustavo has designated Neon as Argon's successor in the Antigravity/Gemini lineup for the consult role Argon previously held; Neon's agy id was verified live on 2026-11-27. On 2026-11-23 Gustavo's architecture call on Neon's spec is the gate before anything is implemented (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- On 2026-11-25 Gustavo turned to Neon for an adversarial, challenging evaluation of his Capital One complaints before filing (message:e13b35bd-5cd0-4476-be36-624bb242a7d6).
- On 2026-11-27 Gustavo said he wants Gemini more integrated with Faifo and Felix to use it more, and set the Gemini 4 rule putting Neon on consult-grade work (message:d8385b25-d328-4269-b856-eee71bcc2ac8; MEMORY.md).

## In common

## Open threads
- [x] Confirm Neon's exact agy model id on the next agy run before using Neon for consult-grade second opinions (memory/2026-11-18.md#L1120). CLOSED 2026-11-27: verified live (NEON_OK) (MEMORY.md).
- [ ] Gustavo's architecture review of Neon's Nov 23 Ada/model-domain spec: the ownership choice (Neon recommends an `ai_router` captain built from the dormant router prototype) and the spec's other open questions, including a Rule-0 item on explicit build headers, are waiting for his call before implementation (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- [ ] Capital One complaints after Neon's Nov 25 evaluation: EDIT FIRST on all three texts, with Gustavo's decisions pending on deleting the affirmative-facts paragraph and the §17.1 closing sentence, and on sequencing — Neon argued filing both that day was premature (message:assistant-msg-f9400eb4-4a42-4b14-920a-ca89752f896a).
- [ ] Faifo Gemini 4 plan (DRAFT 2026-11-27): decisions D3–D8 still await Gustavo (incl. LLM domain, Carbon ceiling, 45 vs 50 s budget); D1 + D2 decided Nov 27 — plan approved as basis to act, per-captain keys via Shape A. LiteLLM on bruno-home still has NO Gemini 4 models, so opencode and Faifo captains cannot use them yet; Neon's ≥v1.110.0 threshold is unverified and the Phase 0 ping test settles Gemini 4 support, not the version number (MEMORY.md).

## Strengthening
