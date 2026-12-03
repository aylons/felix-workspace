---
display_name: "Brett"
first_name: "Brett"
summary: "AI phone agent Felix delegates Gustavo's business calls to; on Nov 22 a Brett call to CTA Lost & Found about Gustavo's lost bag was confirmed booked for Monday Nov 23 at 9:00 AM."
---

# Brett

## Facts
- Brett is an AI phone agent (memory/2026-11-12.md#L555); Felix places delegated calls through him using a saved male voice (memory/2026-11-11.md#L558).
- Gustavo's reason for delegated calls (2026-11-03, MEMORY.md): the value is not saving the call's minutes — it is sparing him the context switch and the hold waits.
- On 2026-10-27 Gustavo noted callers hang up on the caller when they notice it was AI, and directed trying again with another voice (memory/2026-10-27.md#L797).
- Standing callback rule (Gustavo, 2026-11-16, MEMORY.md): when an IVR offers a callback option during a hold, Brett should take the callback (to Gustavo's number) instead of sitting on hold; pressing the digit originally offered for the callback during the hold sometimes puts him on the callback list immediately even when the offer is not repeated (IVR-dependent).
- Last spoke: 2026-11-20, on the Oracle Collections call about invoice 102695796 — Brett reached analyst Chetan and connected Gustavo live to pay by phone (message:assistant-msg-749d71cf-47e2-5b8e-a2fa-25cd8c8fe72c).
- Next scheduled call: Monday 2026-11-23 at 9:00 AM, to CTA Lost & Found about Gustavo's lost bag (confirmed booked 2026-11-22, message:assistant-msg-e2c8ffdb-8f96-45d0-aac0-6c85e57f7499).

## History
- 2026-10-27: a retry call with Brett was not placed — the daily phone limit had been reached that day after five calls went through (memory/2026-10-27.md#L797).
- 2026-11-10: Brett called the Broadway Papa John's store to place a carryout order by phone; the call ended without finalization and nothing was placed (memory/2026-11-10.md#L1194).
- 2026-11-10: Brett called Amazon about the $78.89 SONOFF return and reached associate Nikki, who required the account holder personally before opening the orders; Gustavo was connected live at about 17:16 CT and Brett dropped off (memory/2026-11-10.md#L1237).
- 2026-11-11: Felix prepared a follow-up Papa John's call with Brett (demanding a full card refund plus compensation, connecting Gustavo only if the store insisted on the cardholder); Gustavo had not selected an option and the call was not placed (memory/2026-11-11.md#L558).
- 2026-11-12: all six therapist-office verification calls were placed through Brett, inquiry only — no booking, hold, or commitment on any (memory/2026-11-12.md#L555).
- 2026-11-14: Felix prepared, but did not place, a Brett call to MingHin Chinatown to book lunch for three; Gustavo deferred because the decision was to be made together with his wife (memory/2026-11-14.md#L322).
- 2026-11-16: Brett's first Cigna call passed automated verification and held about 10 minutes, then the human rep (Skye) ended the call the moment Brett disclosed he is an AI, calling him an unauthorized caller; no coverage information was obtained (memory/2026-11-16.md#L1085; memory/2026-11-16.md#L1174).
- 2026-11-16: Gustavo changed the Cigna plan to a workaround — Brett works the IVR and verification, sits in the hold queue, and connects Gustavo the moment a live representative answers, with Gustavo handling the coverage conversation himself (memory/2026-11-16.md#L1178).
- 2026-11-16 12:39 CST: on the workaround call, the IVR offered a callback at transfer ("press 1"); Brett pressed 2 (hold) — a choice that predated Gustavo's callback preference — no representative answered in about 29 minutes, and the call was stopped at 13:08 CST at Gustavo's direction (memory/2026-11-16.md#L1218).
- 2026-11-16 13:10 CST: a fresh Brett call to Cigna was placed with the callback instruction built in — take the callback when offered, otherwise hold and connect Gustavo when a live rep answers (memory/2026-11-16.md#L1152).
- 2026-11-16 13:18 CST: a parallel Brett call reached rep Freddie after about 4 minutes on hold and connected Gustavo live; there was no AI-policy termination because the human conversation was Gustavo's own (memory/2026-11-16.md#L1219). Gustavo later reported that call resolved the mammogram prepay — preventive, no payment expected (MEMORY.md).
- 2026-11-16: the callback-instructed redial verified and held about 9 minutes to rep Joanna; the callback was offered again at transfer and Brett pressed 2 anyway, against the brief, and the attempt to connect Gustavo failed because he was already on with Freddie; Joanna advised calling the main number again and Brett completed Cigna's feedback survey (memory/2026-11-16.md#L1220).
- 2026-11-18: Brett called Oracle Collections (about 15:25–15:29 CST) about the $0.02 invoice 102695796; analyst Jason confirmed the invoice but said the account holder must authorize a billing-contact change personally, so Brett connected Gustavo live and left the call (memory/2026-11-18.md#L1112). In Gustavo's live portion Jason directed him to email the collections address with the invoice number in the subject line; that email was sent on 2026-11-18 with Gustavo's approval, requesting the bill-to contact update to larryellisonisascumbag@aylons.com and confirmation the payment was applied (MEMORY.md).
- 2026-11-18: the recording Gustavo sent of Brett's connect call turned out to be Google Voice screening it — the screener asked what the call was about and Brett answered that he had reached Oracle and was about to connect Gustavo (memory/2026-11-18.md#L1114).
- 2026-11-20: at Gustavo's instruction (message:5dffd21c-6a10-4cb9-a8ef-ea138e4536c1), Brett called Oracle Collections with the full brief on invoice 102695796 and Incident 261119-003792, reached analyst Chetan, and confirmed up front that Collections could accept the two-cent card payment by phone; Brett then connected Gustavo live to give the card himself (message:assistant-msg-5610b7db-2c52-405b-9bb0-69c42c075f05; message:assistant-msg-749d71cf-47e2-5b8e-a2fa-25cd8c8fe72c).
- 2026-11-20: Gustavo paid the $0.02 by phone on the Brett-bridged call — card ending 1792, payment reference IEX_22163061 (message:92929074-aedf-4e20-9c45-9bd8127e1b2a; message:6bb8da30-9e36-47a7-9e42-3b05a09433de). On the call recording Chetan warned that a phone payment can still fail to complete before settlement (memory/2026-11-20.md, 14:58 CST entry; message:assistant-msg-e4b0f137-b942-4e24-aad4-aebfe5377d1d).
- 2026-11-20: the later console verification showed invoice 102695796 Closed, Applied $0.02, Amount Due $0.00, CC-PAID — credited to the Nov 18 payment on card 3858, not to the Nov 20 phone payment, which does not appear in OCI (MEMORY.md, updated 2026-11-20).
- 2026-11-22: an earlier attempt to schedule a Monday 9 AM CTA call had been interrupted before it confirmed, and Felix could not verify whether it went through (message:assistant-msg-99ba72ef-f785-d5dd-615d-af60ac9868d3). Gustavo then instructed: "Re-schedule the CTA Howard lost & found call for Monday 9:00 AM" (message:640168a9-e5d9-4f49-96d8-beff1167bce2), and Felix confirmed it booked this time: Brett will call CTA Lost & Found on Monday 2026-11-23 at 9:00 AM about the bag — whether it was turned in at Howard over the weekend, where and how Gustavo would claim it, and registering the loss if it has not surfaced (message:assistant-msg-e2c8ffdb-8f96-45d0-aac0-6c85e57f7499). If the interrupted first attempt did go through, Brett might call twice that morning.

## The relationship
- The user has named no personal relationship with Brett, so none is stated.
- What the interaction shows: Felix delegates routine business calls to Brett on Gustavo's behalf — working automated systems and verification, sitting through hold queues, and connecting Gustavo only when a live person must speak with him. Gustavo sets Brett's instructions directly, most recently the standing callback rule of 2026-11-16 (MEMORY.md). The 2026-11-18 and 2026-11-20 Oracle calls followed the same pattern: Brett handled the IVR and the third-party limit, then handed Gustavo in live for the part only the account holder could do.

## In common

## Open threads
- [ ] Standing callback instruction (Gustavo, 2026-11-16): on future delegated calls, Brett takes an IVR callback offer (to Gustavo's number) instead of holding, including trying the originally offered digit during a hold when the offer is not repeated (MEMORY.md).
- [ ] Cigna route (2026-11-16): a human Cigna rep ended a call once Brett was identified as an AI, so a direct AI-to-rep coverage conversation does not work there; the workaround that worked the same day was Brett handling IVR, verification, and hold, then connecting Gustavo to speak himself (memory/2026-11-16.md#L1174; memory/2026-11-16.md#L1178; memory/2026-11-16.md#L1219).
- [ ] Oracle invoice 102695796 (2026-11-18; updated 2026-11-20): console-verified Closed on 2026-11-20, credited to the Nov 18 card-3858 payment (MEMORY.md). Still open: watch for a duplicate $0.02 charge on the card ending 1792 from the Nov 20 phone payment (reference IEX_22163061) and any IEX settlement notice, since that payment does not appear in OCI; the Dec 8 verification check remains the backstop ahead of the Dec 18 cure deadline. The bill-to contact update is in progress, 5–7 business days from Nov 20 (MEMORY.md).
- [ ] CTA Lost & Found call (booked 2026-11-22): Brett to call on Monday 2026-11-23 at 9:00 AM about Gustavo's lost bag — whether it was turned in at Howard over the weekend, where and how to claim it, and registering the loss if it has not surfaced; a duplicate call that morning is possible if the earlier interrupted scheduling attempt also landed (message:assistant-msg-e2c8ffdb-8f96-45d0-aac0-6c85e57f7499; message:assistant-msg-50e25b8c-f75d-3bdc-0822-041ddb0def71)

## Strengthening
