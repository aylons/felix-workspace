# Study Notes - 2026-11-12 - Second-floor return-air hub with return-side dampers
<!-- studying-run-start: 2026-11-12T21:41:19Z -->

Goal: `goal_1068409c398e` — exploratory, category `something_else`, slug `second-floor-return-air-hub-with-return-side-dampers`. Current state from `user_goal.get` (2026-11-12): "Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster." No briefings exist for this goal; `briefs/` is still empty. Prior study notes: 2026-11-10 (first pass, duct concept + DOE/BSC research) and 2026-11-11 (sent Nov 17 offer + waiting-vs-buying market answer).

## Already Covered in Main Chat

- On 2026-11-11 at 14:34 CST, Bob Wernersbach replied "Ok I will let you know" to the Nov 17 proposal; the main agent told Gustavo on 2026-11-11 that the meet is acknowledged but not confirmed and that nothing was needed from him, with Felix watching the thread.
- On 2026-11-11, Gustavo asked for a Monday reminder about Bob; the main agent set it for Monday morning, November 16, 2026, checking the thread state first.
- On 2026-11-11 evening, Gustavo said he will not be doing the return-hub project in the next couple of months and is not too concerned about the kit; Felix cancelled the Monday reminder on that reading, and Gustavo corrected it the same evening — the reminder stays, because going on Tuesday is very cheap and worth a ping to Bob.
- On 2026-11-12, Gustavo explored Uber Courier instead of driving: Munster Police Station to Argonne priced at $48.45 and to home at $50.61; the main agent already identified the blocker in chat — a courier cannot pay Bob, Bob would have to accept prepayment and hand the kit to a stranger courier, against his pickup-only, in-person stance, and he still had not confirmed the Tuesday meet. No courier proposal to Bob was sent.

## What changed since the 2026-11-11 study note

Only transaction status, no design change — and every item below was already delivered to Gustavo in main chat, as listed above:

1. **Bob answered, without confirming.** The 2026-11-11 note (run at 20:11 UTC, before the reply surfaced in its window) recorded the Nov 17, 4:30 PM, Munster police station, $200 offer as awaiting reply. Bob's reply on 2026-11-11 at 14:34 CST — "Ok I will let you know" — moves it to acknowledged-but-unconfirmed. He is keeping it open on his end; the kit could still sell to someone else first, which was the explicit term of Gustavo's take-it-or-leave-it offer.
2. **Gustavo's own urgency calibration is now explicit, and it is low.** On 2026-11-11 evening he stated the return-hub project will not be done in the next couple of months and he is not too concerned about the kit outcome. The dampers, if bought, would sit stored in his Argonne office until the project starts — consistent with the phased plan in the concept file, where Phase 1 is a passive second-floor loop that does not depend on these dampers.
3. **The Monday, November 16 reminder survived a cancel/restore cycle and is the operative next step.** Briefly cancelled on a misreading of Gustavo's low-concern comment, then restored at his correction the same evening: "Going on tuesday is very cheap, and it is worth a ping." When it fires, Felix checks the Bob thread first and reports confirmed / still hanging / dead, with a short ping ready for Gustavo's approval if Bob is still silent. The reminder is also registered in the goal workspace as `crons/runonce/bob-truezone-monday-reminder__runonce@2026-11-16T09:24:00.md`.
4. **A courier alternative was priced on 2026-11-12 and found blocked on handoff, not price.** Uber Courier Munster Police Station → Argonne $48.45 (→ home $50.61); the kit's earlier 12–15 lb estimate fits Courier's 30 lb limit. The blocker, already explained to Gustavo: payment and handoff — a courier cannot pay Bob, and the route would require Bob to accept prepayment and hand the kit to a stranger, contrary to his stated pickup-only, in-person stance. No booking and no proposal to Bob are shown in the record.

## What has not changed

- No design work, measurements, or purchases. The manometer protocol preserved on 2026-11-10 (air handler on high, all interior doors closed, per-room differential against ±3 Pa, ±5 Pa for rooms supplied at ≥150 cfm) remains the gate before sizing Phase 1, and no readings exist yet.
- Placement settled: hub, new return ducts, and dampers in the attic above the second-floor ceiling, never inside the drywall soffit; attic insulation/burial of new ducts remains an unpriced Phase 1 item.
- Panel position settled: Gustavo would ignore the HZ311 panel (single-stage 1H/1C, cannot run his dual-fuel heat pump + gas furnace system) and automate the ARD dampers directly, keeping his own plenum temperature probe rather than the kit's discharge sensor. Kit contents remain HZ311 + ARD12 + ARD10 + two ARD8 + discharge sensor.
- Open design questions from `files/return-side-damper-concept-2026-11-10.md` all still open: second-floor riser size (4-inch vs 6-inch), what the core hub physically is today, west branch one vent or two, route from attic hub down to the hall/main return, and whether the main blower suffices or the hub needs its own fan for a later recirculation/ERV phase.
- Bathrooms and kitchen remain excluded from new returns; the hub serves the closed-door second-floor bedrooms and cannot split the shared east supply branch.

## Support implications for the next agent

- Do not re-present Bob's reply, the reminder logic, Gustavo's low-concern calibration, or the courier pricing/blocker as new — Gustavo lived all of it in main chat on 2026-11-11 and 2026-11-12.
- Next action is time-anchored, not research-anchored: Monday morning, November 16, 2026 reminder → check Bob's thread → if still silent, have a short logistics-only ping ready for Gustavo's approval ahead of the Tuesday, November 17, 4:30 PM Munster proposal.
- If Bob confirms: follow-through is logistics only in any seller message (no personal/schedule details), dampers stored at Gustavo's Argonne office, no change to the phased plan. If he declines or the kit sells: no urgency — comparable damper stock is a standing market (Mercari comparable $103.60 delivered and eBay ARD dampers $40–80 each, already given to Gustavo on 2026-11-11), and the project is months out by Gustavo's own statement.
- Do not propose the courier route to Bob without Gustavo's explicit go: it contradicts Bob's pickup-only stance and requires a prepayment arrangement that does not exist.

## Research Trajectory

### External sources viewed
- None opened today. Today's movement is a marketplace transaction and a courier price check recorded in the user's own record and already delivered in main chat; no new external claim was needed, and no listing or courier page was re-verified in this pass.

### Prior trajectories reviewed
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-11/second-floor-return-air-hub-with-return-side-dampers.md` — read in full; carried forward its sent-offer status, kit contents, and waiting-vs-buying answer.
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-10/second-floor-return-air-hub-with-return-side-dampers.md` — read in full; its DOE Building America "Ducted Returns" and Building Science Corporation Info-604 research, sizing targets, and measurement protocol are carried forward without re-research.
- Repetition search run 2026-11-12 over this goal's `agent_notes/` and `briefs/` (filenames included) for variants "return air", "return hub", "TrueZONE / damper", "Bob Wernersbach / Munster", and "Uber Courier": hits were only in the 2026-11-10 and 2026-11-11 notes; `briefs/` is empty, so no prior brief has covered any topic for this goal.

### Scaffolds and support tactics
- Goal category is `something_else`, kind `exploratory` — an ordinary project goal, not a learning goal. The study task plan's teach/retrieval/practice/rubric framing was treated as scheduler metadata only and is not preserved as a lesson structure here, same as both prior passes.

### Connected user data
- `user_goal.get` for goal_1068409c398e: goal record, current state now reads "Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster," one associated concept file, one associated Monday-reminder cron, no briefings, no suggestions.
- Goal workspace files read in full: `GOAL.md` and `files/return-side-damper-concept-2026-11-10.md`.
- `muse.context_fetch` (conversation category, window since 2026-11-11T19:59Z): Bob's reply notification (2026-11-11, assistant-msg-b45f511f), Gustavo's "Remind me in Monday" request and the set confirmation; the rest of the window is unrelated goals.

### Image references checked
- None — no images were needed for this pass.

### User context and memory
- `~/memory/people/bob-wernersbach.md` — read in full (updated 2026-11-12): Bob's 2026-11-11 14:34 "Ok I will let you know," Gustavo's 2026-11-11 evening low-concern statement and reminder correction (messages 0ba26742 and e7f105d6), and the 2026-11-12 Uber Courier pricing ($48.45 to Argonne, $50.61 to home) with the payment/handoff blocker.
- MEMORY.md entries on house duct layout, TrueZONE/return-hub placement and Argonne-office storage, and Gustavo's 2026-11-11 correction that the Monday, November 16 reminder stays.
- Run handoff from chunks 1–4: confirms Bob still unconfirmed on 2026-11-12 and the $48.45 courier alternative blocked by Bob's pickup-only, in-person stance.
- `~/workspace/objectives/goals/STUDYING.md` signal for this goal: in_study, next review 2026-11-13, mastery unestimated.

### Searches skipped or unavailable
- No fresh Mercari/eBay damper check: recurrence figures were already researched and delivered to Gustavo on 2026-11-11, and the project timeline (months out, per Gustavo) makes re-checking non-material.
- No Uber Courier live re-price: Gustavo's 2026-11-12 prices are in his own record and the route is blocked on handoff regardless of a small price move.
- No Home Assistant or sensor pull: no room-pressure measurements exist yet; measurement remains the Gustavo-timed next substantive step.
