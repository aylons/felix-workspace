---
display_name: Faifo captains
summary: Gustavo's Faifo domain captains; the gate-loop fix shipped Nov 9, but Ada's first live consult on Nov 10 returned degraded and acceptance A1–A10 remains un-run.
---

# Faifo captains

## Purpose
The Faifo domain captains: each owns a domain on Gustavo's VPS infrastructure, and Gustavo routes build, governance, memory, and automation work to them through Felix and the bridge. The fleet gets larger builds done without spending his own tokens on execution; on 2026-11-08 he set out to give each captain its own Telegram bot (message:3131cca6-0a38-4202-872c-5a422fa943de).

## Members
- [Ada Lovelace](../people/ada-lovelace.md): captain of the browser_automation domain (memory/2026-11-05.md#L749).
- [Argon](../people/argon.md): consulted for consolidation and spec generation; delivered the Mudroom Rev B package (memory/2026-11-06.md#L271) and the gate-loop fix spec, reported finished 2026-11-09 (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- [Uncle Ho](../people/uncle-ho.md): the governance endpoint, reached via uncle_ho.consult; distinct from the Hoan Kiem vault (memory/2026-10-31.md#L71).
- [Santos Dumont](../people/santos-dumont.md): captain of the bancada (developer) domain, per Gustavo on 2026-10-28 (memory/2026-10-29.md#L139); the ComEd bill build was handed to bancada under him (memory/2026-10-30.md#L590).
- [Scout](../people/scout.md): Scout Captain; Gustavo corrected Felix on 2026-10-24 that Scout must not be handed non-Scout build work (memory/2026-10-24.md#L26).
- [Kim Quy](../people/kim-quy.md): captain of Hoan Kiem, the semantic memory and cold vault domain (memory/2026-10-31.md#L71).

## Dynamics
- Gustavo is the operator and approval gate: he dispatches gates, decides architecture, and takes structural/design decisions himself; Felix writes specs, submits consults, and verifies whatever the captains claim before it counts as done.
- Domain ownership is strict: work goes to the captain whose domain it is, and Gustavo corrects misrouting when he sees it (memory/2026-10-24.md#L26).
- The consult layer is the weak point: replies have repeatedly come back as deterministic triage or echo, and on 2026-11-08 the gate loop was diagnosed — dispatching a gate through consult mints a fresh gate instead of clearing it, a hardcoded mock was once served as a captain reply, and a ComEd template rule overwrote a real Tool Library answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- Flash's assessment on 2026-11-09 traced that weak point to one shared layer: the same captain code serves Ada, bancada, and Scout (Uncle Ho partially), while Argon shares none of it. Templates are hardcoded branches running before the real LLM answer, and every gate ever created expired, never claimed or polled, with a TTL bug killing gates at 30 minutes instead of 24 hours (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1).
- Argon's review on 2026-11-09 added three causes beyond the assessment's seven: prompt contamination, the cascade trap (the Groq route's 8k tokens-per-minute ceiling vs ~11k-token prompts guaranteeing 429s misread as offline), and envelope shape drift. Argon converged on the mechanism Gustavo ruled on — an out-of-band system_override channel — plus deleting verdict synthesis and atomic ledger-driven gate claims (memory/2026-11-09.md#L850).
- Gustavo's rulings on 2026-11-09: template branches may fire only on an out-of-band signal, never on request content; Argon is to be used to improve the other captains; and a branch audit for unmerged prior fix work is required before implementation (message:ade136bd-98a1-4cc5-8ef1-565f7d54f07d; message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- Contact today funnels through one butler bot (@bruno_vps_bot) plus a one-way pager; on 2026-11-09 Gustavo began creating the per-captain bots through BotFather: Ada's first, then Uncle Ho's, with the other four remaining (message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- Acceptance is explicit for the whole fleet: on 2026-11-09 Gustavo directed "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35) — a consult must answer about what was asked from the real LLM path, and a dispatched gate must actually build, verified live (message:assistant-msg-1aa9600a-4d9d-441e-8e2d-fd4a538eb527).
- First live evidence after the fix, on 2026-11-10: Ada's consult on registering amazon_account_history returned honestly degraded (degraded_mode=true, DEGRADED_LLM_UNAVAILABLE) instead of a confident fake answer, but nothing was registered; Felix did not re-submit, and acceptance A1–A10 remains un-run (message:assistant-msg-64a36e1a-6040-a899-ba72-3b19997f8d36).

## Themes
- Browser automation as a callable service for Felix: Amazon lookup, store lookup, ComEd bill retrieval, Chicago Tool Library procedures, Temu order history (message:assistant-msg-fc8d6c67-bfd9-4d3a-bd79-788471a352cd).
- Verified, never simulated: builds count only when a live acceptance check passes against Gustavo's real data, and mutations sit behind confirm gates.
- The captains' own dispatch machinery: improving it until the captains are fully functional is Gustavo's standing project, worked on 2026-11-05 and again on 2026-11-08 (memory/2026-11-05.md#L749; message:320089ad-09da-4517-9cc6-d36d555a20ea).

## Open threads
- [ ] Create the remaining per-captain Telegram bots via BotFather: Ada's and Uncle Ho's were created 2026-11-09; Santos-Dumont, Scout, Argon, and Kim Quy remain, and token wiring follows once the per-captain bot module exists (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- [ ] Gate-loop fix: Argon's spec is finished; Felix set its open questions to defaults after Gustavo moved the work on. Flash implementation was running 2026-11-09 on branch fix/captain-gate-loop; Felix then runs live answer-and-act acceptance for Ada first, then every captain. The Amazon and CTL builds stay parked until that passes (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Systematic fix for all captains: Gustavo ordered developer agents launched on 2026-11-09, with Argon on architecture after Felix's spec (message:42ed9cca-e4ee-4ea9-a587-0b281b739fed). Flash's assessment and Argon's review are with the coordinator to reconcile before implementation, and only Gustavo un-parks the builds (memory/2026-11-09.md#L850).
- [ ] Branch audit before implementation: every branch touching the captain/gate code is to be diffed against master for prior fix attempts, the coordinator reporting findings instead of merging on its own authority (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- [ ] Faifo protocol and architecture discussion: Gustavo said on 2026-11-09 he has to discuss the whole protocol and architecture, while the fix program was mid-flight; no answer from Gustavo is recorded here (message:faca79a6-3f5e-466a-8078-8d567455e60a).
- [ ] Gustavo is personally improving the captains' dispatching layer and engaging Ada directly on the Navigator findings from 2026-11-05 (memory/2026-11-05.md#L749).
- [ ] Live acceptance after the fix: Ada's first live consult on 2026-11-10 returned degraded and did not register amazon_account_history; Felix did not re-submit it, and acceptance A1–A10 remains un-run (message:assistant-msg-64a36e1a-6040-a899-ba72-3b19997f8d36).
