# Study Notes - 2026-10-21 - Complete French Monsieur Madame book collection

<!-- studying-run-start: 2026-10-22T01:05:11Z -->

Note: this goal is an **outcome** goal (buy a French book collection for Leo), not a learning goal. The teach/novice scaffolding on the assignment is scheduler metadata, not a lesson plan, so this note is a research note, not a learning-science artifact. The required study-plan outputs are therefore recorded as facts about state, not as teaching tasks.

## Snapshot

Goal: buy the complete French-language Monsieur Madame series (Roger Hargreaves / Hachette Jeunesse) for Leo, cheapest delivered wins; keep a running catalog of owned vs. needed; hunt lots and singles with overlap-aware optimization; resell duplicates.

Current state: **PAUSED** — unchanged since 2026-10-19. The 41-book eBay lot (item 227567468946, wife's purchase, C$161.88 ≈ $115 delivered, est. delivery Nov 2–4) is still in transit. The wife's decision to wait until the physical books are verified against the listing before any next buys stands; no main-chat activity on the books today (2026-10-21).

## Numbers (carried from the 2026-10-20 study; re-checked against `user_goal.get`, unchanged)

- Universe: 104 numbered titles (54 Monsieur + 50 Madame); realistic target = 100 in-print (excludes Monsieur Poirot + Madame Marple due 2026-07, and out-of-print Madame Moi-je + Madame Collet-monté).
- Lot extracted 2026-10-19: 24 unique numbered titles (lucky pull of out-of-print Madame Moi-je), 15 themed storybooks, 2 in-lot duplicates → resale pile.
- Net: **23 in-print owned, 77 in-print needed**. Goal timeline shows all 5 updates from 2026-10-19, none since; `current_state` reads "Hunt paused until the 41-book lot arrives Nov 2–4; next buys decided after seeing the books."
- Briefings for this goal: none (briefs/ directory is empty).

## Optimizer state (machine truth, preserved for the resume pass)

- `hidden_files/titles.json` (universe, 24 owned as normalized strings, 15 extras, resale pile, 8 candidates from the 2026-10-19 sweep).
- `hidden_files/setcover.py` (exact brute force ≤24 candidates, greedy beyond); scoring = delivered price − resale credit per duplicate + one-time hassle cost; duplicates accumulate into one resale lot per Gustavo's 2026-10-19 decision.
- Human catalog `files/collection-catalog.md` still shows every numbered title as ⬜ needed — the owned-row re-sync never happened. `titles.json` remains the source of truth. Next study touching the catalog should re-mark the 23 owned rows.

Best verdict before the pause (delivered in main chat 2026-10-19): Hachette Jeunesse Madame 10pc set (eBay 366741460737, $64.39 US, 8 new titles); best pair added the Toulouse 8-lot (eBay 326828694771, ~$109 effective for 13 new, France import fees unknown). 52-book lot rejected (mostly themed). Note: candidate prices are 2026-10-19 data — stale by resume time; the optimizer must re-sweep on resume, not re-use these.

## Plan-outputs as state facts

- **Prerequisite check:** met. Catalog, optimizer, and resale-lot scoring are in place; the blocker is physical (lot delivery), not informational.
- **Retrieval / worked example / practice / rubric / transfer / confidence:** not applicable to an outcome goal — the "skill" is already demonstrated (the 2026-10-19 sweep and optimizer verdict worked end-to-end in main chat).
- **Next review:** the material event is lot delivery est. Nov 2–4. Until then there is nothing to study.

## Decisions to preserve

1. Do not run lot sweeps during the pause — it contradicts the explicit 2026-10-19 decision and the data would be stale by resume time anyway.
2. Resume logic (on or after Nov 2–4 delivery): verify physical books vs. listing extraction, update `titles.json` owned → actual, re-run the optimizer against fresh candidates, then re-engage the Faifo expert agent as planned executor (Felix coordinates, keeps catalog/optimizer current, explains the why). Handoff materials already on disk.
3. Singles only worth it at ~$4 or under filling a gap (2026-10-19 judgment); individual resale of ~$5 titles not worth listing effort.
4. The 2026-10-19 main-chat offer to "nudge around Nov 5 to resume" got no answer from the user — do not assume consent for a nudge.

## What's next (for a later study, not this one)

- On delivery: physical verification pass; reconcile the two in-lot duplicates (spare Madame Dodue dance edition, spare Monsieur Chatouille "Histoire magique" vintage edition) into the resale pile.
- Re-sync `files/collection-catalog.md` owned rows (wart carried from 2026-10-19).
- Fresh market sweep + optimizer re-run at resume; confirm wife's eBay account usage rule for any next purchase (only Gustavo's login is in the Secure Vault).

## Already Covered in Main Chat

- User asked for a catalog of bought/needed titles plus continued hunting ("may be a full blown knapsack problem"), and named the overlap/resale complication — main agent created this goal and built both.
- Main agent reported the lot inventory: 24 numbered titles (incl. out-of-print Madame Moi-je), 15 themed books, 2 dupes; 77 in-print titles to go.
- User decided duplicates get resold as one accumulated resale lot; main agent updated the scoring model accordingly.
- Main agent delivered the optimizer verdict: 10-book Madame US set ($64.39, best next buy) + Toulouse 8-lot pair (~$109 effective); 52-book lot rejected as mostly themed.
- User said a Faifo expert agent will own hunt execution while Felix coordinates and explains the why; main agent recorded that split.
- User reported the wife's decision to wait until the books arrive (est. Nov 2–4) before deciding next steps; main agent agreed and paused the hunt.
- Today (2026-10-21): no main-chat turns about the books — conversation was myQ $5 drop, SodaStream listing, i226 arrival, Dell Pro Max 16 Plus power research, NU survey agent, and the Home Depot ethernet-run trip.

## Research Trajectory

- *External sources viewed*: none this pass. The 2026-10-19 study already opened the foundational sources; no web search today because the hunt is paused by explicit user decision and fresh lot research would be stale by resume time (~Nov 2–4).
- *Prior trajectories reviewed*: the 2026-10-19 and 2026-10-20 study notes for this goal (read in full) — this note inherits their numbers, optimizer state, warts, and decisions.
- *Repetition search*: grep variants ("monsieur", "madame", "book lot", "knapsack", "Moi-je", "resale", "paused") over this goal's `agent_notes/` and `briefs/` returned only the two prior notes, both read in full; `briefs/` is empty (no Letters ever sent for this goal).
- *Scaffolds and support tactics*: none consulted — category `interests`, non-learning outcome goal; no relevant scaffold.
- *Connected user data*: none needed; goal state fully captured in goal files, goal timeline, and main chat.
- *Image references checked*: none.
- *User context and memory*: MEMORY.md Monsieur Madame commitments (goal id, lot details, pause, ops handoff, resale-lot decision) — matches the goal timeline; `user_goal.get` timeline (5 updates, all 2026-10-19, unchanged today); today's conversation via `muse.context_fetch` (63 handles in window) — nothing about the books.
- *Searches skipped or unavailable*: web lot sweep skipped deliberately (pause in effect; data would be stale); eBay seller-account question deferred to resume.
