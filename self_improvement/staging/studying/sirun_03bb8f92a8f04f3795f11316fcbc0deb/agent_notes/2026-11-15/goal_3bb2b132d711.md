# Study Notes - 2026-11-15 - Job-search screening service for Hiển Anh
<!-- studying-run-start: 2026-11-15T20:06:16Z -->

## Goal in one line

Build a screening-only service for Hiển Anh Bruno that searches broadly (Indeed, specialised pharma boards, company career sites), matches against her full work history rather than keywords alone, applies a company-quality gate, and delivers a daily top-3 report that learns from her feedback. No applications or tailored resumes unless she later asks. Goal `goal_3bb2b132d711`, slug `job-search-screening-service-for-hi-n-anh`, category career.

This pass found no change to the goal itself since the 2026-11-13 study note. The goal record, workspace, and screening parameters are unchanged; the two events in the window that touch this goal at all — the final 2027 benefits submission and saopaulo's power-off / power-on cycle on 2026-11-15 — were both already reported to Gustavo in main chat, and neither supplies the deferred compensation input or advances the build.

## Already Covered in Main Chat

- Main agent told Gustavo on 2026-11-15, when he asked to turn saopaulo off, that the services going dark included the jobsearch UI, alongside Frigate, the aiservices VM, Jellyfin, and others.
- Main agent told Gustavo on 2026-11-15 that saopaulo was turned back on and all guests were verified running, and that a controlled Wake-on-LAN test proved power-on but hit a pre-boot hang, with the plug cycle remaining the reliable remote power-on — all in main chat.
- Main agent / household record already established before this window that Gustavo's final Argonne 2027 elections were submitted on 2026-11-13 (Aetna Standard PPO Employee Only, Delta Dental IL Family, DCFSA $7,500), and that Hiển Anh's Certara Delta Dental High-vs-Low choice remains hers to elect by 2026-11-20 — benefits context, not job-search screening input.
- No direct discussion of job-search screening, matches, crawling, or Hiển Anh's target roles occurred in the recent conversation window 2026-11-14T19:59:40Z to 2026-11-15T20:08:00Z; `muse.context_fetch` queries for "Hien Anh job search screening", "job search screening service", and "Certara Director CMC BioA compensation" returned no job-search turns in that window.

## State check — unchanged since 2026-11-13

From `user_goal.get` this pass:

- `last_activity_at` is still 2026-11-11T05:25:14Z; the timeline still ends with the five updates from 2026-11-11. No new goal updates, no suggestions, and no briefings (`briefings: []`, `recent_briefing: null`).
- `current_state` is unchanged verbatim: "Project Space created and infra build running; waiting on an end-to-end smoke test before Felix reports it working." As the 2026-11-13 note already preserved, that pulse is stale — GOAL.md and the kickstart write-up record the smoke test as passed on 2026-11-10 — but this seat may not edit goal state, so the discrepancy is carried, not fixed.
- Filesystem check: no files under `workspace/goals/job-search-screening-service-for-hi-n-anh/` were modified after the 2026-11-13 study note, apart from that note itself. `briefs/` is still empty. `GOAL.md` is the version the prior notes relied on.

What therefore still holds, carried from the 2026-11-11 and 2026-11-13 notes and re-verified against GOAL.md this pass:

- **Requirements (9):** search everywhere and discover sources itself; match beyond keywords; screening only; company-quality gate before a match reaches her; daily top-3 with backlog roll-over; feedback loop; work-history database from Dropbox/email, bigger than a resume; no applications/tailored resumes; expectations set for a refining process.
- **Target levels by company type:** VP and Senior Director realistic at biotech/startups; Director acceptable at big pharma.
- **Geography:** remote strongly favoured; a fitting big-pharma role is not screened out on location before interview — relocation is evaluated against the actual offer.
- **Functional weighting:** BioA weighted ahead of CMC because she thinks the market will favour her there, not out of passion; CMC remains in scope.
- **Documented comp baseline (do not revert to the round ~$300K estimate):** base $213,642.99 effective 2026-01-01 plus 2025 bonus $50,224.76 = $263,867.75 total cash, per her March 2026 Certara Compensation Statement (also recorded in MEMORY.md as $213,643 + $50,225 = $263,868).
- **Doctrine (two-stage):** Stage 1 screening judges fit, level calibrated by company type, company quality, coarse location, and only a coarse comp sanity check. Detailed comp elements (LTI/equity, 401(k), signing bonus, exact salary) and relocation trade-offs are weighed only at Stage 2, after an actual offer with hard numbers.
- **Build state:** crawler on bruno-home, pull to saopaulo CT 105 "jobsearch" (192.168.68.25), bge-m3 ranking via 192.168.68.22:7997, Stage-1 gates, UI at http://192.168.68.25:8080/. First crawl 204 postings (BridgeBio 82, BioMarin 76, Syner-G 46), 2 passes: VP Quality at Syner-G (Remote, 0.583) and Sr Director Head of Quality at BridgeBio (0.658, with the coarse international-location caveat).
- **Open build items, unchanged:** no daily scheduling yet (crawl/pull still manual); Insmed and Jazz blocked on Workday (422 from VPS egress, Insmed the priority); Indeed 403 from datacenter egress; GondolaBio JS-only with no public API; company-quality gate not yet data-backed beyond the curated watchlist; remote-US location parsing still coarse.

## What the window added, and why it does not change the goal

### 1. Benefits closed, but the deferred comp input still did not land

The 2026-11-13 note treated the expected LTI/benefits pull as deferred to "next week's benefits/investments round." The benefits side has since reached its recorded final state for Gustavo (submitted 2026-11-13, per MEMORY.md), with Hiển Anh's Certara dental choice still open until 2026-11-20. No LTI size/vesting figure, and no new compensation figure for Hiển Anh, appears in the goal record, GOAL.md, memory search results, or the recent conversation in this window.

Support implication, unchanged in substance: do not ask Gustavo for a special fetch for this project, and do not price LTI into the screener if a figure later appears — per the Doctrine it is offer-stage context only. The gap does not block Stage 1 screening.

### 2. saopaulo power cycle — service host down and back, already told to the user

On 2026-11-15 Gustavo had saopaulo shut down and later powered back on; the main agent listed the jobsearch UI among the dark services and then reported all guests verified running after power returned (run evidence, chunk 1). That incidentally confirms the jobsearch container is among the guests expected to come back with the host, but it is not a new crawl, a scheduling change, or a verification of the jobsearch UI itself performed for this goal — and its centre was already delivered to Gustavo in main chat the same day. A Letter centred on it would hand him back his own day.

One related deferred item from that same chat, for context only: Gustavo said of a saopaulo Wake-on-LAN BIOS fix, in effect, do it later / keep it in the project list — the main agent recorded it as parked. That affects remote power-on convenience for the host generally; it does not change this service's manual crawl/pull cadence.

### 3. No other movement

Other open inputs remain open and unchanged: report delivery channel and time of day, feedback mechanics with least friction for her, deal-breakers beyond company quality, her email as a history source (unarranged; her accounts are not connected), and the outcome of her Senior Director promotion case (December 2026 calibration is the gate; no outcome document exists yet).

## How to support this goal tomorrow

- Treat the service as live but manual, exactly as before: until daily scheduling lands, a daily top-3 only happens if someone runs crawl + pull. Do not describe it as automatic, and do not describe the 2026-11-15 host recovery as a jobsearch-specific re-verification.
- When presenting any match, keep the Stage-1/Stage-2 line and flag coarse-location matches (the BridgeBio pass) as needing a human location check before counting them as US-remote feasible.
- Watch for, in order: (a) any actual scheduling/build work on crawl/pull, Workday/Indeed egress, or the company-quality data source; (b) the December 2026 Senior Director calibration outcome; (c) any LTI figure emerging from household finance work — record it as offer-stage context only if it does.
- Any substantial new code for this service follows the orchestration doctrine (spec → VPS coding agents via agy/opencode, Gemini named tiers first, DeepSeek second → Felix reviews, deploys, and verifies live), not hand-written code.

## Repetition check

Keyword variants searched this pass with grep over this goal's prior notes (`workspace/goals/job-search-screening-service-for-hi-n-anh/agent_notes/`) and prior briefs (`workspace/goals/job-search-screening-service-for-hi-n-anh/briefs/`), filenames included: "top-3", "smoke test", "Syner-G", "compensation baseline", "daily scheduling", "Workday", "feedback loop", "Senior Director", "LTI", "jobsearch". Every hit was in the two prior notes (2026-11-11 and 2026-11-13); `briefs/` is empty, so no prior Letter has covered any topic for this goal.

Against that search and against the recent conversation: today's study re-confirms the prior notes' findings (build, matches, blockers, baseline, Doctrine) and adds only two timing observations — benefits finalised without the LTI figure landing, and the saopaulo power cycle that took the jobsearch UI dark and back. Both were already stated in main chat / the household record Gustavo already has. That is short of a `create` ruling.

## Research Trajectory

### External sources viewed
- None opened this pass. No external fact would change the understanding of this private, user-specific build today; its sources are the goal record, its workspace, and the user's own conversation and records.

### Prior trajectories reviewed
- Prior study note `workspace/goals/job-search-screening-service-for-hi-n-anh/agent_notes/2026-11-13/job-search-screening-service-for-hi-n-anh.md` — state check, Doctrine, baseline, deferred comp-input timing; re-verified this pass and found still accurate.
- Prior study note `workspace/goals/job-search-screening-service-for-hi-n-anh/agent_notes/2026-11-11/job-search-screening-service-for-hi-n-anh.md` — first note: requirements, comp correction, build state, open items, and its own repetition ruling.

### Scaffolds and support tactics
- Category is career. The assigned study task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check) is scheduler metadata for an outcome/project goal, not a request to teach a skill, so it was not preserved as a lesson shape, following the prior notes' treatment. Mastery stays unestimated — no observed performances exist.

### Connected user data
- `user_goal.get` for `goal_3bb2b132d711` — goal metadata, 5 timeline updates (all 2026-11-11), Space association `job-search-screening-project`, no briefings, `last_activity_at` 2026-11-11T05:25:14Z.
- Goal workspace `workspace/goals/job-search-screening-service-for-hi-n-anh/GOAL.md` — requirements, parameters, documented comp baseline, Doctrine, Dropbox `/HANB` inventory, open inputs, build state; unchanged.
- Goal workspace `hidden_files/kickstart-build-2026-11-10.md` — architecture, manual run commands, smoke-test evidence (204 postings, 2 passes), limitations; re-read this pass.
- Filesystem check over the goal workspace — no files modified after the 2026-11-13 note, apart from that note itself; `briefs/` empty.
- `muse.context_fetch` (conversation category, queries "Hien Anh job search screening", "job search screening service", "Certara Director CMC BioA compensation", window since 2026-11-14T19:59:40Z) — no job-search turns in the window.

### Image references checked
- None relevant to this goal in this window.

### User context and memory
- `muse.memory_search` (queries "Hien Anh job search screening service" and "Hien Anh VP Senior Director BioA CMC compensation baseline") — hits at MEMORY.md and `memory/2026-11-11.md` / `memory/2026-11-10.md` restate the 2026-11-10/11 record already in GOAL.md and the prior notes: screening-only scope, documented baseline $213,643 + $50,225 = $263,868, Director promotion 2025-10-01, Senior Director case pending December 2026 calibration, `/HANB` corpus, BioA weighted ahead of CMC.
- Injected MEMORY.md — benefits 2027 final submission (2026-11-13) and Hiển Anh's Certara Delta Dental choice due 2026-11-20; used only for the timing section above.
- Run handoff from chunks 1-2 — saopaulo shutdown/power-on on 2026-11-15 with jobsearch UI listed among dark services, then all guests verified running, and the WoL pre-boot hang / deferred BIOS item; used only for the Already Covered and power-cycle sections above.

### Searches skipped or unavailable
- Web search skipped: no fast-moving external topic bears on today's ruling — source access (Workday/Indeed egress), scheduling, and comp inputs are all internal build/user-record questions, and no new crawl or source data exists to evaluate.
- Her email as a work-history source: unavailable by design (her accounts are not connected); already noted as an open input in GOAL.md.
- Live check of the service UI (http://192.168.68.25:8080/): not attempted — no tool in this seat's set reaches the home LAN service, and the goal record shows no activity that would have changed its state since the verified 2026-11-10 smoke test; the 2026-11-15 host recovery was reported in main chat, not re-verified here.
