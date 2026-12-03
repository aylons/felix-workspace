---
display_name: "Uncle Ho"
summary: "Faifo's governance captain, reached via uncle_ho.consult; he evaluates domain proposals — on Nov 21 the finance-domain brief choice was left open, with Felix recommending SimpleFIN as standing feed, Teller as sandbox, and Plaid dropped."
---

# Uncle Ho

## Facts
- The governance endpoint in Faifo, reached via uncle_ho.consult; a separate endpoint from hoankiem, the memory domain ("Hoan Kiem Semantic Memory & Cold Vault", Captain Kim Quy) — Gustavo corrected that conflation on 2026-10-31 (memory/2026-10-31.md#L71).
- His role in practice: he evaluates domain-creation and architecture proposals, detects capability gaps, and escalates decisions that exceed his authority to Gustavo as operator via Telegram tickets (memory/2026-10-23.md#L471; memory/2026-11-04.md#L432).
- His Telegram bot is Uncle Ho (Faifo), username faifo_uncleho_bot, from the per-captain roster listed on 2026-11-09 (message:assistant-msg-858327ce-bd5d-4761-b222-0440b53fcdac).
- Last spoke: 2026-11-09, when Gustavo reported his Telegram bot was also done (message:1d5c53ae-e95f-4932-98c3-51c0348ec97d).

## History
- 2026-10-23: Uncle Ho ruled the Tasker-developer-domain proposal reasonable, detected the capability gap (no local Tasker-XML linting/test harness for external agents; routing to Scout violates domain boundaries), and escalated to Gustavo on Telegram (operator ticket req_62fbac266a4c) (memory/2026-10-23.md#L471).
- 2026-10-30/31: Gustavo expected the decision and high-level architecture for the new browser-automation domain to be Uncle Ho's, and said Ho might need adapting for that work (memory/2026-10-30.md#L613). The brief first went to hoankiem by mistake; resent to uncle_ho as req_776236538285 (memory/2026-10-31.md#L71).
- 2026-10-31: Uncle Ho judged the browser-automation domain proposal sound but domain creation exceeded his authority, so he escalated to Gustavo via two Telegram tickets (req_14942facbaa8, req_973a157b0ebf); both tickets were polluted by his recasting the browser query as a Tasker proposal, and Felix warned Gustavo not to approve either as-is (memory/2026-11-01.md#L630).
- 2026-11-04: Asked via uncle_ho.consult (req_2131cbf98bb0) to evaluate standing up a Spark captain/domain, Uncle Ho deemed it reasonable — the spark endpoint was ONLINE but had zero procedures and no captain — and escalated to Gustavo (ticket req_56572e936603), proposing a Spark captain and spark.captain_consult, a JSON bridge contract, and an end-to-end test verified by Felix before the hourly Accelerant cron retires (memory/2026-11-04.md#L424; memory/2026-11-04.md#L432).
- 2026-11-09: Gustavo created his Telegram bot and reported "Uncle Ho is also done" (message:1d5c53ae-e95f-4932-98c3-51c0348ec97d); Felix counted Ada and Uncle Ho as the two bots standing, with Santos-Dumont, Scout, Argon, and Kim Quy remaining (message:assistant-msg-5f0aae8d-3a62-4091-824a-1686a3e162b0).
- 2026-11-20: Gustavo directed creation of a new Faifo finance domain with its own captain, hackers and internal documentation (message:d1c5d5fe-5146-4832-858a-67d5af523946); Felix noted the creation brief goes through Uncle Ho / governance once Gustavo's spec is set (message:assistant-msg-54c960a1-a864-4f92-bf34-ec1219b5b9e1; MEMORY.md update 2026-11-20).
- 2026-11-21: Felix presented the bank/card transaction-access cost answer for the finance domain — $0–15/yr as the right range, Plaid the expensive path — and left one choice for the finance-domain brief to Uncle Ho: spec the captain around SimpleFIN as the standing feed, Teller as the sandbox, Plaid dropped, which was Felix's recommendation; no signup or purchase was made (message:assistant-msg-8ce6f1ac-990a-e139-20ca-e576b043bee3).

## The relationship
- The user has named no personal relationship with Uncle Ho, so none is stated.
- What the interaction shows: Gustavo routes governance questions to Uncle Ho through Felix; Uncle Ho advises and escalates, and Gustavo remains the operator approval gate — he is, in Felix's words in the group record, the approval gate on Uncle Ho's side. Consult replies attributed to him have needed checking: his browser-domain escalation conflated the proposal with a Tasker one.

## In common
- Faifo governance: domain creation, captaincy and architecture proposals, and the operator-escalation path to Gustavo.

## Open threads
- [ ] Answer-and-act acceptance, as for every captain: on 2026-11-09 Gustavo directed that Ada — and every captain — must answer and act on Felix's requests, with live verification rather than a status string counting as success (message:d88032b8-2804-4152-ad95-e4dc1b60be35; message:assistant-msg-1aa9600a-4d9d-441e-8e2d-fd4a538eb527).
- [ ] Telegram bot wiring: his bot was created 2026-11-09; wiring the BotFather tokens into the VPS comes after the per-captain bot module exists to receive them (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- [ ] Spark captain/domain proposal: escalated to Gustavo on 2026-11-04 (ticket req_56572e936603); no approval or rejection is recorded in the evidence read for this page (memory/2026-11-04.md#L432).
- [ ] Finance domain creation brief (2026-11-20): a new finance domain is to be created (Gustavo, message:d1c5d5fe-5146-4832-858a-67d5af523946); its brief goes through Uncle Ho / governance once Gustavo's spec is set (message:assistant-msg-54c960a1-a864-4f92-bf34-ec1219b5b9e1; MEMORY.md update 2026-11-20). Updated 2026-11-21: the transaction-feed choice for the brief is still Gustavo's to make — Felix recommended SimpleFIN as standing feed, Teller as sandbox, Plaid dropped (message:assistant-msg-8ce6f1ac-990a-e139-20ca-e576b043bee3).

## Strengthening
