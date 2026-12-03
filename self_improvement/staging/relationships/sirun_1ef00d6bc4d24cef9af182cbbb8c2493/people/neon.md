---
display_name: Neon
first_name: Neon
summary: Antigravity/Gemini model replacing Argon on Nov 18, between Hydrogen and Carbon; on Nov 24 Gustavo rejected its shared captain key, kept OpenCode, and parked its Ada spec.
---

# Neon

## Facts
- On 2026-11-18 Gustavo said Argon is out and Neon is replacing it between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- Neon replaces Argon in the Antigravity/Gemini lineup (memory/2026-11-18.md#L1120).
- Neon's agy model id is not recorded: it must be confirmed on the next agy run before Neon is used for consult-grade second opinions, and must not be invented (memory/2026-11-18.md#L1120).
- In the Ada improvement playbook run on 2026-11-23, Neon took the spec step after Hydrogen's assessment (message:assistant-msg-1f63014a-8cbb-42d8-98ba-519a2e89553e).
- Last spoke: 2026-11-24, when Gustavo reviewed the direction from Neon's spec and corrected it — per-captain keys, OpenCode CLI kept, and no action yet (message:2ff1bfad-dfd8-4b36-b274-b87cd893d611; message:assistant-msg-52e90fc0-b711-4b1b-93cc-0b4ca59731fa).

## History
- 2026-11-18: Gustavo announced the lineup change — Argon out, Neon in, sitting between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- 2026-11-23: Neon's fix spec for Ada's degraded consult was completed, and the playbook stopped at Gustavo's desk with nothing implemented or submitted (message:assistant-msg-fac69327-1028-6b1a-efb8-c82746441991). The spec proposes: a dedicated `svc-faifo-captain` key with an allowlist covering the whole cascade and retries off at the key level, a provider-diverse order and a hard 45-second budget; intent resolved before the defect branch with word-boundary matching, fixed at the shared layer so Santos Dumont's captain is covered too; and gate suppression while degraded preserved unchanged, pinned by regression tests (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- 2026-11-23: Neon's spec also found a dormant prototype (`services/router/`) with a daily health-probe timer that ran that morning, logged 8 failed tiers, exited 0, and did nothing — and because it probes with the master key it is blind to the per-key mis-fit that killed Ada's consult. Its ownership recommendation is promoting that prototype into an `ai_router` captain with a deterministic, zero-LLM watchdog core — fit verification at deploy time plus a recurring audit, key-scoped health probing, drift detection, and bounded auto-correction with escalation to Gustavo (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). Gustavo had directed that the spec address the model-domain ownership gap — a standing function ensuring tiers fit the services and stay on optimal paths — and whether such a function already ran outside Faifo (message:fcc7aa32-b00b-455d-aac8-70cdffa88c51; message:66b5ac9e-91af-4989-b75b-4e0d5cd0751a).
- 2026-11-24: Felix summarised the platform package from Neon's spec and Hydrogen's assessment for Gustavo — claim-path F1–F6, the captain cascade fix, and whether to create an `ai_router` ownership domain (message:assistant-msg-a6461482-d8bc-4791-886b-95e11d814dd1).
- 2026-11-24: Gustavo corrected the spec's direction in his own words: "Each captain should have its own key" even if they use the same models and settings; he rejected solving the problem by disabling the OpenCode CLI — "I like the open code CLI it works well" — and said the LiteLLM configuration and who uses what must be fixed instead, with intent precedence at protocol level; he also pointed to a dedicated domain to keep the LLM layer and possibly other AI infrastructure (message:2ff1bfad-dfd8-4b36-b274-b87cd893d611).
- 2026-11-24: Gustavo said "don't act on this yet" — he has deeper architectural thoughts he cannot settle now and asked to be reminded later today; Felix parked the item as "Model and AI infrastructure domain architecture", recorded the corrections as governing direction superseding the spec, kept Neon's spec as evidence/input only, and set a reminder for around 19:07 that day (message:2ff1bfad-dfd8-4b36-b274-b87cd893d611; message:assistant-msg-52e90fc0-b711-4b1b-93cc-0b4ca59731fa).

## The relationship
- The user has named no personal relationship with Neon, so none is stated.
- What the interaction shows: Gustavo has designated Neon as Argon's successor in the Antigravity/Gemini lineup for the consult role Argon previously held, pending confirmation of Neon's exact agy model id. On 2026-11-23 Gustavo's architecture call on Neon's spec is the gate before anything is implemented (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- On 2026-11-24 Gustavo exercised that gate: he overruled the spec's shared-key shortcut and its implied OpenCode change, while leaving the deeper dedicated AI-infrastructure domain idea open for a later conversation (message:2ff1bfad-dfd8-4b36-b274-b87cd893d611).

## In common

## Open threads
- [ ] Confirm Neon's exact agy model id on the next agy run before using Neon for consult-grade second opinions (memory/2026-11-18.md#L1120).
- [ ] Gustavo's architecture review of Neon's Nov 23 Ada/model-domain spec: the ownership choice (Neon recommends an `ai_router` captain built from the dormant router prototype) and the spec's other open questions, including a Rule-0 item on explicit build headers, are waiting for his call before implementation (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). UPDATED 2026-11-24: Gustavo decided per-captain LiteLLM keys (not one shared captain key), OpenCode CLI stays enabled, LiteLLM configuration and who-uses-what is to be fixed, and intent precedence belongs at protocol level; the dedicated LLM/AI-infrastructure domain is to be explored in a deeper architecture conversation later on Nov 24 — nothing is to be acted on, implemented, or sent to Ada until then (message:2ff1bfad-dfd8-4b36-b274-b87cd893d611; message:assistant-msg-52e90fc0-b711-4b1b-93cc-0b4ca59731fa).

## Strengthening
