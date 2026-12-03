# Study Notes - 2026-11-14 - Second-floor return-air hub with return-side dampers
<!-- studying-run-start: 2026-11-14T20:39:58Z -->

Goal: `goal_1068409c398e` — exploratory, category `something_else`, slug `second-floor-return-air-hub-with-return-side-dampers`. Current state from `user_goal.get` on 2026-11-14 is unchanged: "Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster." No briefings exist for this goal; `briefs/` is still empty. Prior study notes: 2026-11-10 (duct concept + DOE/BSC research), 2026-11-11 (Nov 17 offer sent), 2026-11-12 (Bob acknowledged without confirming, Monday reminder restored, Uber Courier priced and blocked), and 2026-11-13 (no material change, basement supply damper noted as tangential only).

This is an ordinary exploratory project goal, not a learning goal. The study task plan's teach / retrieval / practice / rubric framing is scheduler metadata only and is not preserved as a lesson structure here, same as all prior passes.

## Already Covered in Main Chat

- None found about this goal in the 2026-11-13T19:59Z to 2026-11-14T20:39Z window: no mention of the return hub, TrueZONE, Bob Wernersbach, or return dampers in the recent conversation fetched for this pass. The window was dominated by the blue-room desk-isolation work, the AMC screening on Sat Nov 14, 2026, window-track reed staging, and returns / Tool Library planning.
- Carried forward, already covered before this window: on 2026-11-12 evening Gustavo said "Drop it and just remind me on Monday" about Bob re-flags, keeping only the Monday, November 16, 2026 reminder (per `~/memory/people/bob-wernersbach.md`, updated 2026-11-13).

## What changed since the 2026-11-13 study note

Nothing material to this goal. The checks below were run precisely to establish that, rather than assuming it:

1. **Bob has still not confirmed.** `user_goal.get` current state, Bob Wernersbach's people page (updated 2026-11-13), and memory search all still end at his 2026-11-11 at 14:34 CST reply, "Ok I will let you know" (`message:assistant-msg-b45f511f-8e24-ce75-cf91-db9aad7f0661`). No newer seller message, confirmation, decline, or sale is recorded.
2. **No design work, measurements, or purchases.** The manometer protocol preserved on 2026-11-10 (air handler on high, all interior doors closed, per-room differential against about ±3 Pa, ±5 Pa for rooms supplied at ≥150 cfm) remains the gate before sizing Phase 1, and no readings exist yet. All open questions in `files/return-side-damper-concept-2026-11-10.md` remain open: second-floor riser size (4-inch vs 6-inch), what the core hub physically is today, west branch one vent or two, route from the attic hub down to the hall/main return, and whether the main blower suffices or the hub needs its own fan for a later recirculation/ERV phase.
3. **Timeline is unchanged and explicitly low-urgency.** Gustavo stated on 2026-11-11 evening that he will not be doing the return-hub project in the next couple of months and is not too concerned about the kit outcome. If bought, the dampers sit stored in his Argonne office until the project starts. Phase 1 in the concept file is a passive second-floor loop that does not depend on these dampers.
4. **Next step is still time-anchored.** Dates verified this pass with `date -d` in America/Chicago: Saturday 2026-11-14, Monday 2026-11-16, Tuesday 2026-11-17. The Monday, November 16, 2026 reminder at about 9:24 AM remains the sole surviving watcher — check Bob's thread first, report confirmed / still hanging / dead, and if still silent have a short logistics-only ping ready for Gustavo's approval ahead of Tuesday, November 17, 2026 at 4:30 PM at the Munster police station.

## Tangential items checked — do not overstate them

Two items from the Nov 13–14 main-chat window touch the house, but neither advances this goal:

- **Blue-room ceiling correction (2026-11-14).** The blue room — a second-floor room on the west supply branch — was verified at 4.49 m × 2.45 m with ceiling height ~2.4 m (band 2.3–2.45 m), not the ~2.70 m assumed in the toam floorplan/thermal model, so toam room volumes run ~11% high. This does not change the return-hub design as recorded: the hub, ducts, and dampers live in the attic above the second-floor ceiling, the span and placement are unchanged, and no sizing for this goal was ever derived from the 2.70 m volume figure. It is noted only so a future sizing pass does not inherit the old volume for the blue room.
- **ERV hunt tightening (2026-11-13/14).** Gustavo passed on the $400 Panasonic WhisperComfort 60 as a single-room unit and confirmed the ERV hunt is whole-house class only. The concept file's possible later ERV connection at the hub was always framed as a separate standing plan; the pass reinforces that any future hub tie-in would be whole-house class, but it adds no ERV selection, route, or timing for this goal.

## What has not changed

- Placement settled: hub, new return ducts, and dampers live in the attic above the second-floor ceiling, never inside the drywall soffit that hides the supply branches; attic insulation/burial of new ducts remains an unpriced Phase 1 item.
- Panel position settled: Gustavo would ignore the HZ311 panel (single-stage 1H/1C, cannot run his dual-fuel heat pump + gas furnace system) and automate the ARD dampers directly, keeping his own plenum temperature probe rather than the kit's discharge sensor. Kit contents remain HZ311 + ARD12 + ARD10 + two ARD8 + discharge sensor, $200, pickup-only.
- Bathrooms and kitchen remain excluded from new returns; the hub serves the closed-door second-floor bedrooms and cannot split the shared east supply branch (kitchen + yellow room + both bathrooms).
- Do not propose the Uber Courier route to Bob without Gustavo's explicit go: it contradicts his pickup-only, in-person stance and requires a prepayment/courier-handoff arrangement that does not exist (priced 2026-11-12 at $48.45 to Argonne, $50.61 to home, already delivered to Gustavo in main chat).

## Support implications for the next agent

- Do not re-present Bob's non-confirmation, the reminder logic, Gustavo's low-concern calibration, the courier pricing/blocker, the blue-room ceiling correction, or the ERV pass as new findings for this goal — all are either in prior notes or were delivered in main chat on other threads.
- Next action remains Monday morning, November 16, 2026: reminder fires → check Bob's thread first → report status → ping only with Gustavo's approval.
- If Bob confirms: logistics only in any seller message (no personal or schedule details), dampers stored at Gustavo's Argonne office, no change to the phased plan. If he declines or the kit sells: no urgency — comparable damper stock was already researched and given to Gustavo on 2026-11-11 (Mercari comparable $103.60 delivered, eBay ARD dampers $40–80 each), and the project is months out by Gustavo's own statement.

## Research Trajectory

### External sources viewed
- None opened today. Today's movement is the continued absence of movement on a marketplace transaction already fully recorded in the user's own record; no new external claim was needed, and no listing, courier, or building-science page was re-verified in this pass. The DOE Building America / Building Science Corporation research from the 2026-11-10 pass is carried forward without re-research.

### Prior trajectories reviewed
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-13/second-floor-return-air-hub-with-return-side-dampers.md` — read in full; carried forward its no-material-change ruling, basement-damper caution, and reminder logic.
- `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/2026-11-12/second-floor-return-air-hub-with-return-side-dampers.md` — read in full; carried forward its acknowledged-but-unconfirmed status and courier blocker.
- Repetition search run 2026-11-14 over this goal's `agent_notes/` and `briefs/` (filenames included) for variants "return air", "return hub", "TrueZONE / damper", and "Bob Wernersbach / Munster": hits were only in the 2026-11-10, 2026-11-11, 2026-11-12, and 2026-11-13 notes; `briefs/` is empty, so no prior brief has covered any topic for this goal.

### Scaffolds and support tactics
- Goal category is `something_else`, kind `exploratory` — an ordinary project goal, not a learning goal. No scaffold tactic was upgraded or applied beyond preserving the goal's own concept-file evaluation.

### Connected user data
- `user_goal.get` for goal_1068409c398e: goal record, current state unchanged ("Waiting on Bob Wernersbach to confirm the $200 TrueZONE pickup proposed for Tue Nov 17 at 4:30 PM in Munster"), one associated concept file, one associated Monday-reminder cron (`crons/runonce/bob-truezone-monday-reminder__runonce@2026-11-16T09:24:00.md`), no briefings, no suggestions.
- Goal workspace files read: `GOAL.md` and `files/return-side-damper-concept-2026-11-10.md`.
- `muse.context_fetch` (conversation category, window since 2026-11-13T19:59:40Z, queries on return-air hub / TrueZONE / Bob Wernersbach): no goal-relevant turns in the window.

### Image references checked
- None — no images were needed for this pass.

### User context and memory
- `~/memory/people/bob-wernersbach.md` — read in full (updated 2026-11-13): last word still 2026-11-11 14:34 "Ok I will let you know," Gustavo's 2026-11-12 evening instruction to drop watcher re-flags and keep only the Monday, November 16 reminder, and the Uber Courier pricing/blocker.
- `muse.memory_search` for "second floor return air hub dampers", "TrueZONE Bob Wernersbach", and "house duct layout return hub attic": hits in MEMORY.md and `memory/2026-11-10.md#L628`, `#L655` (attic placement, never the soffit) and `memory/2026-11-11.md#L4`, `#L90` (Bob's availability and the Nov 17 proposal) — all already in prior notes.
- Standing context in this run for the tangential items: blue room verified 2026-11-14 at 4.49 × 2.45 m, ceiling ~2.4 m not 2.70 m; ERV hunt whole-house only after the WhisperComfort pass on 2026-11-14.
- `~/workspace/objectives/goals/STUDYING.md` signal for this goal: in_study, novice band, mastery unestimated, next review 2026-11-14.

### Searches skipped or unavailable
- No fresh Mercari/eBay damper check: recurrence figures were already researched and delivered to Gustavo on 2026-11-11, and the project timeline (months out, per Gustavo) makes re-checking non-material.
- No Uber Courier live re-price: Gustavo's 2026-11-12 prices are in his own record and the route is blocked on handoff regardless of a small price move.
- No Home Assistant or sensor pull: no room-pressure measurements exist yet; measurement remains the Gustavo-timed next substantive step.
