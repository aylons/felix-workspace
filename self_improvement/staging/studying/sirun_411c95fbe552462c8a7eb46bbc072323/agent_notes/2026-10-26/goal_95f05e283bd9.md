# Study Notes - 2026-10-26 - Complete French Monsieur Madame book collection

<!-- studying-run-start: 2026-10-27T01:20:49Z -->

Note: this goal is an **outcome** goal (buy the complete French Monsieur Madame series for Leo), not a learning goal. The teach/novice scaffolding on the assignment is scheduler metadata, not a lesson plan, so this note is a research note, not a learning-science artifact. Plan outputs are recorded below as state facts, not teaching tasks.

## Snapshot

Current state: **PAUSED — unchanged since 2026-10-19.** Re-verified today against `user_goal.get` (goal_95f05e283bd9): the timeline still shows the same 5 updates, all dated 2026-10-19, the latest being `goal_update_019e5a2e6418` ("Hunt paused until the 41-book lot arrives (est. Nov 2–4)"). `current_state` still reads "Hunt paused until the 41-book lot arrives Nov 2–4; next buys decided after seeing the books."

The 41-book eBay lot (item 227567468946, bought by the wife, C$161.88 ≈ $115 delivered) remains in transit as far as any record this study could see; no shipment or delivery update has been recorded, and none would be expected yet — the estimated Nov 2–4 window is 7–9 days out from 2026-10-26.

Today's study found nothing new about the collection itself. That is itself the finding: the pause is still in force, the delivery window has not opened, and running a fresh lot sweep now would both contradict the explicit 2026-10-19 decision (the wife decides next buys only after seeing the books) and produce prices stale by resume time.

## One correction carried forward from today's main chat

The 2026-10-25 note's resume checklist said to confirm the wife's eBay account usage rule, adding that only Gustavo's login was in the Secure Vault per a 2026-10-24 note. That vault claim is superseded by Gustavo's own correction in main chat on 2026-10-26: only **one** ebay.com login is saved in the Vault, and the code evidence says it is **his wife's**; his own login is not saved, possibly overwritten, and he will set up credentials for his own account. The Pixel Watch 3 restart is to use his login and rebuild the $165 draft there, leaving any her-account draft untouched.

For this goal, the practical consequence at resume is narrower than a changed purchase account: do **not** assume Gustavo's eBay login is available in the Vault, and do not assume the morning's her-account draft (for the watch, not for books) is the book lot's record. The first lot was bought on the wife's account, and the standing rule in memory is that purchases use her zero-sales-tax account; the open question at resume is simply which credential is on file and who is buying the next lot, to be confirmed with Gustavo and his wife then — not decided in this note. This correction was stated by Gustavo himself in main chat, so it is preserved here for the resume pass, not presented as a new Letter finding.

## Adjacent context from 2026-10-26 main chat (not a goal decision)

In the LeapFrog Fridge Farm toy veto on 2026-10-26, Gustavo said Leo is past basic animal-name matching — he knows the animals and matches well — and is now into spelling animal names, reading, and books. That was a veto reason for one specific toy, not a statement about the Monsieur Madame collection, and it changes no decision here. It is worth carrying forward only as a soft signal for the resume pass: when the French books arrive, Leo's reading level is more advanced than a basic animal-matching toy implies, so the books can be treated as reading material to try with him, not only as a shelf to complete.

## Numbers (carried from the 2026-10-19 through 2026-10-25 studies; no new data)

- Universe: 104 numbered titles (54 Monsieur + 50 Madame); realistic target = 100 in-print.
- Lot extracted 2026-10-19: 24 unique numbered titles (including out-of-print Madame Moi-je), 15 themed storybooks, 2 in-lot duplicates → resale pile.
- Net: **23 in-print owned, 77 in-print needed.**
- Briefings for this goal: none — `briefs/` is empty; no Letter has ever gone out for this goal.

## Optimizer state (machine truth, preserved for the resume pass — untouched today)

- `hidden_files/titles.json` (universe, 24 owned, 15 extras, resale pile, 8 candidates from the 2026-10-19 sweep).
- `hidden_files/setcover.py` (exact brute force ≤ 24 candidates, greedy beyond); scoring = delivered price − resale credit per duplicate + one-time hassle cost; duplicates accumulate into one resale lot per the 2026-10-19 decision.
- Human catalog `files/collection-catalog.md` still shows every numbered title row as needed even though its header says 23 owned / 77 needed — the owned-row re-sync never happened (wart carried from 2026-10-19). `titles.json` remains the source of truth.
- Best verdict before the pause (delivered in main chat 2026-10-19): Hachette Jeunesse Madame 10pc set (eBay 366741460737, $64.39 US, 8 new titles); best pair added the Toulouse 8-lot (eBay 326828694771, ~$109 effective for 13 new, France import fees unknown). Candidate prices are 2026-10-19 data — stale by resume time; re-sweep on resume.

## Plan-outputs as state facts

- **Prerequisite check:** met. Catalog, optimizer, and resale-lot scoring are in place; the blocker is physical (lot delivery), not informational.
- **Retrieval / worked example / practice / rubric / transfer / confidence:** not applicable to an outcome goal — the "skill" was already demonstrated (the 2026-10-19 sweep and optimizer verdict worked end-to-end in main chat).
- **Next review:** the material event is lot delivery, est. Nov 2–4. Until then there is nothing to study. The assignment's next review of 2026-10-28T01:20:49Z is a scheduler tick, not a material event for this goal.

## Decisions to preserve

1. Do not run lot sweeps during the pause — contradicts the explicit 2026-10-19 decision and the data would be stale by resume time.
2. Resume logic (on/after delivery Nov 2–4): verify physical books vs. listing extraction, update `titles.json` owned → actual, re-run optimizer against fresh candidates, then re-engage the Faifo expert agent as planned executor (Felix coordinates, keeps catalog/optimizer current, explains the why).
3. Singles only worth it at ~$4 or under filling a gap; individual resale of ~$5 titles not worth listing effort.
4. The 2026-10-19 main-chat offer to nudge around Nov 5 to resume got no answer — do not assume consent for a nudge.
5. At resume, confirm the buying account and which eBay login is actually on file before any next purchase; do not repeat the superseded "only Gustavo's login is saved" claim.

## What's next (for a later study, not this one)

- On delivery: physical verification pass; reconcile the two in-lot duplicates (spare Madame Dodue dance edition, spare Monsieur Chatouille "Histoire magique" vintage edition) into the resale pile.
- Re-sync `files/collection-catalog.md` owned rows.
- Fresh market sweep + optimizer re-run at resume; confirm buying account / credential state first (see decision 5).

## Already Covered in Main Chat

- The 2026-10-26 Monday brief in main chat already stated the 41-book Monsieur Madame lot is estimated Nov 2–4 and the hunt stays paused until it lands.
- Gustavo himself corrected the eBay Vault record in main chat on 2026-10-26: only his wife's login is saved, his own is not saved and he will set it up, and the Pixel Watch 3 restart must use his login.
- No other 2026-10-26 main-chat turn discussed this book collection; the rest of the day's thread was vet calls, the Pixel Watch 3 eBay/Swappa work, Facebook groups, the car vacuum/blower hunt, and Jewel-Osco.

## Research Trajectory

- *External sources viewed*: none this pass. The hunt is paused by explicit user decision; fresh lot research would be stale by resume time (~Nov 2–4).
- *Prior trajectories reviewed*: the 2026-10-25 study note for this goal (read in full) — inherits its numbers, optimizer state, warts, and decisions; the 2026-10-19 through 2026-10-24 chain was not re-read (already inherited via the 2026-10-25 note).
- *Repetition search*: five keyword variants ("Monsieur Madame", "book lot", "Hachette", "resale lot", "paused") grepped over this goal's `agent_notes/` and `briefs/` — hits only the seven existing notes (2026-10-19 through 2026-10-25), none new; `briefs/` is empty (no Letters ever sent for this goal); the filename listing is the same seven notes.
- *Scaffolds and support tactics*: none consulted — category `interests`, non-learning outcome goal; no relevant scaffold.
- *Connected user data*: none needed; goal state fully captured in the goal timeline and goal files. The goal's `briefs/` directory was checked and is empty; `hidden_files/` still contains `titles.json`, `setcover.py`, and `build_catalog.py`.
- *Image references checked*: none.
- *User context and memory*: `user_goal.get` timeline (5 updates, all 2026-10-19, unchanged today); recent conversation via `muse.context_fetch` (window 2026-10-26T01:05:02Z → 2026-10-27T01:20:58Z) — the only Monsieur Madame turn in that window is the 2026-10-26 Monday brief restating the Nov 2–4 estimate and the pause; MEMORY.md Monsieur Madame commitments match the goal timeline, with the 2026-10-26 eBay Vault correction noted above.
- *Searches skipped or unavailable*: web lot sweep skipped deliberately (pause in effect; data would be stale); eBay shipment tracking not checked — the wife's account holds the purchase and the delivery window (Nov 2–4) is 7–9 days out, so a tracking read would not change today's ruling; deferred to the resume pass.
