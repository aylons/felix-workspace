---
display_name: "Faifo captains"
summary: "Gustavo's Faifo domain captains; Ada's and Uncle Ho's Telegram bots were created Nov 9, and the gate-loop fix is in implementation pending live acceptance for every captain."
---

# Faifo captains

## Purpose
The domain captains of Gustavo's Faifo agent fleet: each captain owns a domain on his VPS infrastructure, and Gustavo routes build, governance, memory, and automation work to them through Felix and the agent bridge. The fleet is how he gets larger builds done without spending his own tokens on execution, and on 2026-11-08 he set out to give each captain its own Telegram bot so they can be woken and reached directly (message:3131cca6-0a38-4202-872c-5a422fa943de).

## Members
- [Ada Lovelace](../people/ada-lovelace.md): captain of the browser_automation domain (memory/2026-11-05.md#L749).
- [Argon](../people/argon.md): consulted for consolidation and spec generation; delivered the Mudroom Rev B package (memory/2026-11-06.md#L271) and the gate-loop fix spec, reported finished 2026-11-09 (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- [Uncle Ho](../people/uncle-ho.md): the governance endpoint, reached via uncle_ho.consult; distinct from the Hoan Kiem vault (memory/2026-10-31.md#L71). Gustavo expected domain-creation and high-level architecture decisions to be his (memory/2026-10-30.md#L613).
- Santos Dumont: captain of the bancada (developer) domain, per Gustavo on 2026-10-28 (memory/2026-10-29.md#L139); the ComEd bill build was handed to bancada under him (memory/2026-10-30.md#L590).
- Scout: Scout Captain; Gustavo corrected Felix on 2026-10-24 that Scout must not be handed non-Scout build work — "it's not his job" (memory/2026-10-24.md#L26).
- Kim Quy: captain of Hoan Kiem, the semantic memory and cold vault domain (memory/2026-10-31.md#L71).

## Dynamics
- Gustavo is the operator and approval gate: he dispatches gates, decides architecture, and takes structural and design decisions himself; Felix writes specs, submits consults, and verifies whatever the captains claim before it counts as done.
- Domain ownership is strict: work goes to the captain whose domain it is (browser automation to Ada, development builds to bancada, governance questions to Uncle Ho), and Gustavo corrects misrouting when he sees it (memory/2026-10-24.md#L26).
- The consult layer is the weak point: captain replies have repeatedly come back as deterministic triage or echo, and on 2026-11-08 the envelope's gate loop was diagnosed in detail — dispatching a gate through consult mints a fresh gate instead of clearing it, a hardcoded mock answer was once served as a captain reply, and a ComEd template rule overwrote a real Tool Library answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- Contact today funnels through one butler bot (@bruno_vps_bot) plus a one-way pager; the per-captain Telegram design exists on paper but the bots and implementation were still missing on 2026-11-08 (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e). On 2026-11-09 Gustavo began creating the bots himself through BotFather, working around its cooldown: Ada's bot was done first, then Uncle Ho's, with Santos-Dumont, Scout, Argon, and Kim Quy remaining (message:bbc80c69-c0e5-486d-a130-cd8d2782655a; message:1d5c53ae-e95f-4932-98c3-51c0348ec97d; message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- Acceptance is now explicit for the whole fleet: on 2026-11-09 Gustavo directed "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35) — a consult must answer about what was asked from the real LLM path, and a dispatched gate must actually build, verified live rather than by a status string (message:assistant-msg-1aa9600a-4d9d-441e-8e2d-fd4a538eb527).

## Themes
- Browser automation as a callable service for Felix: Amazon lookup, store lookup, ComEd bill retrieval, Chicago Tool Library procedures, Temu order history (message:assistant-msg-fc8d6c67-bfd9-4d3a-bd79-788471a352cd).
- Verified, never simulated: builds count only when a live acceptance check passes against Gustavo's real data, and mutations sit behind confirm gates.
- The captains' own dispatch machinery: improving it until the captains are fully functional is Gustavo's standing project, worked on 2026-11-05 and again on 2026-11-08 (memory/2026-11-05.md#L749; message:320089ad-09da-4517-9cc6-d36d555a20ea).

## Open threads
- [ ] Create the remaining per-captain Telegram bots via BotFather from Gustavo's phone (usernames faifo_ada_bot, faifo_uncleho_bot, faifo_santos_bot, faifo_scout_bot, faifo_argon_bot, faifo_kimquy_bot): Ada's and Uncle Ho's were created 2026-11-09; Santos-Dumont, Scout, Argon, and Kim Quy remain, paced by the BotFather cooldown, and token wiring into the VPS follows once the per-captain bot module exists (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac; message:1d5c53ae-e95f-4932-98c3-51c0348ec97d; message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Gate-loop fix: Argon's spec is finished (reported 2026-11-09); Felix set its three open questions to defaults after Gustavo moved the work on — Gate 1 stays, the worker relay gets its own systemd unit, and the existing CTL gate (req_32ac20a8c354) is dispatched after the fix is live with the duplicate cancelled. Flash implementation was running 2026-11-09 on branch fix/captain-gate-loop (no restarts, no deploy); Felix then reviews, restarts the edge, and runs the live answer-and-act acceptance for Ada first, then every captain. Both the Amazon and Chicago Tool Library builds stay parked until that passes (message:50564220-236c-4bdd-89b6-a32a2cac18d7; message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3; message:assistant-msg-72e887f8-c6b6-474a-beeb-42b60a9a23ec).
- [ ] Gustavo is personally improving the captains' dispatching layer and engaging Ada directly on the Navigator findings from 2026-11-05 (memory/2026-11-05.md#L749).
