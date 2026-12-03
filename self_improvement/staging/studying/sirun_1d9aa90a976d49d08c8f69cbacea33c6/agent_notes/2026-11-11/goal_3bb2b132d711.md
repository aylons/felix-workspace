# Study Notes - 2026-11-11 - Job-search screening service for Hiển Anh
<!-- studying-run-start: 2026-11-11T20:11:34Z -->

## Goal in one line

Build a screening-only service for Hiển Anh Bruno that searches broadly (Indeed, specialised pharma boards, company career sites), matches against her full work history rather than keywords alone, applies a company-quality gate, and delivers a daily top-3 report that learns from her like/dislike feedback. No applications or tailored resumes unless she later says she is desperate for that. Gustavo is building it for her from their conversation on 2026-11-09 20:40 CST (Google Recorder, 19:43).

Goal: `goal_3bb2b132d711`, slug `job-search-screening-service-for-hi-n-anh`, category career, created 2026-11-11T04:21:53Z. This is the first study note for this goal — `agent_notes/` and `briefs/` were both empty at the start of this pass.

## Already Covered in Main Chat

- User said (2026-11-11 ~05:23 CST): create a project Space for this, use VPS resources, make it accessible from any device on home Wi-Fi, use the new ATX machine (saopaulo) for embeddings, search, maybe inference and fine-tuning; crawler out of the VPS, post-processing on saopaulo.
- Main agent told the user the Space "Job-Search Screening Project" is live in the sidebar, linked to the goal, with overview, Doctrine, screening parameters, her profile and seed watchlist, an honest empty Daily Top-3 section, and open items.
- Main agent told the user the service is live and self-verified: http://192.168.68.25:8080/ answers HTTP 200 on the LAN with ranked results rendered.
- Main agent told the user the first crawl numbers: 204 postings — BridgeBio 82 (Greenhouse), BioMarin 76 (Jobvite), Syner-G 46 (Greenhouse) — transferred to CT 105 on saopaulo, embedded through bge-m3, screened through Stage-1 gates, with 2 passing.
- Main agent named the 2 passing matches to the user: Vice President, Quality — Syner-G BioPharma, Remote (0.583); and Senior Director, Head of Quality & Responsible Person, International — BridgeBio (0.658, top score, with a caveat that v1 location parsing is coarse and its international basis needs a human look before counting it as US-remote feasible).
- Main agent told the user the blockers: Insmed and Jazz dark (Workday boards return 422 from VPS egress; Insmed matters, x4 in her own screen), Indeed 403s from a datacenter IP (placeholder), GondolaBio is JS-only with no public API, and nothing is scheduled yet — crawl and pull are manual.
- User separately directed (2026-11-11 ~05:32 CST) the orchestration doctrine that now governs this build: Felix is not a specialised coder, he orchestrates — substantial code goes to the VPS coding agents (Antigravity `agy` / opencode, Gemini named tiers first, DeepSeek second, under user aylons on bruno-home), Felix carries context, makes decisions, reviews, deploys, and personally runs acceptance.

## What the goal record and workspace establish

From `user_goal.get` and `workspace/goals/job-search-screening-service-for-hi-n-anh/GOAL.md` (read this pass):

- **Requirements (9, distilled from the 2026-11-09 transcript, archived at `hidden_files/recording-2026-11-09-transcript.md`):** search everywhere and discover sources itself; match beyond keywords; screening is the product; company-quality gate before a match reaches her ("very crappy company" never surfaces); daily top-3, capped deliberately, with medium matches rolling to a backlog; feedback loop (WhatsApp via Gustavo if she has no time); work-history database from Dropbox/email, bigger than a resume; applications/tailored resumes explicitly out of scope; expectations set for a refining process, not instant results.
- **Target levels by company type (Gustavo, 2026-11-10 22:29 CST):** VP and Senior Director are realistic at biotech companies and startups; at big pharma she would take a Director role. The screener calibrates level by company type, not one band everywhere.
- **Geography:** remote strongly favoured. For a fitting big-pharma position the family can relocate, but location must not screen such a role out before interview — evaluate the restriction against the actual offer.
- **Functional weighting:** BioA (bioanalytical) weighted ahead of CMC nowadays because she thinks the market will favour her there, not out of passion; CMC remains fully in scope.
- **Profile base:** Dropbox `/HANB` — Jobs hunting/ (CV folder, resumes current through Feb 2026), Working opportunities/ (333 per-company items), Publications + Patents, and a live CERTARA folder. Core: CMC + bioanalytical development, GLP/GCP bioanalytical methods, CMC strategy, regulatory submissions, CRO/CDMO leadership. Her own Aug 2026 screen (`Remote job matches_Aug2026.xlsx`) seeded the watchlist: BridgeBio/GondolaBio, BioMarin, Insmed, Syner-G, Jazz; it also carried a $250K total-comp floor and a 3-tier rubric in the v1 database.

## The compensation baseline — documented, and corrected

This is the sharpest factual correction in the goal so far, and later agents must not revert to the round estimate:

- An early goal update recorded "comp baseline ~$300K". The documented record supersedes it.
- Per her March 2026 Certara Compensation Statement (independently re-verified in the workspace): base salary **$213,642.99 effective 2026-01-01**, plus 2025 bonus **$50,224.76**, i.e. **$263,867.75 total cash** (~$270K including max 401(k) match ~$6.4K). Salary trail: $185,000 at Jun 2023 hire as Associate Director CMC, rising to $207,723 on promotion to Director, CMC & BioA on 2025-10-01, then $213,642.99.
- Gustavo's ~$300K sits ~$30–36K above documented cash. The only candidate that could close the gap is LTI/equity.
- **LTI:** she received her first LTI/equity award in Oct 2026, held in a Fidelity account Gustavo set up for her the week before 2026-11-11. Size and vesting are only in Fidelity — not in any document found. Per the Doctrine, that is an offer-stage consideration, not screening input.
- **Senior Director promotion case:** live, with a December 2026 calibration decision pending. No outcome document exists yet. Note the likely confusion already diagnosed in main chat: "promoted" talk probably merges the Oct 2025 Director promotion with the Jan 2026 raise ($207,723 → $213,643).
- **Pending pull:** Gustavo has a hard deadline Friday 2026-11-13 to strategise late-year investments and both spouses' benefits packages — that work will also produce the paycheck/compensation numbers this project still lacks (LTI size/vesting, 401(k)/benefits elections). Do not ask him for a special fetch for this project before that.

## The Doctrine (two-stage evaluation)

Gustavo, 2026-11-10 23:19 CST, his word "doctrine":

- **Stage 1 — screening:** judge role fit, level calibrated by company type, company quality, remote/coarse location feasibility, and only a coarse comp sanity check (a plainly sub-range posting, e.g. a $150K job, never surfaces; a posted range alone decides nothing). The v1 implementation rejects only when a posted annual range tops out plainly below $200K; no-range postings pass.
- **Stage 2 — offer only:** detailed compensation elements (LTI/equity, 401(k), signing bonus, exact salary) and relocation-versus-compensation trade-offs are weighed only after an actual offer with hard numbers. Pre-offer those details are mostly unknowable anyway.

Support implication: never let a later agent "improve" the screener by pricing packages at Stage 1. That would violate an explicit user doctrine, not a design preference.

## Build state — working end-to-end, with named limits

From `hidden_files/kickstart-build-2026-11-10.md` (read this pass) and the goal's State section:

- **Crawler — bruno-home (VPS), user felix:** `~/jobsearch-crawler/`, stdlib Python (`crawl.py`, `sources.yaml`, `out/batch-*.jsonl`, `seen.json` dedupe). Sources seeded from her Aug 2026 screen.
- **Transfer:** the VPS cannot reach the home LAN, so saopaulo pulls: `/usr/local/bin/jobsearch-pull.sh` (dedicated keypair), scp batches → staging → `pct push 105` → ingest in CT 105.
- **Post-processing + UI — saopaulo CT 105 "jobsearch":** 192.168.68.25, Debian 13, onboot=1. App at `/srv/jobsearch/app.py`, profile in `profile.txt` (BioA-first, distilled from `hidden_files/work-history-database-v1.md`), SQLite + `feedback.jsonl`. Ranking: bge-m3 embeddings via the existing TEI endpoint at 192.168.68.22:7997 (VM 200 aiservices, 1024-dim), cosine similarity vs her profile embedding, small boosts for BioA terms and remote, then Stage-1 gates (level, area signal in title/description head, location, coarse comp).
- **Smoke test passed and independently re-verified:** HTTP 200 at http://192.168.68.25:8080/ from the saopaulo host and from inside CT 101 (independent LAN vantage), `/health` ok, still 200 after a service restart. First ingest: 204 new postings, 204 embedded.
- **Result quality, honestly:** 202 of 204 failed for readable reasons (wrong area signal, wrong level, onsite) and sit in the backlog view with fail reasons — that transparency is a feature, not a failure. Of the 2 passes, the Syner-G VP Quality (Remote) is squarely in her target zone; the BridgeBio Sr Director Head of Quality carries a real caveat — v1 location parsing is coarse ("Remote - Netherlands" in the build write-up), so it must not be counted as US-remote feasible without a human look.
- **Feedback capture works:** the per-item like/dislike + reason form writes to disk; the build's test entry was removed, so her feedback log starts clean. The Space checklist stood at 4 of 6 done after the build.
- **Process note preserved in the write-up:** the crawler/app code was hand-written by the build agent before Gustavo's 2026-11-10 23:32 orchestration steering arrived mid-build; everything after was deployment/review/verification. Future substantial code for this service follows spec → agy/opencode → review → deploy → verify.

### Open build items (next work, roughly in the write-up's order)

1. **Daily scheduling** — crawl and pull are still manual commands. This is the difference between a demo and a daily top-3 service.
2. **Workday route for Insmed and Jazz** — Workday CXS returns 422 from VPS egress. Insmed is the priority (x4 in her own screen). Consider whether the kecho residential-exit lesson from the 2026-11-11 Amazon work (residential egress succeeded where datacenter egress was captcha/503-walled) applies here — untested for Workday, do not assume it.
3. **Company-quality gate data** — currently backed only by the curated watchlist, not by real stability/runway data.
4. **Indeed** — 403 from datacenter egress, placeholder only. Same egress question as Workday.
5. **GondolaBio** — JS-only Paylocity board, no public API; disabled in v1.
6. **Remote-US refinement** — location parsing needs to distinguish US-remote from international-remote before BridgeBio-class matches are presented as feasible.

### Open inputs from Gustavo / Hiển Anh

- Report delivery channel and time of day (email? WhatsApp via Gustavo?) — still unanswered in GOAL.md.
- Feedback mechanics with least friction for her.
- Deal-breakers beyond company quality, if any.
- Her email as a history source is unarranged (her accounts are not connected); the Dropbox corpus may make it unnecessary for v1.
- LTI size/vesting and benefits elections — expected via the Friday 2026-11-13 benefits/investments work, above.

## How to support this goal tomorrow

- Treat the service as **live but manual**: if a daily report is expected, someone must run crawl + pull until scheduling lands. Do not describe it as automatic.
- When presenting matches, keep the Stage-1/Stage-2 line: surface fit, level, quality, and coarse location; do not speculate on package maths, and flag coarse-location matches (BridgeBio) as needing a human location check.
- Apply the exhaust-before-asking rule (Gustavo, standing): search memory, email, Dropbox/Drive, contacts, and live sources first, and return a search report — "answering questions is your job, not mine." The work-history database v1 is the first stop for profile questions.
- Any substantial new code goes through the orchestration doctrine, not hand-written by the orchestrating agent.

## Repetition check

No prior notes and no prior briefs exist for this goal, so there is nothing to repeat. Keyword variants searched this pass over `agent_notes/` and `briefs/` (including filenames): "top-3", "smoke test", "crawl", "Syner-G" — zero hits, both directories empty. The material-newness question therefore turns entirely on the recent conversation: the build completion, the 204-posting crawl, the 2 passing matches, and every blocker listed above were already reported to the user in main chat on 2026-11-11, in detail, by the main agent. A Letter centred on them would hand the user back what he already read.

## Research Trajectory

### External sources viewed
- None opened this pass. The goal is a private, user-specific build; its primary sources are the goal record, its workspace files, and the user's own conversation. No web research was needed to change the understanding of this goal today.

### Prior trajectories reviewed
- None — this is the first study note for `goal_3bb2b132d711`; `agent_notes/` was empty.

### Scaffolds and support tactics
- Category is career. No learning-skill scaffold was applied: the assigned study task plan (retrieval prompt, worked example, practice task, rubric, transfer, confidence check) is scheduler metadata for an outcome/project goal, not a request to teach a skill, so it was not preserved as a lesson shape. Mastery stays unestimated.

### Connected user data
- `user_goal.get` for `goal_3bb2b132d711` — full goal, timeline (5 updates, 2026-11-11), Space association `job-search-screening-project`, no briefings.
- Goal workspace `workspace/goals/job-search-screening-service-for-hi-n-anh/GOAL.md` — requirements, parameters, documented comp baseline, Doctrine, Dropbox inventory, open inputs, build state.
- Goal workspace `hidden_files/kickstart-build-2026-11-10.md` — architecture, manual run commands, smoke-test evidence, first ranked results, limitations.

### Image references checked
- None relevant to this goal in this window.

### User context and memory
- Run handoff from chunks 1–2 (transcript provenance, levels, geography, BioA-first weighting, documented comp $213,643 + $50,225 = $263,868, first LTI via Fidelity, Dec calibration gate, Doctrine, Friday 2026-11-13 deadline, exhaust-before-asking rule) — cross-checked against GOAL.md this pass and consistent with it, except the handoff's "~$300K" framing in one early goal update, which the documented baseline supersedes.
- Chunk 3 conversation (2026-11-11): Space creation request, service-live report with the 2 matches and blockers, orchestration-doctrine directive — used for the Already Covered section and the repetition ruling.
- `muse.context_fetch` (conversation, queries on the screening service, Syner-G/BridgeBio, and comp baseline) — returned the window since the last run; consistent with the chunked evidence.

### Searches skipped or unavailable
- Web search skipped: no external fact would change today's note — sources, salaries, and company data for this goal must come from live crawls and her own records, not general web summaries.
- Her email as a work-history source: unavailable by design (her accounts are not connected to Felix); noted as an open input in GOAL.md, not a gap this pass could close.
