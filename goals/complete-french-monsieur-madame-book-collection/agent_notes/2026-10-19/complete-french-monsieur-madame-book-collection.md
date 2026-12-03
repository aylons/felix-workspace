# Study Notes - 2026-10-19 - Complete French Monsieur Madame book collection

<!-- studying-run-start: 2026-10-20T01:05:12Z -->

Note: this goal is an **outcome** goal (buy a French book collection for Leo), not a learning goal. The teach/novice scaffolding on the assignment is scheduler metadata, not a lesson plan, so this note is a research note, not a learning-science artifact.

## Snapshot

Goal: buy the complete French-language Monsieur Madame series (Roger Hargreaves / Hachette Jeunesse) for Leo, cheapest delivered wins; keep a running catalog of owned vs. needed; hunt lots and singles with overlap-aware optimization; resell duplicates.

Current state: **PAUSED**. The 41-book lot arrives est. Nov 2–4; the next buys get decided only after the physical books are verified against the listing (wife's call, 2026-10-19). Nothing to hunt, sweep, or recommend until then.

## Numbers (reconciled this pass)

Universe per French Wikipedia (recorded 2026-10-18 in `titles.json`): **104** numbered titles (54 Monsieur + 50 Madame). Realistic target = **100** in-print: excludes Monsieur Poirot + Madame Marple (French edition due July 2026, marked `unpublished_fr`) and Madame Moi-je + Madame Collet-monté (out of print, `oop`).

The lot (wife bought 2026-10-18 on eBay item 227567468946, seller jouetretro80, C$161.88 ≈ $115 delivered, est. delivery Nov 2–4; ~14.5% Capital One Shopping cashback ≈ C$23 back, so effective ≈ $99):
- 24 unique numbered titles extracted from the listing, **including the out-of-print Madame Moi-je** — a lucky pull; only Madame Collet-monté still missing from the unobtainable pair.
- 15 themed storybooks (bonus French reading for Leo, not counted toward the numbered series, incl. 2 Paillettes specials).
- 2 in-lot duplicates → resale pile: spare Madame Dodue (dance edition, keep one standard copy) and spare Monsieur Chatouille (vintage "Histoire magique" edition, keep one standard copy).

Net: **23 in-print owned, 77 in-print needed** (100 target). Main chat said "24 of 100" first, then corrected to 23+77=100 — the 23 figure is right (Moi-je is out of print, outside the 100).

## Optimizer state (what's wired up)

- Machine data: `hidden_files/titles.json` (universe, 24 owned as normalized strings, 15 extras, resale pile, 8 candidates from the 2026-10-19 sweep).
- Solver: `hidden_files/setcover.py` (exact brute force ≤24 candidates, greedy beyond). Scoring = delivered price − resale credit per duplicate + one-time hassle cost; duplicates accumulate into a single resale lot (decided 2026-10-19 per user's "we will likely resell duplicates as a lot later").
- Human catalog: `files/collection-catalog.md` (row-per-title tables).

Last verdict before the pause (delivered in main chat 2026-10-19 ~05:08 UTC): best next buy was the Hachette Jeunesse Madame French 10pc set (eBay 366741460737, $64.39, US seller, 8 new titles, 2 dupes Tout-va-bien/Princesse, Best Offer open); best pair added the Toulouse 8-lot 1986–1994 (eBay 326828694771, ~$109 effective for 13 new, France import fees unknown). The 52-book French lot was rejected (only 17 numbered titles, ~$151 effective). Yesterday's runner-ups (Krissy 13-lot, Canada 11-lot) now score badly on overlap — the model is behaving.

Ops plan (user, 2026-10-19): a dedicated Faifo expert agent will eventually own hunt execution; Felix keeps the catalog + optimizer current, coordinates, and brings Gustavo the why behind each recommendation. Handoff materials for that agent = `titles.json` + `setcover.py` + this goal's files — all already on disk.

## Decisions made today (in main chat, preserved for continuity)

1. Hunt paused until the lot arrives (est. Nov 2–4); verify actual titles in hand vs. listing before any next buys — listing photos can mismatch.
2. Duplicates accumulate into one resale lot sold later; the Dodue/Chatouille spares are the first two entries.
3. ~$5 resale candidates are not worth listing effort individually (assistant's judgment, unchallenged).
4. Singles not worth it unless ~$4 or under fills a gap (from the sweep verdict).
5. Main agent offered "nudge around Nov 5 to resume" — **user never answered**. Do not assume consent; next study should ask or just wait for the user's own signal.

## Known warts to watch

- `files/collection-catalog.md` still shows **every** numbered title as ⬜ needed — the human catalog was not re-synced after the 24 owned were extracted. The machine `titles.json` is the source of truth. Next study that touches the catalog should re-mark the owned rows (or confirm the intended division of labor).
- The catalog builder had a self-wiping bug on 2026-10-19 (owned showed zero after rebuild) — fixed the same day. Verify counts reconcile on the next rebuild (should be 23 in-print owned / 77 needed).
- The lot was bought on the **wife's** zero-sales-tax eBay account; standing rule is all eBay work on her account. Her login is not in the Secure Vault — only Gustavo's is.

## What's next (for the next study, not this one)

The next material event is the lot delivery est. Nov 2–4. On or after arrival: verify the physical books against the listing extraction, update `titles.json` (owned → actual), re-run the optimizer against fresh candidates, and resume the hunt. Do not run lot sweeps during the pause — it contradicts the explicit decision, and the market data would be stale by resume time anyway.

## Already Covered in Main Chat

- User asked for a catalog of bought/needed titles plus continued hunting ("may be a full blown knapsack problem"), and named the overlap/resale complication — main agent created this goal and built both.
- Main agent reported the lot inventory: 24 numbered titles (incl. out-of-print Madame Moi-je), 15 themed books, 2 dupes; 77 in-print titles to go.
- User decided duplicates get resold as one accumulated resale lot; main agent updated the scoring model accordingly.
- Main agent delivered the optimizer verdict: 10-book Madame US set ($64.39, best next buy) + Toulouse 8-lot pair (~$109 effective); 52-book lot rejected as mostly themed.
- User said a Faifo expert agent will own hunt execution while Felix coordinates and explains the why; main agent recorded that split.
- User reported the wife's decision to wait until the books arrive (est. Nov 2–4) before deciding next steps; main agent agreed and paused the hunt.

## Research Trajectory

- *External sources viewed*: None opened directly this pass. Prior-recorded sources: French Wikipedia "Liste des personnages des Monsieur Madame" (via `hidden_files/titles.json`, recorded 2026-10-18 — established the 104-title universe); eBay listings 227567468946 (bought lot), 366741460737 (Madame 10-set), 326828694771 (Toulouse 8-lot) — all already reviewed in main chat today, not re-opened.
- *Prior trajectories reviewed*: None — this is the first study note for this goal; `agent_notes/` and `briefs/` are empty (goal created 2026-10-19).
- *Scaffolds and support tactics*: None consulted — category `interests`, non-learning goal.
- *Connected user data*: None needed; goal state fully captured in goal files + goal timeline + main chat.
- *Image references checked*: None.
- *User context and memory*: `MEMORY.md` Monsieur Madame commitments (goal id, lot details, pause, ops handoff, resale-lot decision); `GOAL.md` and `files/collection-catalog.md` and `hidden_files/titles.json` (read in full); `user_goal.get` timeline (5 updates, all 2026-10-19).
- *Searches skipped or unavailable*: Repetition search ran over the goal's `agent_notes/` and `briefs/` (4 keyword variants: "monsieur madame", "knapsack optimizer lot", "resale duplicates", "Madame Moi-je out of print") — zero hits, directories empty. No web search this pass: the hunt is paused by explicit user decision, so fresh lot research would be stale by resume time (~Nov 2–4) and contradict the pause.
