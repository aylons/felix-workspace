---
display_name: Junhui Luo
first_name: Junhui
last_name: Luo
summary: Seller of the $60 used Homegear 110-inch screen in Glenview; motor confirmed working 2026-10-01 (433 MHz RF, no remote included) — screen deal done, refund offer retired.
---

# Junhui Luo

## Facts
- Facebook Marketplace seller of "Homegear 110 inch 16:9 HD electric motorized projector screen," $60, used, in Glenview, pickup only.
- On 2026-09-24 Junhui replied confirming the screen is still available.
- The listing's only photo is a screenshot of the seller's Amazon order from October 2021: it confirms the model (Homegear 110" 16:9 HD, bought new for $215.99) but shows nothing of the actual screen or its condition.
- On 2026-09-24, with the user's approval ("Send it"), Felix messaged Junhui asking about the screen's condition — whether the motor runs smoothly, whether the surface is clean with no wrinkles or stains, and whether it includes the remote. Junhui replied that the screen is in good working order; it has a wired control only.
- On 2026-09-25 Junhui gave the pickup address: 2400 Chestnut Ave, Glenview, IL 60026, meeting in the lobby.
- The pickup was moved from ~6pm to 4:30pm on 2026-09-25: after Gustavo said 4:30 is ideal, Junhui asked him to confirm the time and then replied "Ok."
- Glenview is roughly a 20–30 minute drive from the user's home in Uptown (4935 N Kenmore Ave, Chicago).
- The user plans to transport the screen in a Honda Fit with his wife and baby in the car.
- The user likes this listing and has room for a screen slightly bigger than his current 100-inch one.
- The listing had been up since Saturday, September 19, 2026.
- The pickup happened on 2026-09-25: at 5:06pm, after Gustavo left, Junhui messaged, "I'll give your money back if it doesn't work. Just let me know." — a refund offer as a safety net if the motor doesn't run when Gustavo tests it at home.
- On 2026-09-27 Gustavo said the screen has no remote at all — "it doesn't look like it has IR at all."
- On 2026-10-01 Gustavo confirmed the screen's motor works (window message:a900758c-c86f-4b76-8bc1-95ff8b9acc79: "No, screen is a done deal for now. Motor works"). The screen is 433 MHz RF controlled; no RF remote was included at all — Junhui didn't know it came with one (window message:fb1cd2c2-f976-4f84-aa07-7844c2951738).
- Photos of the controller board on 2026-10-01 (window message:3a00dc39-e651-4759-8781-6b3e06b4b7f3) show a JMR RXB61 433.92 MHz superhet receiver module, an unmarked SOP-8 MCU driving relay outputs, and two tact buttons — a generic fixed-code (EV1520/PT2262) learning-controller architecture. The rolling-code theory is very likely wrong.
- On 2026-10-01 the screen deal goal was completed and the deal sweeps plus the seller-reply watch were retired — the hunt is over.
- On 2026-10-01 Gustavo clarified the mapping: the multi-channel remote is the blinds' remote (a couple of blinds set up on it; the rest driven directly by the Tuya bridge), the X096 board is the screen's wireless controller. Key realization: every learn procedure ends with "press the remote button" — his earlier button-mashing tests had no transmitter in hand, so no reaction was possible regardless of combo.
- On 2026-10-02 late afternoon Gustavo concluded the X096 almost certainly cannot learn new remotes: bridging the two pads produced no LED reaction (the LED reacted only when its own leads were shorted), so the pads are likely the factory programming header, not a learn jumper — the new-remote/learn pairing path is dead. But the 433 brute-force sweep stays live: Gustavo said "I got a sonoff controller for delivery tomorrow" (purchase source unspecified) and "I can leave running. Weeks and we start letting go," with a window sensor as the oracle (fire-and-forget: start it, walk away, get pinged). He separately said "the controller I bought is a signed curtain controller on Amazon" — garbled voice-to-text, unconfirmed, link/model pending; that any incoming controller bypasses the X096 entirely is the assistant's conditional inference ("if it's a wired curtain controller for the tubular motor, that changes everything"), not Gustavo's statement (conversation messages c7008c05-44be-40d2-9ad4-fa822345e1e0, cfe397dd-d004-48bc-a655-6febb06ee661, e9db9a7a-dbf8-467b-b6e0-68330ec54d7c, and assistant-msg-964fca01-bc5b-46c7-8646-a1177f71272b, 2026-10-02T21:35–21:39Z).

## History
- 2026-09-24: the deal-watch surfaced the $60 Glenview listing; the user expressed liking it; Junhui confirmed availability later that day. That evening the user asked about listing photos (none of the actual screen), decided on a 2026-09-25 pickup, had Felix ask Junhui about the screen's condition, then had Felix send a follow-up asking whether Friday around 6pm works, requesting the address.
- 2026-09-25: Junhui replied confirming Friday around 6pm and gave the pickup address, 2400 Chestnut Ave, Glenview, IL 60026, meeting in the lobby.
- 2026-09-25: the pickup was moved to 4:30pm — Junhui asked Gustavo to confirm the time, and after Gustavo said 4:30 is ideal, Junhui replied "Ok." Gustavo checked whether the ~8.5-foot screen housing would fit in his Honda Fit and decided on a between-the-seats plan with bungees, wife and baby aboard.
- 2026-09-25: pickup completed at 4:30pm. At 5:06pm Junhui messaged, "I'll give your money back if it doesn't work. Just let me know." — the screen is now with Gustavo, who plans to test the motor at home.
- 2026-09-27: Gustavo confirmed the screen has no remote/IR.
- 2026-10-01: Gustavo confirmed the motor works and that no RF remote was ever included; photos of the controller board decoded the architecture as a generic fixed-code 433.92 MHz learning controller. Screen deal done; the goal was closed and sweeps retired.
- 2026-10-01 evening: Gustavo corrected the plan — instead of buying a $7 remote or a Sonoff RF Bridge R2, he will use an unused channel of his existing multi-channel 433 MHz blinds remote as the code source (he has a second, unconfigured remote), pair the screen's X096 to it, then teach the same channel to the Tuya bridge via the Smart Life app — zero new hardware (conversation message:40af6848-2ec1-4f27-a6ef-44c12aa17d0b, 2026-10-02T00:59:41Z).
- 2026-10-02 late afternoon: bench testing showed the X096 almost certainly can't learn new remotes — bridging the pads produced no reaction, so the pads are likely the factory programming header, not a learn jumper; the new-remote/learn pairing path is dead. The 433 brute-force sweep stays the live fallback: Gustavo has a sonoff controller arriving tomorrow (purchase source unspecified) and said "I can leave running. Weeks and we start letting go," with a window sensor as the oracle. He also mentioned a garbled-voice-to-text "signed curtain controller on Amazon" — unconfirmed, link/model pending; the X096-bypass was only the assistant's conditional inference, not Gustavo's statement.

## The relationship
- Thin and transactional: a responsive Marketplace seller the user arranged a pickup with over one specific listing. The user has named no relationship, so none is stated. Pickup happened in person in Glenview. Junhui was responsive and offered a money-back promise if the screen didn't work — the refund offer is now retired since the motor works.

## In common
- Only the projector-screen purchase; nothing personal is known.

## Open threads
- [x] Waiting on Junhui's reply: whether Friday 2026-09-25 around 6pm works for pickup, and the address. Confirmed on 2026-09-25: 2400 Chestnut Ave, Glenview, IL 60026, lobby.
- [x] Pickup time moved to 4:30pm on Friday, 2026-09-25, confirmed by Junhui ("Ok").
- [x] Pickup on Friday, 2026-09-25 at 4:30pm, likely combined with dinner at UMI Hot Pot Sushi & Seafood Buffet in Niles with the family. Completed; the pickup happened.
- [x] Test the screen's motor at home; if it doesn't work, let Junhui know — he offered a refund. Completed 2026-10-01: motor works; refund offer retired as obsolete.
- [x] Gustavo to send photos of the motor end, switch, and labels (promised for the evening of 2026-09-27). Controller-board photos sent 2026-10-01 instead — superseded.
- [x] Controller plan (2026-10-01): pair a new 433.92 MHz EV1520 transmitter with the motor's learn controller — fork was (a) a ~$7 handheld remote, or (b) a Sonoff RF Bridge R2. Superseded 2026-10-01 evening: Gustavo's plan is to use an unused channel of his existing multi-channel 433 MHz blinds remote as the code source — pair the screen's X096 to it, then teach the same channel to the Tuya bridge via the Smart Life app. Zero new hardware.
- [x] Learn-mode pairing attempt (2026-10-02): dead — bridging the two pads produced no reaction, so the X096 almost certainly can't learn new remotes (factory-paired to its original remote only). The new-remote/learn pairing path is over; the 2026-10-01 learn-mode plan is obsolete.
- [ ] Brute-force sweep fallback (2026-10-02): sonoff controller arriving tomorrow (which model unconfirmed); window sensor as the oracle; Gustavo's words — "I can leave running. Weeks and we start letting go." Plan: fire-and-forget, start it, walk away, get pinged with the hitting code. A separately mentioned "signed curtain controller on Amazon" is garbled voice-to-text and unconfirmed — link/model pending; only if it's a wired curtain controller for the tubular motor would the X096 be bypassed entirely (the assistant's conditional inference, not Gustavo's statement).

## Strengthening
