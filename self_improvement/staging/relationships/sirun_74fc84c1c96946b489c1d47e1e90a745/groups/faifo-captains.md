---
display_name: Faifo captains
summary: Gustavo's Faifo domain captains; Nov 9 Argon's review added three causes to the shared-layer root cause, and Gustavo ruled template branches OOB-only and wants a full protocol discussion.
---

# Faifo captains

## Purpose
The Faifo domain captains: each owns a domain on Gustavo's VPS infrastructure, and Gustavo routes build, governance, memory, and automation work to them through Felix and the bridge. The fleet gets larger builds done without spending his own tokens on execution; on 2026-11-08 he set out to give each captain its own Telegram bot (message:3131cca6-0a38-4202-872c-5a422fa943de).

## Members
- [Ada Lovelace](../people/ada-lovelace.md): captain of the browser_automation domain (memory/2026-11-05.md#L749).
- [Argon](../people/argon.md): consulted for consolidation and spec generation; delivered the Mudroom Rev B package (memory/2026-11-06.md#L271) and the gate-loop fix spec, reported finished 2026-11-09 (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- [Uncle Ho](../people/uncle-ho.md): the governance endpoint, reached via uncle_ho.consult; distinct from the Hoan Kiem vault (memory/2026-10-31.md#L71). Gustavo expected domain-creation and high-level architecture decisions to be his (memory/2026-10-30.md#L613).
- [Santos Dumont](../people/santos-dumont.md): captain of the bancada (developer) domain, per Gustavo on 2026-10-28 (memory/2026-10-29.md#L139); the ComEd bill build was handed to bancada under him (memory/2026-10-30.md#L590).
- [Scout](../people/scout.md): Scout Captain; Gustavo corrected Felix on 2026-10-24 that Scout must not be handed non-Scout build work — "it's not his job" (memory/2026-10-24.md#L26).
- [Kim Quy](../people/kim-quy.md): captain of Hoan Kiem, the semantic memory and cold vault domain (memory/2026-10-31.md#L71).

## Dynamics
- Gustavo is the operator and approval gate: he dispatches gates, decides architecture, and takes structural/design decisions himself; Felix writes specs, submits consults, and verifies whatever the captains claim before it counts as done.
- Domain ownership is strict: work goes to the captain whose domain it is (browser automation to Ada, development builds to bancada, governance questions to Uncle Ho), and Gustavo corrects misrouting when he sees it (memory/2026-10-24.md#L26).
- The consult layer is the weak point: replies have repeatedly come back as deterministic triage or echo, and on 2026-11-08 the gate loop was diagnosed — dispatching a gate through consult mints a fresh gate instead of clearing it, a hardcoded mock was once served as a captain reply, and a ComEd template rule overwrote a real Tool Library answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- Flash's assessment on 2026-11-09 traced that weak point to one shared layer: the same captain code serves Ada, bancada, and Scout (Uncle Ho partially), while Argon shares none of it — Argon is a standalone CDP daemon, never built on the shared framework. Templates are hardcoded branches running before the real LLM answer (the ComEd branch trips on "fetch" inside "comed.fetch_bill"), and every gate ever created expired, never claimed or polled, with a TTL bug killing gates at 30 minutes instead of 24 hours (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1).
- Argon's review on 2026-11-09 added three causes beyond the assessment's seven: prompt contamination (no fence isolating the query), the cascade trap quantified (the Groq route's 8k tokens-per-minute ceiling vs ~11k-token prompts guaranteeing 429s misread as offline), and envelope shape drift (live and fallback payloads differ, the connector force-stamps REVIEWED, downstream leans on verdict synthesis). Argon converged on the mechanism Gustavo ruled on minutes earlier — an out-of-band system_override channel — plus deleting verdict synthesis, a strictly validated envelope with handler-stamped degraded flags, and atomic ledger-driven gate claims (memory/2026-11-09.md#L850).
- Gustavo's rulings on 2026-11-09: template branches may fire only on an out-of-band signal, never on request content; Argon is to be used to improve the other captains; and a branch audit for unmerged prior fix work is now required before implementation, since the first assessment diffed against master only (message:ade136bd-98a1-4cc5-8ef1-565f7d54f07d; message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- Contact today funnels through one butler bot (@bruno_vps_bot) plus a one-way pager; on 2026-11-09 Gustavo began creating the per-captain bots through BotFather: Ada's first, then Uncle Ho's, with the other four remaining (message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- Acceptance is explicit for the whole fleet: on 2026-11-09 Gustavo directed "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35) — a consult must answer about what was asked from the real LLM path, and a dispatched gate must actually build, verified live rather than by a status string (message:assistant-msg-1aa9600a-4d9d-441e-8e2d-fd4a538eb527).

## Themes
- Browser automation as a callable service for Felix: Amazon lookup, store lookup, ComEd bill retrieval, Chicago Tool Library procedures, Temu order history (message:assistant-msg-fc8d6c67-bfd9-4d3a-bd79-788471a352cd).
- Verified, never simulated: builds count only when a live acceptance check passes against Gustavo's real data, and mutations sit behind confirm gates.
- The captains' own dispatch machinery: improving it until the captains are fully functional is Gustavo's standing project, worked on 2026-11-05 and again on 2026-11-08 (memory/2026-11-05.md#L749; message:320089ad-09da-4517-9cc6-d36d555a20ea).

## Open threads
- [ ] Create the remaining per-captain Telegram bots via BotFather from Gustavo's phone (usernames faifo_ada_bot, faifo_uncleho_bot, faifo_santos_bot, faifo_scout_bot, faifo_argon_bot, faifo_kimquy_bot): Ada's and Uncle Ho's were created 2026-11-09; Santos-Dumont, Scout, Argon, and Kim Quy remain, paced by the BotFather cooldown, and token wiring follows once the per-captain bot module exists (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac; message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Gate-loop fix: Argon's spec is finished; Felix set its open questions to defaults after Gustavo moved the work on. Flash implementation was running 2026-11-09 on branch fix/captain-gate-loop; Felix then runs live answer-and-act acceptance for Ada first, then every captain. The Amazon and CTL builds stay parked until that passes (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Systematic fix for all captains: Gustavo ordered developer agents launched on 2026-11-09, with Argon on architecture after Felix's spec (message:42ed9cca-e4ee-4ea9-a587-0b281b739fed). Flash's assessment landed at 15:41 and Argon's review followed with three more causes and five stress checks; both are with the coordinator to reconcile before implementation, and only Gustavo un-parks the builds (memory/2026-11-09.md#L850).
- [ ] Branch audit before implementation: every branch touching the captain/gate code is to be diffed against master for prior fix attempts, the coordinator reporting findings instead of merging on its own authority (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- [ ] Faifo protocol and architecture discussion: Gustavo said on 2026-11-09 he has to discuss the whole protocol and architecture, while the fix program was mid-flight (assessment done, architecture being drafted, implementation next); Felix presented that decision and no answer from Gustavo is recorded here (message:faca79a6-3f5e-466a-8078-8d567455e60a; message:assistant-msg-02e5812b-0ad6-409e-b044-203d252e9d2f).
- [ ] Gustavo is personally improving the captains' dispatching layer and engaging Ada directly on the Navigator findings from 2026-11-05 (memory/2026-11-05.md#L749).
