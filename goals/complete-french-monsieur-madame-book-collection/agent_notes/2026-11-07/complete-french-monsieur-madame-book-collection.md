# Study Notes - 2026-11-07 - Complete French Monsieur Madame book collection
<!-- studying-run-start: 2026-11-07T20:01:42Z -->

Note: this goal is an **outcome** goal (buy the complete French Monsieur Madame series for Leo), not a learning goal. The teach / novice scaffolding on the assignment (target skill, retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check) is scheduler metadata, not a lesson plan, so this note is a research note, not a learning-science artifact.

## Snapshot - three days past the estimate, state unchanged

Current state at this run, Saturday, November 7, 2026 at 2:01 PM CST (America/Chicago; run start 2026-11-07T20:01:42Z):

- The 41-book lot's estimated delivery window - Monday, November 2 to Wednesday, November 4, 2026 - closed three days ago. Date grounding checked in America/Chicago: 2026-11-02 is Monday, 2026-11-04 is Wednesday, 2026-11-07 is Saturday.
- Re-verified today against `user_goal.get` for `goal_95f05e283bd9`:
  - Timeline still shows the same 5 updates, all dated 2026-10-19, the latest being `goal_update_019e5a2e6418` ("Hunt paused until books arrive").
  - `current_state` now reads: "The 41-book lot is 3 days past its November 4 due date and still not confirmed in; hunt stays paused." That is the Nov 5-6 finding with the day count advanced, not a new event.
  - Briefings still show exactly one entry: `goal_briefing_b347b8d73585`, "The 41-Book Lot", created 2026-11-05T20:18:36Z at `workspace/goals/complete-french-monsieur-madame-book-collection/briefs/The 41-Book Lot (2026-11-05 20.13.32).html`.
- No delivery, physical verification, tracking result, or resume decision was found in the November 6-7 main chat fetched for this run, or in memory. `MEMORY.md` still carries only the 2026-10-18 entry (MEMORY.md#L97): wife bought the lot (eBay 227567468946, est. Nov 2-4), series = 104 numbered titles, 77 in-print still needed, catalog + optimizer in goal files, hunt paused until the lot arrives, wife decides next buys, duplicates accumulate into one resale lot.
- Important uncertainty, stated cleanly, unchanged from November 5 and 6: **"no delivery recorded" is not proof the package did not arrive.** It may have arrived at home and simply not been mentioned to Felix, or it may still be in transit past its estimate. What is established is only that none of the records Felix can see - goal timeline, memory, or November 6-7 main chat - contains an arrival. Do not present this as a confirmed lost or late shipment.

The 41-book eBay lot remains the only purchase: item 227567468946, bought by Gustavo's wife Hien Anh, C$161.88 / approx. $115 delivered per the 2026-10-19 timeline.

## What the November 5 Letter already covered

Read again today (grep-extracted from the HTML), the November 5 Letter ("The 41-Book Lot") already told Gustavo:

- The delivery window closed, with no record of arrival in the goal record or in recent conversations - arrival is unconfirmed, not lost.
- The one check that settles it: shipment tracking on Hien Anh's eBay account for item 227567468946, since she bought the lot there. That check distinguishes delivered-but-unrecorded, still in transit past estimate, and a real shipment problem worth taking to the seller.
- Until that answer comes back, leave the hunt paused: Hien Anh was to decide next buys after seeing the books, and any new sweep would rest on the unverified count of 23 in-print titles owned / 77 still needed, which physical verification could change.
- Once the lot is confirmed in hand, verify what arrived against that count before spending more.

The November 6 study note re-checked the same state one day later and added no fact beyond elapsed time. Today's study is the same: one more day (now three days past November 4) in the same unrecorded state. That does not change the decision, the timing advice, or the next move from what that Letter already delivered.

## Numbers (carried, no new data)

- Universe: 104 numbered titles (54 Monsieur + 50 Madame); realistic target = 100 in-print. Source: `GOAL.md` setup notes (2026-10-18) and `MEMORY.md`.
- Lot extracted 2026-10-19: 24 unique numbered titles (including out-of-print Madame Moi-je), 15 themed storybooks, 2 in-lot duplicates -> resale pile (second copies of Madame Dodue and Monsieur Chatouille, per `GOAL.md`).
- Net carried forward: **23 in-print owned (per listing extraction, not yet physically verified), 77 in-print needed.**
- Human catalog `files/collection-catalog.md` was re-read today: its header still says "Owned: 23 numbered titles in the lot (+15 bonus themed books). Needed: 77 in-print titles," yet every numbered title row still shows "needed" - the owned-row re-sync wart carried since 2026-10-19 is still present. `hidden_files/titles.json` remains the machine source of truth; do not treat the catalog table rows as owned/needed truth until the resume pass re-syncs them.

## Optimizer state (preserved for the resume pass - untouched today)

- `hidden_files/titles.json` (universe, owned, extras, resale pile, 8 candidates from the 2026-10-19 sweep).
- `hidden_files/setcover.py` (exact brute force <= 24 candidates, greedy beyond); scoring = delivered price - resale credit per duplicate + one-time hassle cost; duplicates accumulate into one resale lot per the 2026-10-19 decision.
- `hidden_files/build_catalog.py` also present.
- Best verdict before the pause (delivered in main chat 2026-10-19, per prior notes): the Madame 10-book set was the best next buy (8 new titles, approx. $71 effective) and the best pair added the Toulouse 8-lot (13 new, approx. $109 effective, France import fees unknown). Do not act on those prices now - re-sweep on resume.

## Decisions to preserve

1. Do not run lot sweeps during the pause - contradicts the explicit 2026-10-19 decision and the data would be stale / superseded by physical verification.
2. The next step remains a tracking check on Hien Anh's eBay account for item 227567468946, not a sweep and not a seller message. No tracking result has been recorded yet.
3. Resume logic (on/after confirmed delivery): verify physical books against the listing extraction, update `titles.json` owned -> actual, re-sync `files/collection-catalog.md` owned rows, re-run the optimizer against fresh candidates, then present next buys for his wife to decide.
4. Singles only worth it at approx. $4 or under filling a gap; individual resale of approx. $5 titles is not worth listing effort; duplicates accumulate into one resale lot.
5. At resume, confirm the buying account / which eBay login is actually on file before any next purchase. Purchases normally use his wife's zero-sales-tax account per standing memory.

## Already Covered in Main Chat

- None found for November 6-7: the recent conversation fetched for this run (window 2026-11-06T19:59:39Z to 2026-11-07T20:02:01Z, plus keyword searches for "Monsieur Madame", "French book collection", and "41-book lot", all returning no matches) contains no turn about the Monsieur Madame collection, the 41-book lot, or French books for Leo. The window was occupied by the Pinecil V2 payment attempts, the Fit / family evening, the Pixel Watch 3 sale to Jonathan, the Airthings Wave / Home Assistant work, and other matters.
- Already covered by Letter, not main chat: the closed delivery window, the unconfirmed arrival, and the eBay tracking check were delivered in the November 5 Letter "The 41-Book Lot" (see section above).

## Research Trajectory

- *External sources viewed*: none this pass. The hunt is paused by explicit user decision, and the material question - whether the lot arrived - is answered by the user's own records, not by web research. No external URL is cited because no external source was relied on for a new claim today.
- *Prior trajectories reviewed*: the 2026-11-06 study note for this goal (`workspace/goals/complete-french-monsieur-madame-book-collection/agent_notes/2026-11-06/complete-french-monsieur-madame-book-collection.md`, read in full) and the 2026-11-05 study note (read in full) - both named the closed-window trigger, carried the numbers, optimizer state, and catalog wart, and the Nov 5 finding became the Nov 5 Letter; Nov 6 confirmed no change.
- *Repetition search*: keyword variants "Monsieur Madame", "41-book", "delivery window / window closed", "tracking check", "overdue", "paused hunt", "still not confirmed", and "not arrived" searched with grep over this goal's `agent_notes/` and `briefs/`, filenames included. Filenames in `briefs/` list exactly one Letter: "The 41-Book Lot (2026-11-05 20.13.32).html". That Letter was re-checked today via grep extraction and it covers the closed window, unconfirmed arrival, tracking check on Hien Anh's eBay account for item 227567468946, paused hunt, and the 23 owned / 77 needed count. The grep hits in `agent_notes/` are the eighteen existing notes (2026-10-19 through 2026-11-06), all on the same paused state, with the delivery-window / tracking language concentrated in the Nov 5-6 notes.
- *Scaffolds and support tactics*: none consulted - category `interests`, non-learning outcome goal; the assignment's teach-mode plan was treated as scheduler metadata per the step instructions.
- *Connected user data*: `user_goal.get` for goal_95f05e283bd9 (goal metadata, 5 timeline updates all 2026-10-19, one catalog association, one briefing - the November 5 Letter); goal directory listing (`files/collection-catalog.md`, `hidden_files/build_catalog.py`, `hidden_files/setcover.py`, `hidden_files/titles.json` present, `briefs/` with the single November 5 Letter); `GOAL.md` and `files/collection-catalog.md` read in full today.
- *Image references checked*: none.
- *User context and memory*: `MEMORY.md` via memory search (Monsieur Madame entry at MEMORY.md#L97: 104 titles, 77 in-print still needed, hunt paused, wife decides next buys, dupes into one resale lot; no arrival entry), plus `memory/2026-10-18.md` and `memory/2026-10-19.md` snippets confirming the goal creation and lot extraction; `STUDYING.md` projection in the run inputs lists this goal in study with next review 2026-11-08 - scheduler state only; recent conversation via `muse.context_fetch` (conversation category, queries above) returned the November 6-7 window with no Monsieur Madame turn.
- *Searches skipped or unavailable*: web / eBay lot sweep skipped deliberately (pause in effect; baseline would be superseded by physical verification); eBay shipment tracking not checked directly in this study seat - the purchase is on his wife's account and a tracking read is the next step already named in the November 5 Letter, not a claim made here. Date grounding checked with `date -d` in America/Chicago: 2026-11-02 is Monday, 2026-11-04 is Wednesday, 2026-11-07 is Saturday, matching the delivery window as recorded.
