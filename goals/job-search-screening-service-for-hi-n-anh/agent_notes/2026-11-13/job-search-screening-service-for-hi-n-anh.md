# Study Notes - 2026-11-13 - Job-search screening service for Hiển Anh
<!-- studying-run-start: 2026-11-13T20:07:35Z -->

## Goal in one line

Build a screening-only service for Hiển Anh Bruno that searches broadly (Indeed, specialised pharma boards, company career sites), matches against her full work history rather than keywords alone, applies a company-quality gate, and delivers a daily top-3 report that learns from her feedback. No applications or tailored resumes unless she later asks. Goal `goal_3bb2b132d711`, slug `job-search-screening-service-for-hi-n-anh`, category career.

This pass found no change to the goal itself since the 2026-11-11 study note. The one expected input that was due this week — compensation-package numbers from the spouses' benefits/investments work — did not land in this goal's record; the benefits work itself was partly decided on 2026-11-13 and partly deferred to next week, in main chat.

## Already Covered in Main Chat

- No direct discussion of this job-search goal in the recent conversation window 2026-11-12T20:26:22Z to 2026-11-13T19:59:40Z (America/Chicago) — searches for "Hien Anh job search screening", "job search Certara compensation Senior Director", and "HANB Dropbox job hunting" returned no job-search turns.
- User said on 2026-11-13 morning that he cancelled the 9:00–11:00 AM benefits sitting because "I already made the decisions that needed to be done today. With my wife" and that "we will do another round of this next week" — the benefits/investments work that the 2026-11-11 note expected to supply this project's remaining comp numbers.
- Main agent told the user on 2026-11-12–13 about Hiển Anh's own benefits choices (Certara Cigna HSA lean, and her Certara Delta Dental High-vs-Low choice, hers to elect by 2026-11-20) — household benefits context, not job-search screening input, and already delivered to him in chat.

## State check — unchanged since 2026-11-11

From `user_goal.get` this pass (read 2026-11-13):

- `last_activity_at` is still 2026-11-11T05:25:14Z; the timeline still ends with the five updates from 2026-11-11. No new goal updates, no suggestions, no briefings (`briefings: []`, `recent_briefing: null`).
- `current_state` is unchanged verbatim: "Project Space created and infra build running; waiting on an end-to-end smoke test before Felix reports it working." That pulse is stale relative to the workspace — GOAL.md and the 2026-11-11 note both record the smoke test as passed on 2026-11-10 — but no tool in this seat may edit goal state, so the discrepancy is preserved here for the next agent rather than fixed.
- Goal workspace files: a filesystem check found no files under `workspace/goals/job-search-screening-service-for-hi-n-anh/` modified after 2026-11-12. `GOAL.md` is byte-for-byte the version the prior note relied on.

What therefore still holds, carried from the 2026-11-11 note and re-verified against GOAL.md this pass:

- **Requirements (9):** search everywhere and discover sources itself; match beyond keywords; screening only; company-quality gate before a match reaches her; daily top-3 with backlog roll-over; feedback loop; work-history database from Dropbox/email, bigger than a resume; no applications/tailored resumes; expectations set for a refining process.
- **Target levels by company type:** VP and Senior Director realistic at biotech/startups; Director acceptable at big pharma.
- **Geography:** remote strongly favoured; a fitting big-pharma role is not screened out on location before interview — relocation is evaluated against the actual offer.
- **Functional weighting:** BioA weighted ahead of CMC because she thinks the market will favour her there, not out of passion; CMC remains in scope.
- **Documented comp baseline (do not revert to the round ~$300K estimate):** base $213,642.99 effective 2026-01-01 plus 2025 bonus $50,224.76 = $263,867.75 total cash, per her March 2026 Certara Compensation Statement. Salary trail and the correction are fully preserved in the 2026-11-11 note and in GOAL.md.
- **Doctrine (two-stage):** Stage 1 screening judges fit, level calibrated by company type, company quality, coarse location, and only a coarse comp sanity check. Detailed comp elements (LTI/equity, 401(k), signing bonus, exact salary) and relocation trade-offs are weighed only at Stage 2, after an actual offer with hard numbers.
- **Build state:** crawler on bruno-home, pull to saopaulo CT 105 (192.168.68.25), bge-m3 ranking, Stage-1 gates, UI at http://192.168.68.25:8080/. First crawl 204 postings (BridgeBio 82, BioMarin 76, Syner-G 46), 2 passes: VP Quality at Syner-G (Remote, 0.583) and Sr Director Head of Quality at BridgeBio (0.658, with the coarse international-location caveat).
- **Open build items, unchanged:** no daily scheduling yet (crawl/pull still manual); Insmed and Jazz blocked on Workday (422 from VPS egress, Insmed the priority); Indeed 403 from datacenter egress; GondolaBio JS-only with no public API; company-quality gate not yet data-backed beyond the curated watchlist; remote-US location parsing still coarse.

## The one timing change: the expected comp-input pull slipped

The 2026-11-11 note flagged a pending pull, in GOAL.md's own words: Gustavo was pulling paycheck/package numbers that week anyway — "late-year investment + both-companies benefits strategizing with a hard Friday (Nov 13) deadline — so these numbers arrive from that work, not from a special fetch for this project." The numbers this project still lacks are LTI size/vesting (her first LTI/equity award, Oct 2026, in a Fidelity account Gustavo set up for her) and her 401(k)/benefits elections. Per the Doctrine, LTI is an offer-stage consideration, not screening input, so this gap does not block Stage 1.

What happened in the window, from the run evidence and MEMORY.md:

- A provisional Argonne Workday enrollment was submitted on 2026-11-12, pending a talk with Hiển Anh, with final resubmission due Friday 2026-11-13 by 17:00 CT.
- On 2026-11-13 morning Gustavo cancelled the planned 9:00–11:00 AM benefits-plus-investments sitting, saying the decisions needed that day had already been made with his wife, and that another round would happen next week.
- No LTI size/vesting figure, and no new comp figure for Hiển Anh, appears in the goal record, GOAL.md, memory search results, or the recent conversation in this window.

Support implication: treat the comp-gap closure as deferred to next week's benefits/investments round, not as delivered on 2026-11-13 and not as a reason to ask Gustavo for a special fetch for this project. If next week's round produces the Fidelity LTI size/vesting, record it as offer-stage context only — do not price it into the screener.

Other open inputs also remain open and unchanged: report delivery channel and time of day, feedback mechanics with least friction for her, deal-breakers beyond company quality, her email as a history source (unarranged; her accounts are not connected), and the outcome of her Senior Director promotion case (December 2026 calibration is the gate; no outcome document exists yet).

## How to support this goal tomorrow

- Treat the service as live but manual, exactly as before: until daily scheduling lands, a daily top-3 only happens if someone runs crawl + pull. Do not describe it as automatic.
- When presenting any match, keep the Stage-1/Stage-2 line and flag coarse-location matches (the BridgeBio pass) as needing a human location check before counting them as US-remote feasible.
- Watch next week's benefits/investments round for the deferred LTI/benefits numbers; do not chase Gustavo separately for them.
- Any substantial new code for this service follows the orchestration doctrine (spec → VPS coding agents via agy/opencode, Gemini named tiers first, DeepSeek second → Felix reviews, deploys, and verifies live), not hand-written code.

## Repetition check

Keyword variants searched this pass with grep over this goal's prior notes (`workspace/goals/job-search-screening-service-for-hi-n-anh/agent_notes/`) and prior briefs (`workspace/goals/job-search-screening-service-for-hi-n-anh/briefs/`), filenames included: "top-3", "smoke test", "Syner-G", "compensation baseline", "daily scheduling", "Workday Insmed" (no hits), "feedback loop", "Senior Director". Every hit was the single prior note, 2026-11-11; `briefs/` is empty, so no prior Letter has covered any topic for this goal.

Against that search and against the recent conversation: today's study re-confirms the prior note's findings (build, matches, blockers, baseline, Doctrine) and adds only the timing observation that the expected comp-input pull slipped to next week — an observation whose substance (benefits decisions made with his wife, another round next week) Gustavo himself stated in main chat on 2026-11-13. A Letter centred on it would hand the user back his own report. That is short of a `create` ruling.

## Research Trajectory

### External sources viewed
- None opened this pass. No external fact would change the understanding of this private, user-specific build today; its sources are the goal record, its workspace, and the user's own conversation and records.

### Prior trajectories reviewed
- Prior study note `workspace/goals/job-search-screening-service-for-hi-n-anh/agent_notes/2026-11-11/job-search-screening-service-for-hi-n-anh.md` — full prior trajectory, comp correction, Doctrine, build state, and open items; re-verified against GOAL.md this pass and found still accurate.

### Scaffolds and support tactics
- Category is career. The assigned study task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check) is scheduler metadata for an outcome/project goal, not a request to teach a skill, so it was not preserved as a lesson shape, following the prior note's treatment. Mastery stays unestimated — no observed performances exist.

### Connected user data
- `user_goal.get` for `goal_3bb2b132d711` — goal metadata, 5 timeline updates (all 2026-11-11), Space association `job-search-screening-project`, no briefings, `last_activity_at` 2026-11-11T05:25:14Z.
- Goal workspace `workspace/goals/job-search-screening-service-for-hi-n-anh/GOAL.md` — requirements, parameters, documented comp baseline, Doctrine, Dropbox `/HANB` inventory, open inputs, build state; unchanged.
- Filesystem check over the goal workspace — no files modified after 2026-11-12.
- `muse.context_fetch` (conversation category, queries "Hien Anh job search screening", "job search Certara compensation Senior Director", "HANB Dropbox job hunting", window since 2026-11-12T20:26:22Z) — no job-search turns in the window; the window's content is benefits, household, and other-goal work, consistent with the chunked run evidence.

### Image references checked
- None relevant to this goal in this window.

### User context and memory
- `muse.memory_search` (queries on the screening service, her Certara comp/promotion, and the daily top-3/feedback loop) — hits at MEMORY.md and `memory/2026-11-11.md` / `memory/2026-11-10.md` all restate the 2026-11-10/11 record already in GOAL.md and the prior note: screening-only scope, documented baseline $213,643 + $50,225 = $263,868, Director promotion 2025-10-01, Senior Director case pending December 2026 calibration, `/HANB` corpus.
- Run handoff from chunks 1–3 — benefits timeline for 2026-11-12/13 (provisional Workday submission, final resubmission due 2026-11-13 17:00 CT, 2026-11-13 cancellation of the benefits sitting with another round next week, Hiển Anh's Certara dental choice due 2026-11-20); used only for the timing section above.
- `STUDYING.md` projection (2026-11-13T15:46:09Z) — this goal listed as review_due, novice band, mastery not yet estimated, next review 2026-11-14; the assignment's next review is 2026-11-14T20:07:35Z.

### Searches skipped or unavailable
- Web search skipped: no fast-moving external topic bears on today's ruling — source access (Workday/Indeed egress), scheduling, and comp inputs are all internal build/user-record questions, and no new crawl or source data exists to evaluate.
- Her email as a work-history source: unavailable by design (her accounts are not connected); already noted as an open input in GOAL.md.
- Live check of the service UI (http://192.168.68.25:8080/): not attempted — no tool in this seat's set reaches the home LAN service, and the goal record shows no activity that would have changed its state since the verified 2026-11-10 smoke test.
