# Study Notes - 2026-10-03 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-04T01:07:59Z -->

Second study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and is not preserved here, same as the 2026-10-02 pass. Yesterday's note (`agent_notes/2026-10-02/sff-edge-router-nic-deal-hunt.md`) holds the full hunt criteria verbatim; this note records only today's delta.

## Goal state (2026-10-03)

- Active outcome goal (`goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`), attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Watch cadence unchanged: 3-hour cron (`sff-nic-deal-watch`) over Facebook Marketplace (Chicago 60mi) + eBay web-index snapshots, read-only.
- Briefing history: still none — no Letter has ever gone out for this goal.

## What changed today

**Eight sweeps ran, all silent.** The goal's timeline carries eight updates for 2026-10-03 (09:51, 06:53 CDT equivalents through 18:53 CDT), every one reporting zero qualifying listings. Nothing met the spec at the price gates; nothing was reported to the user, per the standing radar rule ("stay silent unless something genuinely qualifies"). Gustavo wants sparse briefs, so silence today is correct behavior, not a gap.

**Coverage expanded: Mercari + OfferUp legs added.** At 2026-10-03 17:31 CDT Gustavo asked in main chat ("you should look around mercari and offer up for purchases as well, no?") and the main agent confirmed at 17:32 CDT that the thermostat, home-automation, and SFF/NIC watches now sweep Mercari and OfferUp via browser tasks with his signed-in sessions (no API/CLI exists for either), capped at once per calendar day since browser searches are slow. The SFF/NIC cron definition was updated the same day: a "MERCARI + OFFERUP LEG" section now requires the once-daily browser sweep, with a skip-if-already-logged-today check against `~/memory/YYYY-MM-DD.md`. The first daily SFF/NIC Mercari/OfferUp sweep ran at 18:27 CDT today and found nothing; the 18:51 CDT run explicitly skipped it per the once/day rule. Note: the same new leg paid off on its first run for the *home-automation* radar (Broan ONE ERV find, reported 18:46 CDT in main chat) — evidence the Mercari/OfferUp leg works, but nothing for SFF/NIC.

**Seen-list hygiene improved.** `hidden_files/sff-nic-seen.json` was repaired at 06:53 CDT (malformed entries from a prior run — stray objects outside the entries array broke JSON parsing; id/source/title fields swapped on ~30 entries). It went from 81 valid entries at repair time to 98 total as of the 18:51 CDT run, all rejected listings.

**Representative rejects today (calibration):** M920s i5-8500 in New Berlin, WI drifted $125 → $135, still over the $110 hard ceiling. NIC queries returned nothing valid all day — only noise (X520-DA2/X550 10G cards, household items). No genuine Intel i350/i226 with a low-profile bracket has surfaced locally in the whole 48-hour hunt window.

**Watched item standing unchanged.** HP EliteDesk 800 G4 SFF, i5-8500, 8GB, $100 in Chesterton, IN — still sitting at its price, still $30 over the $70 deal cutoff and only 8GB (not >$90-justified). No price drop after two days of watching. Goal timeline entries logged it each run without user-facing status, which is right: nothing changed, so there's nothing to say.

**Still-unresolved standing tension (flagged 2026-10-02, unchanged):** the goal's GOAL.md/scout-prompt.md say read-only ("never message sellers, bid, or buy"), but Gustavo's revised 2026-10-02 seller-contact rule says first-touch contact goes immediately on a good-fit listing. No qualifier has appeared yet, so nothing hinges on this today — but the conflict must be resolved before this watch ever produces a qualifier.

**Still open:** his actual home WAN speed / port-count needs (i350-T4 quad GbE vs i226-V dual 2.5G tie-break was never discussed with him); the AliExpress leg stays declined ("nevermind" 2026-10-02) — do not re-litigate unless the domestic well stays dry for a long stretch. It is dry so far (0 qualifying listings in ~48 hours), but two days is not "a long stretch."

## What to monitor / do next

- Price drop on the Chesterton EliteDesk 800 G4 (the only standing candidate); flag only if it reaches ≤$70, or if the whole box changes (16GB RAM would change the >$90 justification calculus).
- The first *qualifying* listing this watch ever finds triggers three things: (1) resolve the read-only vs. first-touch-contact conflict, (2) NIC counterfeit check (clear chipset photos preferred; flag "for Intel" no-name listings), (3) the port-count/speed tie-break question goes to Gustavo if both NIC classes qualify simultaneously.
- The once/day Mercari+OfferUp cap is working as intended; the 3h FB+eBay cadence keeps running. Watch for Gustavo asking to extend coverage again — the pattern is that he adds legs when a win lands elsewhere (today's ERV find on the HA radar is exactly that kind of trigger).

## Already Covered in Main Chat

- 2026-10-03T17:31 CDT · user: asked to add Mercari and OfferUp to the purchase-scouting coverage.
- 2026-10-03T17:32 CDT · assistant: confirmed Mercari+OfferUp sweep legs added to the thermostat, home-automation, and SFF/NIC watches (browser with his signed-in sessions, once per day max); GPU hunt left alone since the card pickup is decided.
- (18:46 CDT ERV / Hubitat / Axis Gear finds from the Mercari/OfferUp leg belong to the home-automation radar goal, not this one — no SFF/NIC content there.)
- No other SFF/NIC discussion in today's window; all sweep results were logged to the goal timeline silently per radar rules.

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. The goal's evidence base is Gustavo's own spec plus today's sweep logs and memory records; the topic needs no fresh external facts.
- *Prior trajectories reviewed:* the 2026-10-02 study note for this goal in full (`~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/2026-10-02/sff-edge-router-nic-deal-hunt.md`) — carry-forward of the hunt criteria verbatim, the 2026-10-02 sweep baseline (63 seen entries, Chesterton G4 watch item), the read-only vs. seller-contact-rule conflict, and the fleet-learnings note.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own scan artifacts were checked instead: `hidden_files/scan_20261003_2051_ThinkCentre_M920s.json` (empty `data` array, retrieved 2026-10-03T15:51:58-05:00) confirmed the 15:51 CDT sweep's null result; seen-list count derived via a bounded JSON parse of `hidden_files/sff-nic-seen.json`.
- *Image references checked:* none.
- *User context and memory:* `user_goal.get` for goal_c28838f509a8 (goal metadata, eight 2026-10-03 timeline updates, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch", briefings: none); `muse.context_fetch` conversation window 2026-10-03T01:05 → 2026-10-04T01:08 (the 17:31/17:32 CDT Mercari+OfferUp exchange; no user-facing SFF/NIC status); `muse.memory_search` on the SFF/NIC deal-hunt thread; `muse.memory_get` on `memory/2026-10-03.md` L270–300 (06:53 CDT sweep log: 10 new rejects, seen.json repair to 81 entries) and L795–825 (18:51 CDT sweep log: 98 total seen entries, M920s price drift, Mercari/OfferUp leg skipped per once/day rule, watched-item standing); the updated watch cron definition `crons/hourly/sff-nic-deal-watch__interval@3h.md` read in full (MERCARI + OFFERUP LEG section, once-per-day cap, skip check against the daily memory log).
- *Searches skipped or unavailable:* the fleet learnings exchange — `muse.learnings_search` returned `fleet_learning_consumption_disabled` (same as the 2026-10-02 pass); local evidence decided everything. No web search — nothing in today's delta needed external verification.
- *Repetition search (pre-ruling):* grep-style keyword variants (`mercari`, `offerup`, `offer-up`, `qualif`, `elite`, `watch`, `seen`) over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. `mercari`/`offerup` had zero hits anywhere — that leg is new since the prior note. `qualif`/`elite`/`watch`/`seen` hit only the 2026-10-02 note, which I read in full before ruling. `briefs/` is empty; no Letter has ever gone out for this goal.
