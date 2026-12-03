# Study Notes - 2026-11-13 - Second-floor return-air hub with return-side dampers
<!-- studying-run-start: 2026-11-13T20:07:35Z -->

Goal: `goal_1068409c398e` — exploratory, category `something_else`, slug `second-floor-return-air-hub-with-return-side-dampers`. Current state from `user_goal.get` on 2026-11-13 is unchanged: "Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster." No briefings exist for this goal; `briefs/` is still empty. Prior study notes: 2026-11-10 (duct concept + DOE/BSC research), 2026-11-11 (Nov 17 offer sent), and 2026-11-12 (Bob acknowledged without confirming, Monday reminder restored, Uber Courier priced and blocked).

This is an ordinary exploratory project goal, not a learning goal. The study task plan's teach / retrieval / practice / rubric framing is scheduler metadata only and is not preserved as a lesson structure here, same as all prior passes.

## Already Covered in Main Chat

- On 2026-11-12 at 21:14 UTC, the main agent re-flagged to Gustavo: "Bob Wernersbach still hasn't confirmed" the Tue Nov 17, 4:30 PM Munster pickup — his "Ok I will let you know" was a day old with nothing since — and that the Monday reminder will check again before any nudge (`message:assistant-msg-a382a7a4-2c29-a512-f610-73b21f3c0248`).
- On 2026-11-13, in the winter-prep walk-through, Gustavo said he will reopen the basement damper for winter, but expects limited effect: the vent is in the ceiling of the main basement room, heat crawls along the ceiling back up to the first floor, and the basement/first-floor door cannot be closed for now (MEMORY.md, 2026-11-13 basement damper entry; `memory/2026-11-13.md#L258`, `#L639`).
- Nothing about the second-floor return hub itself — no design, sizing, measurement, or purchase discussion — appears in the recent main-chat window for 2026-11-12T20:26Z to 2026-11-13T20:15Z.

## What changed since the 2026-11-12 study note

Nothing material to this goal. The checks below were run precisely to establish that, rather than assuming it:

1. **Bob has still not confirmed.** `user_goal.get` current state, Bob Wernersbach's people page (updated 2026-11-13), and memory search all still end at his 2026-11-11 at 14:34 CST reply, "Ok I will let you know" (`message:assistant-msg-b45f511f-8e24-ce75-cf91-db9aad7f0661`). The only newer item is the 2026-11-12 re-flag quoted above, which Gustavo already received in main chat and which he answered on 2026-11-12 evening with "Drop it and just remind me on Monday" (per the Bob page) — watcher re-flags are dropped, the Monday, November 16, 2026 reminder at about 9:24 AM is the sole surviving watcher.
2. **No design work, measurements, or purchases.** The manometer protocol preserved on 2026-11-10 (air handler on high, all interior doors closed, per-room differential against about ±3 Pa, ±5 Pa for rooms supplied at ≥150 cfm) remains the gate before sizing Phase 1, and no readings exist yet. All open questions in `files/return-side-damper-concept-2026-11-10.md` remain open: second-floor riser size (4-inch vs 6-inch), what the core hub physically is today, west branch one vent or two, route from the attic hub down to the hall/main return, and whether the main blower suffices or the hub needs its own fan for a later recirculation/ERV phase.
3. **Timeline is unchanged and explicitly low-urgency.** Gustavo stated on 2026-11-11 evening that he will not be doing the return-hub project in the next couple of months and is not too concerned about the kit outcome. If bought, the dampers sit stored in his Argonne office until the project starts. Phase 1 in the concept file is a passive second-floor loop that does not depend on these dampers.

## Tangential winter context — noted, not overstated

The 2026-11-13 basement-damper item is about the house's only existing damper, and it is a **supply** damper (the basement drop off the plenum serving a single ceiling vent in the main basement room), not a return-hub damper. It does not advance, size, or test the second-floor return design. Two limited connections are worth carrying, no more:

- It is a live illustration of the same transfer-path logic that motivates this goal: with the basement/first-floor door unable to be closed, air has an open path back, and Gustavo's own read is that the reopened damper's effect will be limited because ceiling-delivered heat crawls back up to the first floor. That is his observation about the basement, not a measurement of any second-floor room.
- Winter is now the operating season in which door-closed pressurization on the second floor would actually be felt, which makes the still-unrun door open-vs-closed / manometer test seasonally relevant *when Gustavo chooses to time it* — it does not create a deadline, and his stated timeline (project months out) governs.

Separately, Gustavo's 2026-11-13 HVAC measurement rule — how deep into the cold the heat pump actually drives the house is a measured quantity in Home Assistant, not the Nest's configured -10°C switchover — would apply to any future heating-call measurement session for this goal: quote -10°C only as the old thermostat's setting, and treat actual blower/heating behaviour during a test as an HA-history question. No such session has been run.

## What has not changed

- Placement settled: hub, new return ducts, and dampers live in the attic above the second-floor ceiling, never inside the drywall soffit that hides the supply branches; attic insulation/burial of new ducts remains an unpriced Phase 1 item.
- Panel position settled: Gustavo would ignore the HZ311 panel (single-stage 1H/1C, cannot run his dual-fuel heat pump + gas furnace system) and automate the ARD dampers directly, keeping his own plenum temperature probe rather than the kit's discharge sensor. Kit contents remain HZ311 + ARD12 + ARD10 + two ARD8 + discharge sensor, $200, pickup-only.
- Bathrooms and kitchen remain excluded from new returns; the hub serves the closed-door second-floor bedrooms and cannot split the shared east supply branch (kitchen + yellow room + both bathrooms).
- Dates verified for this pass: Monday is 2026-11-16 and Tuesday is 2026-11-17 (checked with `date -d`), matching the reminder and the proposed 4:30 PM Munster police station meet.

## Support implications for the next agent

- Do not re-present Bob's non-confirmation, the re-flag, the reminder logic, Gustavo's low-concern calibration, or the courier pricing/blocker as new — Gustavo lived all of it in main chat on 2026-11-11 and 2026-11-12, and the 2026-11-12 study note already preserved it.
- Next action is time-anchored, not research-anchored: Monday morning, November 16, 2026 reminder → check Bob's thread first → report confirmed / still hanging / dead → if still silent, have a short logistics-only ping ready for Gustavo's approval ahead of Tuesday, November 17, 4:30 PM.
- If Bob confirms: follow-through is logistics only in any seller message (no personal or schedule details), dampers stored at Gustavo's Argonne office, no change to the phased plan. If he declines or the kit sells: no urgency — comparable damper stock was already researched and given to Gustavo on 2026-11-11 (Mercari comparable $103.60 delivered, eBay ARD dampers $40–80 each), and the project is months out by Gustavo's own statement.
- Do not propose the Uber Courier route to Bob without Gustavo's explicit go: it contradicts his pickup-only, in-person stance and requires a prepayment/courier-handoff arrangement that does not exist.
- Do not conflate the basement supply damper's winter reopening with progress on this goal in any future summary.

## Research Trajectory

### External sources viewed
- None opened today. Today's movement is the absence of movement on a marketplace transaction already fully recorded in the user's own record, plus a winter-prep item in main chat; no new external claim was needed, and no listing, courier, or building-science page was re-verified in this pass. The DOE Building America / Building Science Corporation research from the 2026-11-10 pass is carried forward without re-research.

### Prior trajectories reviewed
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-12/second-floor-return-air-hub-with-return-side-dampers.md` — read in full; carried forward its acknowledged-but-unconfirmed status, reminder logic, and courier blocker.
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-11/second-floor-return-air-hub-with-return-side-dampers.md` and `.../2026-11-10/second-floor-return-air-hub-with-return-side-dampers.md` — surfaced via the repetition search below; their sent-offer status, sizing targets, and measurement protocol are carried forward.
- Repetition search run 2026-11-13 over this goal's `agent_notes/` and `briefs/` (filenames included) for variants "return air", "return hub", "TrueZONE / damper", "Bob Wernersbach / Munster", and "Uber Courier": hits were only in the 2026-11-10, 2026-11-11, and 2026-11-12 notes; `briefs/` is empty, so no prior brief has covered any topic for this goal.

### Scaffolds and support tactics
- Goal category is `something_else`, kind `exploratory` — an ordinary project goal, not a learning goal. No scaffold tactic was upgraded or applied beyond preserving the goal's own concept-file evaluation.

### Connected user data
- `user_goal.get` for goal_1068409c398e: goal record, current state unchanged ("Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster"), one associated concept file, one associated Monday-reminder cron (`crons/runonce/bob-truezone-monday-reminder__runonce@2026-11-16T09:24:00.md`), no briefings, no suggestions.
- Goal workspace file read in full: `files/return-side-damper-concept-2026-11-10.md`.
- `muse.context_fetch` (conversation category, window since 2026-11-12T20:26Z, queries on return-air hub / TrueZONE / Bob Wernersbach): the only goal-relevant hit in the window is the 2026-11-12 Bob re-flag (`assistant-msg-a382a7a4-2c29-a512-f610-73b21f3c0248`); the rest of the window is benefits, winter prep, humidifier, and marketplace work on other goals, as summarised in the run handoff.

### Image references checked
- None — no images were needed for this pass.

### User context and memory
- `~/memory/people/bob-wernersbach.md` — read in full (updated 2026-11-13): last word still 2026-11-11 14:34 "Ok I will let you know," Gustavo's 2026-11-12 evening instruction to drop watcher re-flags and keep only the Monday, November 16 reminder, and the Uber Courier pricing/blocker.
- `muse.memory_search` for "return air hub second floor dampers", "TrueZONE Bob Wernersbach November 17", and "basement damper winter reopen": hits in MEMORY.md and `memory/2026-11-13.md#L258` / `#L639` (basement damper reopening, limited effect, door cannot be closed), `memory/2026-11-11.md#L698` (Bob's reply), and `memory/2026-11-10.md#L655` (attic placement, never the soffit).
- `~/workspace/objectives/goals/STUDYING.md` signal for this goal: in_study, novice band, mastery unestimated, next review 2026-11-14.

### Searches skipped or unavailable
- No fresh Mercari/eBay damper check: recurrence figures were already researched and delivered to Gustavo on 2026-11-11, and the project timeline (months out, per Gustavo) makes re-checking non-material.
- No Uber Courier live re-price: Gustavo's 2026-11-12 prices ($48.45 to Argonne, $50.61 to home) are in his own record and the route is blocked on handoff regardless of a small price move.
- No Home Assistant or sensor pull: no room-pressure measurements exist yet; measurement remains the Gustavo-timed next substantive step.
