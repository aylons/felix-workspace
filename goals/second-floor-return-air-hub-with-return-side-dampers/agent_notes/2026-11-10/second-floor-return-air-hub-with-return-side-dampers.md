# Study Notes - 2026-11-10 - Second-floor return-air hub with return-side dampers
<!-- studying-run-start: 2026-11-10T22:36:57Z -->

Goal: `goal_1068409c398e` — exploratory, created 2026-11-10 13:53 UTC. Current state (from `user_goal.get`): "Concept captured from Gustavo's duct walkthrough (Nov 10); evaluation note written, no design or purchases yet." No prior briefings, no prior agent notes, and the briefs/ directory is empty — this is the first study pass, and almost everything substantive about this goal was established in main chat earlier today.

## Already Covered in Main Chat

- Gustavo's duct walkthrough on 2026-11-10: plenum split — a duct he believes is 4-inch, maybe 6-inch, to the core of the second floor; a duct straight down to a single basement ceiling vent, with the house's only damper (manual, very accessible, closed in summer because it dumps cold air there); a large rectangular trunk through the pantry along its north wall, exposed, with a living-room vent straight off it before the north wall.
- At the north wall the trunk splits east/west inside a concealed rectangular drywall soffit: east branch is shared (kitchen + yellow room 2F + both bathrooms), west branch serves the blue room (2F) and possibly a living-room vent near the west wall (uncertain).
- Return: exactly one, in the hall next to the pantry; no room returns or transfer grilles, so closed second-floor rooms pressurize and their supply flow chokes — Gustavo's long-held diagnosis.
- His concept: ceiling return vents per second-floor room → hub at the core of the second floor, dampers on the RETURN lines, eventual tie straight to the main return with or without the planned ERV, phased starting with a passive second-floor loop.
- Hub, new return ducts, and dampers will live in the attic above the second-floor ceiling — never inside the drywall soffit (dampers would not fit there).
- TrueZONE / $200 St John kit discussion the same day: for a zone-damper system Gustavo would ignore the control panel and automate the dampers directly; he sees no problem oversizing the dampers at that price and would design the return-hub branches around them; he wanted the listing photos before deciding; Felix messaged the seller about shipping or a meetup (reply awaited at last record); if bought, dampers stored in his Argonne office until the project starts; he intends to keep his own plenum temperature probe rather than the kit's discharge-air sensor.
- Main-chat evaluation already given: the HZ311 panel in that kit is single-stage 1H/1C and cannot run his dual-fuel system (that would need an HZ432-class panel), so the panel is resale-only in his plan; the dampers alone were valued well above the $200 kit price.

## What today's external research confirmed

Gustavo's diagnosis is the textbook one, and the standard references frame his hub as one of the accepted fixes rather than an improvisation:

- Building Science Corporation, Info-604 "Transfer Ducts and Grilles": with a central return, "the return path from the bedrooms needs to allow sufficient return flow to prevent room pressurization and prevent supply flow from being 'choked' off" — Gustavo's wording, almost verbatim — and "Bedrooms should either have a direct-ducted return or a transfer grille. Undercutting of bedroom doors rarely works."
- DOE Building America Solution Center, "Ducted Returns" (PNNL, last updated 2022-09-30): ENERGY STAR requires a rater-measured room-to-main-body pressure differential of −3 to +3 Pa (0.012 in. w.c.) with bedroom doors closed and the air handler at highest design fan speed; ±5 Pa is acceptable for rooms supplied at ≥150 cfm. It also notes inadequate return paths cause temperature differences and make equipment "work harder than necessary," and that typical 1/2–3/4-inch door undercuts alone do not allow adequate return volume.

Implication already in the goal's evaluation file (`files/return-side-damper-concept-2026-11-10.md`) and confirmed here: the cheap tests (door open vs closed airflow, differential-pressure reading) are the right gate before any design work. Nothing found today contradicts the phased plan — passive loop first, dampers/automation after.

## Refinements this study adds (preserved for the design phase, not yet put to Gustavo)

These are new specifics beyond the concept file, useful when Phase 1 is actually sized:

1. **Quantified return sizing targets (BASC / Burdick 2011, via the DOE guide).** Design return airflow velocity under 500 fpm, and grille net free area at 1.5× the return duct's cross-sectional area. At 500 fpm that makes the prospective damper stock's capacities concrete: an 8-inch round passes ~175 cfm, a 10-inch ~273 cfm, a 12-inch ~393 cfm — i.e. all of them are generous against a typical single-bedroom supply flow (<150 cfm, the ENERGY STAR threshold above). This supports Gustavo's "oversizing is no problem at this price" stance, with the caveat from the concept file intact: return dampers should be trimmed, never slammed shut, or the room's pressurization problem is recreated.
2. **Bathrooms and kitchen are the exception.** The DOE guide: return air must have a clear path from every room with a supply outlet "with the exception of bathrooms or kitchens due to the potential for spreading odors." So even though the east supply branch is shared with both bathrooms, the return hub should serve the bedrooms (yellow, blue, and any other closed-door 2F rooms) — not returns in the bathrooms. This also reinforces that return-side control cannot split the shared east branch, a limit the concept file already recorded.
3. **Attic placement carries an insulation obligation.** The hub and return ducts will sit in the attic above the second-floor ceiling (Gustavo's confirmed placement). The DOE retrofit guidance for ducts in an unconditioned/vented attic: insulate to or above code, and consider burying the ducts under attic insulation or encapsulating them, to limit heat loss/gain. This is a real Phase 1 cost/effort line item that the concept file had not yet priced in, and it interacts with his ceiling-return note (ceiling returns pull the warmest air in heating season).
4. **Acoustic cross-talk has standard mitigations, in order.** A shared hub is a speech path between bedrooms (already flagged in the concept file). The references converge on: keep branch velocities low (bedroom NC-25 to NC-30 guidance puts register face velocity around 400–500 fpm, consistent with the <500 fpm return target), use flex/lined sections and elbows, and space opposing takeoffs apart rather than facing each other across the hub. Design these in from the start; they are hard to retrofit inside a finished hub.
5. **Measurement protocol is now exact, not approximate.** Per the DOE guide's "Ensuring Success" procedure: air handler on high, ALL interior doors closed, manometer tube under each door, record each room's differential against the main body, signed. Acceptance: within ±3 Pa per room (±5 Pa if that room's supply is ≥150 cfm). That turns the concept file's test #2 into a pass/fail check Gustavo can run in one heating call, and gives the passive phase a measurable before/after.

## Open questions (unchanged from the concept file, still Gustavo's to settle or measure)

- Exact size of the second-floor riser (4-inch vs 6-inch) and what the "core hub" physically is today.
- West branch: one vent (blue room only) or two (blue room + living-room west wall)?
- Route from the attic hub down to the hall/main return when the tie-in phase comes, and whether the main blower's draw suffices or the hub needs its own fan for the recirculation/ERV phase.
- TrueZONE kit outcome: seller reply was still awaited at last record; whether the kit becomes the damper stock or the radar keeps watching is undecided.
- Whether any return is wanted for a non-bedroom closed-door room on the second floor (the bathroom/kitchen exception above says no for those two categories).

## Support implications for the next agent

- Do not re-pitch the concept, the 3 Pa figure, or the door open/closed test as new findings — Gustavo originated the diagnosis and heard the evaluation today, 2026-11-10.
- The genuinely useful next moves are measurement and the kit decision, in Gustavo's timing: (a) if he runs the manometer protocol, record per-room signed values against the ±3 / ±5 Pa criteria; (b) watch for the St John seller's reply (shipping vs meetup; Argonne office storage if bought).
- Keep the dual-fuel fact attached to any panel discussion: HZ311 cannot control this house's heat-pump + gas-furnace system; only the dampers/actuators have value to him, driven directly, and his own plenum probe stays.
- Temperatures in any future summary to Gustavo in Celsius; pressures in Pa are fine as-is (he works in them).

## Research Trajectory

### External sources viewed
- Building America Solution Center (PNNL / U.S. DOE), "Ducted Returns" — https://basc.pnnl.gov/resource-guides/ducted-returns — opened in full; supplied the ±3 Pa / ±5 Pa ENERGY STAR criteria, the <500 fpm and 1.5× grille-area sizing targets, the bathroom/kitchen return exception, the attic-duct insulation/burial guidance, and the exact manometer test procedure.
- Building Science Corporation, "Info-604: Transfer Ducts and Grilles" — https://buildingscience.com/documents/information-sheets/information-sheet-transfer-grilles-and-ducts — opened in full; confirmed direct-ducted return or transfer grille as the standard bedroom fix and that door undercuts rarely suffice.
- Search results reviewed but not opened in full: Building Science Corporation RR-0005 "Transfer Grille Sizing" (https://buildingscience.com/documents/reports/rr-0005-transfer-grille-sizing/view) and the Tamarack return-air-pathway white paper (https://www.tamtech.com/wp-content/uploads/2021/06/Whitepaper-for-Return-Air-Pathways-1.pdf) — both corroborate the 3 Pa ceiling from the snippets; not relied on for any specific claim above.

### Prior trajectories reviewed
- None — `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/agent_notes/` and `.../briefs/` are both empty; repetition search (grep over both directories, filenames included, for variants "return air", "return hub", "damper", "TrueZONE", "pressur*") returned no hits because there are no prior notes or briefs for this goal.

### Scaffolds and support tactics
- Goal category is `something_else`, kind `exploratory` — an ordinary life/project goal, not a learning goal. The study task plan's teach/retrieval/practice framing was treated as scheduler metadata only, per instructions, and is not preserved as a lesson structure here.

### Connected user data
- `user_goal.get` for goal_1068409c398e: goal record, single creation update 2026-11-10T13:53:59Z, one associated file, no briefings.
- Goal workspace file read in full: `workspace/goals/second-floor-return-air-hub-with-return-side-dampers/files/return-side-damper-concept-2026-11-10.md` — the duct layout, concept, first-pass evaluation, cheap tests, and open questions that anchor this note.
- `~/workspace/objectives/goals/STUDYING.md` — confirms this goal's selection trigger (review_due) and that mastery is unestimated.

### Image references checked
- None — no images were needed; the listing photos for the TrueZONE kit were Gustavo's to view in main chat, not re-checked here.

### User context and memory
- Run handoff from earlier chunks and MEMORY.md: dual-fuel HVAC (heat pump + gas furnace backup, Nest switchover replication context), Gustavo's TrueZONE position (dampers valuable, panel ignored, attic placement, oversizing acceptable, Argonne-office storage, own plenum probe), and the ERV hunt as a separate standing plan the hub may later tie into.
- Recent main-chat fetch (`muse.context_fetch`, conversation, queries on return hub / TrueZONE / duct layout) — the window was dominated by unrelated 2026-11-09/10 threads; the return-hub material was taken from the goal file and the run handoff, which record today's walkthrough directly.

### Searches skipped or unavailable
- No product/manufacturer lookup for the ARD dampers or HZ311 was repeated — main chat already priced and judged the kit today, and re-checking it would not change this note.
- No Home Assistant / sensor data pull: there are no room-pressure measurements in existence yet to check; the measurement step is itself the open next action.
