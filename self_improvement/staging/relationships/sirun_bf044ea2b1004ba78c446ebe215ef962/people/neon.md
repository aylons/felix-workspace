---
display_name: "Neon"
first_name: "Neon"
summary: "Antigravity/Gemini model replacing Argon; on Nov 27, 2026 Gustavo made Neon Felix's consult-grade default via agy, its id confirmed live."
---

# Neon

## Facts
- On 2026-11-18 Gustavo said Argon is out and Neon is replacing it between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- Neon replaces Argon in the Antigravity/Gemini lineup (memory/2026-11-18.md#L1120).
- On 2026-11-27 Gustavo said Gemini got really good in the last few weeks, he wants it more integrated with Faifo, and he wants Felix to use it more; he then directed "Use Neon/Hydrogen for my work now, and draft the Faifo Gemini 4 plan" (message:d8385b25-d328-4269-b856-eee71bcc2ac8; message:a9aec178-a69e-4124-9540-3c28f9325e2f).
- Felix's model rule adopted 2026-11-27: Neon via agy is now the default for consult-grade work — specs, assessments, and second opinions — where Argon used to sit (message:assistant-msg-1369a358-3d4b-4c64-921c-cf36e61a1f72; memory/2026-11-27.md).
- Neon's agy model id was confirmed live on 2026-11-27: agy 1.5.17 lists gemini-4-neon-low/medium/high/xhigh, and a smoke test of gemini-4-neon-low returned NEON_OK (memory/2026-11-27.md).
- In the Ada improvement playbook run on 2026-11-23, Neon took the spec step after Hydrogen's assessment (message:assistant-msg-1f63014a-8cbb-42d8-98ba-519a2e89553e).
- On 2026-11-25 Gustavo asked whether to run a Neon session with a challenging evaluation of the Capital One complaints to be submitted and the rationale (message:e13b35bd-5cd0-4476-be36-624bb242a7d6).
- Last spoke: 2026-11-27, when Neon reviewed the Faifo Gemini 4 plan draft (see History).

## History
- 2026-11-18: Gustavo announced the lineup change — Argon out, Neon in, sitting between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- 2026-11-23: Neon's fix spec for Ada's degraded consult was completed, and the playbook stopped at Gustavo's desk with nothing implemented or submitted (message:assistant-msg-fac69327-1028-6b1a-efb8-c82746441991). The spec proposes: a dedicated `svc-faifo-captain` key with an allowlist covering the whole cascade and retries off at the key level, a provider-diverse order and a hard 45-second budget; intent resolved before the defect branch with word-boundary matching, fixed at the shared layer so Santos Dumont's captain is covered too; and gate suppression while degraded preserved unchanged, pinned by regression tests (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- 2026-11-23: Neon's spec also found a dormant prototype (`services/router/`) with a daily health-probe timer that ran that morning, logged 8 failed tiers, exited 0, and did nothing — and because it probes with the master key it is blind to the per-key mis-fit that killed Ada's consult. Its ownership recommendation is promoting that prototype into an `ai_router` captain with a deterministic, zero-LLM watchdog core — fit verification at deploy time plus a recurring audit, key-scoped health probing, drift detection, and bounded auto-correction with escalation to Gustavo (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). Gustavo had directed that the spec address the model-domain ownership gap — a standing function ensuring tiers fit the services and stay on optimal paths — and whether such a function already ran outside Faifo (message:fcc7aa32-b00b-455d-aac8-70cdffa88c51; message:66b5ac9e-91af-4989-b75b-4e0d5cd0751a).
- 2026-11-25: a Neon session (xhigh, ~10 minutes, three chairs: Capital One's response team, a CFPB analyst, and an honest strategist) gave a challenging evaluation of the complaints to be submitted and returned a verdict of EDIT FIRST on all three texts; Félix then verified its load-bearing claims against the actual record, conceding several catches were real — including that Exhibit F impeaches the CFPB complaint, that "at the support team's invitation" is unsupported, and that the money framing hides the waiting period (message:assistant-msg-5144196f-e0e8-4694-828f-2bcd12cca414; message:assistant-msg-f9400eb4-4a42-4b14-920a-ca89752f896a).
- 2026-11-27: Felix drafted the Faifo Gemini 4 plan (~/workspace/agent-bridge/faifo-gemini-4-plan-2026-11-27.md) at Gustavo's direction, and Neon reviewed the draft in plan mode and caught two real holes, both folded into the plan: the cascade budget did not add up (five 10-second slots under a 45-second deadline starve the last slot and the CLI fallback, and Neon with thinking on false-times-out at 10 seconds), and per-domain key files in one shared process are accounting, not isolation, so keys have to be cached at startup and passed explicitly per request (message:assistant-msg-83cbe31d-dd05-49c2-a555-15c695b5534c; memory/2026-11-27.md).
- 2026-11-27: Gustavo approved the plan as the basis to act (D1) and decided per-captain keys via key-file lookup, Shape A (D2), lifting the Nov 24 stop for this plan; each phase still needs its own exact-change go (message:assistant-msg-4d84d93a-ee2b-4fb9-9199-c9a2c80ab74f; memory/2026-11-27.md).
- 2026-11-27: Phase 0 of the plan was applied — Gemini 4 (Hydrogen, Neon, Carbon) added to LiteLLM and ping-tested, all three returning HTTP 200; the opencode key still cannot use the new models until Phase 1 key allowlists are updated (message:assistant-msg-9d839438-8f60-4cd6-91ce-fc5d7401a210; memory/2026-11-27.md).
- 2026-11-27: Phase 3 of the plan was applied — intent is now classified once at the consult boundary and carried through, and the defect check uses word boundaries — implementing the intent-before-defect shape from Neon's Nov 23 spec. The A6 check passed live (the verbatim Nov 23 query now returns a build specification), 74 of 74 tests pass, committed as 66e6c82, and the work was later merged to master at fc53f87 (message:assistant-msg-8ba98421-3a46-44cd-9f8d-23ef977ff0f6; MEMORY.md).
- 2026-11-27: on D3 Neon recommended option (b) — promote services/router/ to a watchdog captain — and Gustavo chose option (c), the full new LLM domain, instead (message:assistant-msg-c6178a4f-ad25-4b0a-baa9-fa1b9da99547; message:01ef758c-5b86-4906-9efa-a718321558cb).

## The relationship
- The user has named no personal relationship with Neon, so none is stated.
- What the interaction shows: Gustavo has designated Neon as Argon's successor in the Antigravity/Gemini lineup for the consult role Argon previously held. On 2026-11-23 Gustavo's architecture call on Neon's spec is the gate before anything is implemented (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- On 2026-11-25 Gustavo turned to Neon for an adversarial, challenging evaluation of his Capital One complaints before filing (message:e13b35bd-5cd0-4476-be36-624bb242a7d6).
- On 2026-11-27 Gustavo directed Felix to use Neon for his work now, as the consult-grade default (message:a9aec178-a69e-4124-9540-3c28f9325e2f).

## In common

## Open threads
- [x] Confirm Neon's exact agy model id on the next agy run before using Neon for consult-grade second opinions (memory/2026-11-18.md#L1120). CONFIRMED 2026-11-27: agy 1.5.17 lists gemini-4-neon-low/medium/high/xhigh, and gemini-4-neon-low returned NEON_OK (memory/2026-11-27.md).
- [ ] Gustavo's architecture review of Neon's Nov 23 Ada/model-domain spec: the ownership choice (Neon recommends an `ai_router` captain built from the dormant router prototype) and the spec's other open questions, including a Rule-0 item on explicit build headers, are waiting for his call before implementation (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). UPDATED 2026-11-27: D3 decided — full new LLM domain (option c), not Neon's recommended watchdog (b); the captain is still open, and D4–D8 remain open.
- [ ] Capital One complaints after Neon's Nov 25 evaluation: EDIT FIRST on all three texts, with Gustavo's decisions pending on deleting the affirmative-facts paragraph and the §17.1 closing sentence, and on sequencing — Neon argued filing both that day was premature (message:assistant-msg-f9400eb4-4a42-4b14-920a-ca89752f896a).
- [ ] Faifo Gemini 4 plan decisions D4–D8 (Carbon ceiling, canary order after Ada, spend guard, Orchestrator trial, 45 vs 50 s budget) remain open after D1, D2 and D3 were decided 2026-11-27 (memory/2026-11-27.md; MEMORY.md).

## Strengthening
