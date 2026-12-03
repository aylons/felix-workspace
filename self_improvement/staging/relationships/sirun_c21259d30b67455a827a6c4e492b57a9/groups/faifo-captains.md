---
display_name: "Faifo captains"
summary: "Gustavo's Faifo domain captains; capability_title stopgap deployed and accepted Nov 10–11, first gate dispatched cleanly, and Gustavo called for a full re-architecture."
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
- Domain ownership is strict: work goes to the captain whose domain it is, and Gustavo corrects misrouting when he sees it (memory/2026-10-24.md#L26).
- The consult layer was the weak point: on 2026-11-08 the gate loop was diagnosed — dispatching a gate through consult minted a fresh gate, a hardcoded mock was once served as a captain reply, and a ComEd template rule overwrote a real Tool Library answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- Flash's assessment on 2026-11-09 traced that to one shared layer serving Ada, bancada, and Scout (Uncle Ho partially), while Argon shares none of it. Templates are hardcoded branches running before the real LLM answer, and every gate expired unclaimed, with a TTL bug killing gates at 30 minutes instead of 24 hours (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1).
- Argon's review on 2026-11-09 added three causes: prompt contamination, the cascade trap (8k TPM route vs ~11k-token prompts guaranteeing 429s misread as offline), and envelope shape drift with verdict synthesis. Gustavo ruled template branches may fire only on an out-of-band signal, never on request content, and directed using Argon to improve the other captains (memory/2026-11-09.md#L850).
- Contact funnels through one butler bot (@bruno_vps_bot) plus a one-way pager; per-captain bots began 2026-11-09: Ada's first, then Uncle Ho's, with the other four remaining (message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- Acceptance is explicit: on 2026-11-09 Gustavo directed "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35) — verified live, never by a status string.
- 2026-11-10/11: a new shared-layer bug surfaced — capability_title treated as a SQL column though it exists only inside params_json — crashing any captain's consult that mentioned a gate in prose. The two-line json_extract stopgap (commit 2f70e3f) was Felix-verified, deployed at Gustavo's direction on Nov 10, and passed Felix's live acceptance (the previously crashing payload completed). The Papa Johns gate then became the first clean gate cycle: dispatched, claimed, and a build task spawned (message:assistant-msg-eaddff79-5285-48c3-8259-bda70a42cf4f).
- 2026-11-11: Gustavo decided the whole captain system must be re-architected — "There is a clash between the classifier and the LLM. It feels like something is more structural than I realized" (message:68cbf3ef-c01a-46d6-a66a-97186abc7cb3). Felix's sketch: the LLM owns understanding; deterministic code owns only validation/persistence/state transitions on typed records; gates become first-class typed records; dispatch becomes an explicit procedure call; per-captain isolation. The stopgap proceeds separately (message:def7a0fc-b3c0-4084-a20b-18bf8564628e).

## Themes
- Browser automation as a callable service for Felix: Amazon lookup, store lookup, ComEd bill retrieval, Chicago Tool Library procedures, Temu order history (message:assistant-msg-fc8d6c67-bfd9-4d3a-bd79-788471a352cd).
- Verified, never simulated: builds count only when a live acceptance check passes against Gustavo's real data, and mutations sit behind confirm gates.
- The captains' own dispatch machinery: improving it until the captains are fully functional is Gustavo's standing project (memory/2026-11-05.md#L749).

## Open threads
- [ ] Captain-system re-architecture (2026-11-11): problem statement and target architecture to be assessed by Gustavo before anyone builds; the capability_title stopgap is live in the meantime.
- [ ] amazon_lookup build via Ada: dispatched 2026-11-10 via the kecho exit; live acceptance against ground truth pending the build landing.
- [ ] Papa Johns order-maker build: gate dispatched, build task req_f28a28c6aa7e processing (one lease-expired requeue noted); Felix's prepare-only acceptance pending.
- [ ] Create the remaining per-captain Telegram bots via BotFather: Ada's and Uncle Ho's were created 2026-11-09; Santos-Dumont, Scout, Argon, and Kim Quy remain, and token wiring follows once the per-captain bot module exists.
- [ ] Branch audit before implementation: every branch touching the captain/gate code is to be diffed against master for prior fix attempts, the coordinator reporting findings instead of merging on its own authority (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- [ ] Gustavo is personally improving the captains' dispatching layer and engaging Ada directly on the Navigator findings from 2026-11-05 (memory/2026-11-05.md#L749).
