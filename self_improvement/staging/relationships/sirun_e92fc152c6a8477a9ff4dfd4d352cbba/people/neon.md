---
display_name: Neon
first_name: Neon
summary: Antigravity/Gemini lineup model (gemini-4-neon-high) between Hydrogen and Carbon; on Nov 24 Gustavo rejected its Ada spec and sent it the saopaulo VM-split inventory for a proposal.
---

# Neon

## Facts
- On 2026-11-18 Gustavo said Argon is out and Neon is replacing it between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- Neon replaces Argon in the Antigravity/Gemini lineup (memory/2026-11-18.md#L1120).
- Neon's agy model id was not recorded at first and was not to be invented (memory/2026-11-18.md#L1120); on 2026-11-24 it was confirmed live on agy as gemini-4-neon-high (message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).
- In the Ada improvement playbook run on 2026-11-23, Neon took the spec step after Hydrogen's assessment (message:assistant-msg-1f63014a-8cbb-42d8-98ba-519a2e89553e).
- Last spoke: 2026-11-24, when its split proposal was set in motion for the saopaulo VM workloads (message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).

## History
- 2026-11-18: Gustavo announced the lineup change — Argon out, Neon in, sitting between Hydrogen and Carbon (message:50534aed-71d1-4c48-9381-a1315874d478; memory/2026-11-18.md#L1120).
- 2026-11-23: Neon's fix spec for Ada's degraded consult was completed, and the playbook stopped at Gustavo's desk with nothing implemented or submitted (message:assistant-msg-fac69327-1028-6b1a-efb8-c82746441991). The spec proposes: a dedicated `svc-faifo-captain` key with an allowlist covering the whole cascade and retries off at the key level, a provider-diverse order and a hard 45-second budget; intent resolved before the defect branch with word-boundary matching, fixed at the shared layer so Santos Dumont's captain is covered too; and gate suppression while degraded preserved unchanged, pinned by regression tests (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f).
- 2026-11-23: Neon's spec also found a dormant prototype (`services/router/`) with a daily health-probe timer that ran that morning, logged 8 failed tiers, exited 0, and did nothing — and because it probes with the master key it is blind to the per-key mis-fit that killed Ada's consult. Its ownership recommendation is promoting that prototype into an `ai_router` captain with a deterministic, zero-LLM watchdog core — fit verification at deploy time plus a recurring audit, key-scoped health probing, drift detection, and bounded auto-correction with escalation to Gustavo (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). Gustavo had directed that the spec address the model-domain ownership gap — a standing function ensuring tiers fit the services and stay on optimal paths — and whether such a function already ran outside Faifo (message:fcc7aa32-b00b-455d-aac8-70cdffa88c51; message:66b5ac9e-91af-4989-b75b-4e0d5cd0751a).
- 2026-11-24: Gustavo rejected Neon's Ada spec as a basis to act and said do not act yet; nothing has been implemented and nothing has been submitted to Ada (message:assistant-msg-3eba1ba3-f5c9-a7d0-4a9f-b9505697e0b5).
- 2026-11-24: Gustavo stopped the improvised ADB placement on saopaulo and directed that the work be inventoried and sent to Neon or Carbon or whatever is available on Gemini to divide the work into an adequate split between resources and VMs (message:1018abca-2d44-4cc9-bd65-937ddcb3cdc5). The task inventory was written — host facts verified live, every current guest, and all eight workloads (thin client, Android dev + emulator, ADB harvests, the dataset build, GPU training, the 24/7 AI services, Regis's GPU jobs, the existing services), with constraints including 32 GB total, one RTX 3060, exclusive USB passthroughs, and no host reboots ever — and the split proposal is going to Neon (gemini-4-neon-high, confirmed live on agy) with seven explicit questions: ownership per workload, RAM/CPU totals, 3060 ownership, USB assignments, and ordered, reversible migration steps. Nothing gets placed, moved, or installed until Gustavo approves the split (message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).

## The relationship
- The user has named no personal relationship with Neon, so none is stated.
- What the interaction shows: Gustavo has designated Neon as Argon's successor in the Antigravity/Gemini lineup for the consult role Argon previously held. On 2026-11-24 Gustavo rejected Neon's Ada spec as a basis to act, and separately routed the saopaulo VM-split proposal to Neon, with his architecture decision as the gate before any placement or migration (message:assistant-msg-3eba1ba3-f5c9-a7d0-4a9f-b9505697e0b5; message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).

## In common

## Open threads
- [x] Confirm Neon's exact agy model id on the next agy run before using Neon for consult-grade second opinions (memory/2026-11-18.md#L1120) — confirmed 2026-11-24 as gemini-4-neon-high, live on agy (message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).
- [ ] Gustavo's architecture review of Neon's Nov 23 Ada/model-domain spec: the ownership choice (Neon recommends an `ai_router` captain built from the dormant router prototype) and the spec's other open questions, including a Rule-0 item on explicit build headers, are waiting for his call before implementation (message:assistant-msg-2667c612-fe65-46af-b4f2-18778220298f). UPDATED 2026-11-24: Gustavo rejected the spec as a basis to act and said do not act yet; nothing implemented or submitted to Ada (message:assistant-msg-3eba1ba3-f5c9-a7d0-4a9f-b9505697e0b5).
- [ ] Saopaulo VM-split proposal (sent to Neon 2026-11-24): Neon to answer the inventory's seven questions — ownership per workload, RAM/CPU totals, RTX 3060 ownership, USB assignments, and ordered, reversible migration steps. When the proposal lands it goes to Gustavo for the architecture decision; nothing is placed, moved, or installed until he approves the split (message:assistant-msg-a323e15d-267c-43d5-94a5-d3c93766714e).

## Strengthening
