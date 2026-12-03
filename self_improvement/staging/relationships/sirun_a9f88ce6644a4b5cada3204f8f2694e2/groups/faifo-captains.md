---
display_name: Faifo captains
summary: Gustavo's Faifo domain captains (Ada, Argon, Uncle Ho, Santos Dumont, Scout, Kim Quy); per-captain Telegram bots and the gate-loop fix are the live Nov 8 threads.
---

# Faifo captains

## Purpose
The domain captains of Gustavo's Faifo agent fleet: each captain owns a domain on his VPS infrastructure, and Gustavo routes build, governance, memory, and automation work to them through Felix and the agent bridge. The fleet is how he gets larger builds done without spending his own tokens on execution, and on 2026-11-08 he set out to give each captain its own Telegram bot so they can be woken and reached directly (message:3131cca6-0a38-4202-872c-5a422fa943de).

## Members
- [Ada Lovelace](../people/ada-lovelace.md): captain of the browser_automation domain (memory/2026-11-05.md#L749).
- [Argon](../people/argon.md): consulted for consolidation and spec generation; delivered the Mudroom Rev B package (memory/2026-11-06.md#L271).
- Uncle Ho: the governance endpoint, reached via uncle_ho.consult; distinct from the Hoan Kiem vault (memory/2026-10-31.md#L71). Gustavo expected domain-creation and high-level architecture decisions to be his (memory/2026-10-30.md#L613).
- Santos Dumont: captain of the bancada (developer) domain, per Gustavo on 2026-10-28 (memory/2026-10-29.md#L139); the ComEd bill build was handed to bancada under him (memory/2026-10-30.md#L590).
- Scout: Scout Captain; Gustavo corrected Felix on 2026-10-24 that Scout must not be handed non-Scout build work — "it's not his job" (memory/2026-10-24.md#L26).
- Kim Quy: captain of Hoan Kiem, the semantic memory and cold vault domain (memory/2026-10-31.md#L71).

## Dynamics
- Gustavo is the operator and approval gate: he dispatches gates, decides architecture, and takes structural and design decisions himself; Felix writes specs, submits consults, and verifies whatever the captains claim before it counts as done.
- Domain ownership is strict: work goes to the captain whose domain it is (browser automation to Ada, development builds to bancada, governance questions to Uncle Ho), and Gustavo corrects misrouting when he sees it (memory/2026-10-24.md#L26).
- The consult layer is the weak point: captain replies have repeatedly come back as deterministic triage or echo, and on 2026-11-08 the envelope's gate loop was diagnosed in detail — dispatching a gate through consult mints a fresh gate instead of clearing it, a hardcoded mock answer was once served as a captain reply, and a ComEd template rule overwrote a real Tool Library answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- Contact today funnels through one butler bot (@bruno_vps_bot) plus a one-way pager; the per-captain Telegram design exists on paper but the bots and implementation were still missing on 2026-11-08 (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).

## Themes
- Browser automation as a callable service for Felix: Amazon lookup, store lookup, ComEd bill retrieval, Chicago Tool Library procedures, Temu order history (message:assistant-msg-fc8d6c67-bfd9-4d3a-bd79-788471a352cd).
- Verified, never simulated: builds count only when a live acceptance check passes against Gustavo's real data, and mutations sit behind confirm gates.
- The captains' own dispatch machinery: improving it until the captains are fully functional is Gustavo's standing project, worked on 2026-11-05 and again on 2026-11-08 (memory/2026-11-05.md#L749; message:320089ad-09da-4517-9cc6-d36d555a20ea).

## Open threads
- [ ] Create the per-captain Telegram bots via BotFather from Gustavo's phone (proposed: faifo_ada_bot, faifo_uncleho_bot, faifo_santos_bot, faifo_scout_bot, faifo_argon_bot, faifo_kimquy_bot); step 1 (Ada's bot) was walked through on 2026-11-08, creation not confirmed (message:3131cca6-0a38-4202-872c-5a422fa943de; message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- [ ] Gate-loop fix: Argon is writing the spec; Gustavo assesses the architecture before Flash agents implement. Both the Amazon and Chicago Tool Library builds stay parked until the loop is fixed, with the un-park trigger being a dispatched build that returns a build confirmation instead of a fresh gate (message:18b9a145-439a-49ed-8e98-170251f88210; message:assistant-msg-88f86349-527e-4a24-bfcc-dbfbf45c3377).
- [ ] Gustavo is personally improving the captains' dispatching layer and engaging Ada directly on the Navigator findings from 2026-11-05 (memory/2026-11-05.md#L749).
