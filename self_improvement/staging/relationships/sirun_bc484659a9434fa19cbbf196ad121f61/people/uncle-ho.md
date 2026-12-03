---
display_name: Uncle Ho
summary: "Faifo's governance captain; on Nov 23 gift-card tracking was added to the finance-domain scope for the brief still owed a resend to him, and a print/scan domain question was set to route through him."
---

# Uncle Ho

## Facts
- The governance endpoint in Faifo, reached via uncle_ho.consult; a separate endpoint from hoankiem, the memory domain ("Hoan Kiem Semantic Memory & Cold Vault", Captain Kim Quy) — Gustavo corrected that conflation on 2026-10-31 (memory/2026-10-31.md#L71).
- His role in practice: he evaluates domain-creation and architecture proposals, detects capability gaps, and escalates decisions that exceed his authority to Gustavo as operator via Telegram tickets (memory/2026-10-23.md#L471; memory/2026-11-04.md#L432).
- His Telegram bot is Uncle Ho (Faifo), username faifo_uncleho_bot, from the per-captain roster listed on 2026-11-09 (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- Last spoke: 2026-11-09, when Gustavo reported his Telegram bot was also done (message:1d5c53ae-e95f-4932-98c3-51c0348ec97d).
- Telegram handling (2026-11-22, Gustavo): "I will on Telegram when it asks me but if it needs only information from you you can send it that" (message:17964ee4-bc1c-46ac-adc8-9240ef70e863) — Gustavo answers Uncle Ho's Telegram escalation himself; Felix may send information-only material.
- 2026-11-23: Gustavo said gift cards need to be kept track of as part of the finance domain (message:bdf155cf-6621-4ae7-a6a8-516e37e3b9f1); Felix reported the gift-card scope goes in when the finance-domain brief is resent to Uncle Ho, which still owed a resend after the 504 (message:assistant-msg-9c974af1-0950-431b-8d3c-741a372cabd8).

## History
- 2026-10-23: Uncle Ho ruled the Tasker-developer-domain proposal reasonable, detected the capability gap (no local Tasker-XML linting/test harness for external agents; routing to Scout violates domain boundaries), and escalated to Gustavo on Telegram (operator ticket req_62fbac266a4c) (memory/2026-10-23.md#L471).
- 2026-10-30/31: Gustavo expected the decision and high-level architecture for the new browser-automation domain to be Uncle Ho's, and said Ho might need adapting for that work (memory/2026-10-30.md#L613). The brief first went to hoankiem by mistake; resent to uncle_ho as req_776236538285 (memory/2026-10-31.md#L71).
- 2026-10-31: Uncle Ho judged the browser-automation domain proposal sound but domain creation exceeded his authority, so he escalated to Gustavo via two Telegram tickets (req_14942facbaa8, req_973a157b0ebf); both tickets were polluted by his recasting the browser query as a Tasker proposal, and Felix warned Gustavo not to approve either as-is (memory/2026-11-01.md#L630).
- 2026-11-04: Asked via uncle_ho.consult (req_2131cbf98bb0) to evaluate standing up a Spark captain/domain, Uncle Ho deemed it reasonable — the spark endpoint was ONLINE but had zero procedures and no captain — and escalated to Gustavo (ticket req_56572e936603), proposing a Spark captain and spark.captain_consult, a JSON bridge contract, and an end-to-end test verified by Felix before the hourly Accelerant cron retires (memory/2026-11-04.md#L424; memory/2026-11-04.md#L432).
- 2026-11-09: Gustavo created his Telegram bot and reported "Uncle Ho is also done" (message:1d5c53ae-e95f-4932-98c3-51c0348ec97d); Felix counted Ada and Uncle Ho as the two bots standing, with Santos-Dumont, Scout, Argon, and Kim Quy remaining (message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- 2026-11-20: Gustavo directed creation of a new Faifo finance domain with its own captain, hackers and internal documentation (message:d1c5d5fe-5146-4832-858a-67d5af523946); Felix noted the creation brief goes through Uncle Ho / governance once Gustavo's spec is set (message:assistant-msg-54c960a1-a864-4f92-bf34-ec1219b5b9e1; MEMORY.md update 2026-11-20).
- 2026-11-22: Gustavo decided the finance domain's bank-feed pipe — build modular around Teller first, starting with Capital One, with SimpleFIN as the fallback module and Plaid out (message:e82642f1-2ce2-4f56-81ef-845a12ea3347; MEMORY.md update 2026-11-22). Felix reported the finance brief was written on that basis but hit a 504 on the way to Uncle Ho and had not been resent yet (message:assistant-msg-28ac1b5c-52b5-40f9-a0d4-5b336d1fbe1a).
- 2026-11-23: Gustavo added gift-card tracking to the finance domain's scope (see Facts), to be included when the brief is resent to Uncle Ho.
- 2026-11-23: Gustavo said document printing should be a Faifo domain, or part of another one, maybe the one that will incorporate toam (message:a30dfb70-11d6-4674-8a34-9935fd632984). Felix reported that Faifo's existing `printer` domain covers only the 58 mm thermal label printer, that document print/scan is currently homeless in Faifo, and that this is a domain-creation call that routes through Uncle Ho — to be brought as a one-line question in that night's debrief, not guessed into existence (message:assistant-msg-1f5d3c2d-c5b9-4d29-896f-ad16a5d41c13).

## The relationship
- The user has named no personal relationship with Uncle Ho, so none is stated.
- What the interaction shows: Gustavo routes governance questions to Uncle Ho through Felix; Uncle Ho advises and escalates, and Gustavo remains the operator approval gate — he is, in Felix's words in the group record, the approval gate on Uncle Ho's side. Consult replies attributed to him have needed checking: his browser-domain escalation conflated the proposal with a Tasker one.

## In common
- Faifo governance: domain creation, captaincy and architecture proposals, and the operator-escalation path to Gustavo.

## Open threads
- [ ] Answer-and-act acceptance, as for every captain: on 2026-11-09 Gustavo directed that Ada — and every captain — must answer and act on Felix's requests, with live verification rather than a status string counting as success (message:d88032b8-2804-4152-ad95-e4dc1b60be35; message:assistant-msg-1aa9600a-4d9d-441e-8e2d-fd4a538eb527).
- [ ] Telegram bot wiring: his bot was created 2026-11-09; wiring the BotFather tokens into the VPS comes after the per-captain bot module exists to receive them (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Spark captain/domain proposal: escalated to Gustavo on 2026-11-04 (ticket req_56572e936603); no approval or rejection is recorded in the evidence read for this page (memory/2026-11-04.md#L432).
- [ ] Finance domain creation brief (2026-11-20; updated 2026-11-22): a new finance domain is to be created (Gustavo, message:d1c5d5fe-5146-4832-858a-67d5af523946). The bank-feed decision is now made — modular, Teller first starting with Capital One, SimpleFIN as fallback, Plaid out (message:e82642f1-2ce2-4f56-81ef-845a12ea3347) — and the brief is written, but its delivery to Uncle Ho hit a 504 on 2026-11-22 and it had not been resent as of that report (message:assistant-msg-28ac1b5c-52b5-40f9-a0d4-5b336d1fbe1a). Gustavo answers any Telegram escalation himself; Felix may send information-only material (message:17964ee4-bc1c-46ac-adc8-9240ef70e863). UPDATED 2026-11-23: gift-card tracking was added to the domain's scope (message:bdf155cf-6621-4ae7-a6a8-516e37e3b9f1) and is to be included in the resend; a gift-card register was started in the meantime (message:assistant-msg-9c974af1-0950-431b-8d3c-741a372cabd8).
- [ ] Document print/scan domain placement (2026-11-23): Gustavo raised that printing should be a Faifo domain or part of another one, possibly the one that will incorporate toam (message:a30dfb70-11d6-4674-8a34-9935fd632984); the question routes through Uncle Ho / governance and was to be brought in that night's debrief — no decision recorded (message:assistant-msg-1f5d3c2d-c5b9-4d29-896f-ad16a5d41c13).

## Strengthening
