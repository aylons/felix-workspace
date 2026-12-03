# Study Notes - 2026-11-16 - Daily news digest — Reddit and neighborhood Facebook
<!-- studying-run-start: 2026-11-16T20:06:35Z -->

## Summary

This is a brand-new habit goal, created and designed on Monday, November 16, 2026, with its first run scheduled for Tuesday, November 17, 2026 at about 06:24 America/Chicago. There are no prior study notes and no prior briefs for this goal. Everything material about the design was settled in main chat on November 16 itself, so this note preserves that design for the next agent rather than presenting it as a new discovery.

The goal is not a skill Gustavo is learning. It is a filtering system Gustavo asked Félix to run for him: Félix reads his Reddit communities and his Uptown-area Facebook neighborhood discussion groups each morning and delivers one compact digest, so Gustavo does not need to open either platform compulsively.

## Already Covered in Main Chat

- Gustavo said his Reddit use has gotten a little better but persists, driven partly by fear of missing out (FOMO), and proposed Félix monitor Reddit for news, events, and things that may affect him directly.
- Gustavo added engineering and AI explicitly: covering them "removes one excuse to use Reddit."
- Gustavo stated the widening principle: with Félix filtering, intake can widen while the signal-to-noise ratio stays good or improves.
- Gustavo approved the design on November 16 and said to start the daily run as a goal, adding "This is not that critical for us to be doing tests" — no trial run.
- The main agent checked Gustavo's hunch that Uptown Uncensored is right-wing/propaganda and told him the hunch does not hold on the sampled evidence.
- The main agent reported the Facebook group join outcomes, the pending groups, and the feed-hygiene changes (favorites vs. unfollow-but-stay-member).
- The main agent told Gustavo the first digest will arrive Tuesday, November 17, 2026 at about 06:24 in the main chat.

## What the user is trying to protect

- Attention and time for work and family. The goal record (`goal_59f7b8f99499`, created 2026-11-16T16:01:11Z) frames the value as: "Protects his attention and time for work and family while keeping him genuinely informed about his neighborhood and interests."
- A credible "nothing worth your time today" is a success outcome, not a failure. Padding a digest to look productive would defeat the purpose and re-create the FOMO loop.
- Reviewing his Reddit history to build a better profile of his interests and opinions was part of his original proposal; the v1 design instead encodes his interests as explicit source bands (see below), which is the part that has actually been built.

## Design as settled on 2026-11-16

Sources, selection, and delivery are encoded in two durable places, which are the authoritative references for the next agent:

- Goal workspace `GOAL.md`: `workspace/goals/daily-news-digest-reddit-and-neighborhood-facebook/GOAL.md`
- Daily cron definition: `workspace/goals/daily-news-digest-reddit-and-neighborhood-facebook/crons/daily/daily-news-digest__daily@06:24:00_user_current.md` — job `daily-news-digest`, daily at 06:24 in the user's timezone, delivering to the main chat.

### Facebook sources (15 groups)

Core six: Uptown (Chicago) Community Discussions, Uptown Uncensored, NUNA (North Uptown Neighbors Association), Ainslie Winmore Block Club, Uptown (Buena Park) Chicago, Uptown Parents – Chicago.

Nine expansion joins approved November 16: Magnolia Malden Block Club, Uptown Neighborhood Watch, Buena Park Neighbors Community, Sheridan Park Neighbors, Andersonville News & Discourse, Edgewater Neighbors, Edgewater Neighborhood News, Ravenswood Online Community, Lincoln Square.

Join outcomes reported in main chat on November 16:

- Joined outright: Magnolia Malden, Sheridan Park, Edgewater Neighborhood News, Lincoln Square.
- Pending admin approval: Uptown Neighborhood Watch, Andersonville, Edgewater Neighbors, Ravenswood.
- Buena Park Neighbors Community: an initial attempt was withdrawn after it demanded Buena Park cross streets; a retry was sent honestly with Gustavo's real Argyle & Kenmore (Uptown) cross streets plus "just north of Buena Park, spend a lot of time there" — pending. This follows his gatekeeping rule: never claim a false residence to defeat a residence gate.

The cron worker reads only groups where Gustavo is an active member and skips pending groups silently.

Feed hygiene applied November 16: favorites = Ainslie Winmore, Community Discussions, NUNA, Sheridan Park, Magnolia Malden; unfollow-but-stay-member = Uncensored, the Buena Park group, Uptown Parents, Edgewater News, Lincoln Square. The digest still reads the unfollowed groups; the hygiene only cleans his personal feed if he opens Facebook himself.

### Reddit sources (bands in the cron body)

- Core local first: r/chicago, r/AskChicago, r/chicagofood, r/chibike, r/ChicagoSuburbs, r/illinois
- Urbanism/transit, engineering (FPGA, DSP, ECE, ElectricalEngineering, chipdesign, GNURadio, KiCad, etc.), AI/agents (including MuseAgent, GeminiAI, google_antigravity), home/Home Assistant, parenting, running, Brazil/languages, and light flavor.
- Deal/rebate/churning subreddits are excluded — other watches own them.

### Selection and claim care

- Prioritize: (1) news/events affecting Uptown, Edgewater, and Andersonville directly — safety, CTA and street changes, closures, city services, new openings; (2) family-fit events and things to do; (3) the best few posts from the interest bands.
- Cap about 12 items, one line each, source-labeled, with a link.
- Sections only when they have content: **Affects you directly** / **Events & things to do** / **Your interests**.
- Material factual claims need a second source before being stated as fact; otherwise phrase as "reported in X, unverified." This applies to every source, neighborhood-watch groups especially.
- Skip buy/sell/free listings (a separate Facebook deal watch owns those), routine lost-pet posts unless on his immediate blocks, service ads, and housing listings.
- Not in v1: real-time alerts. A possible phase 2 would use the existing 30-minute Facebook monitor.

### Geography anchors (Gustavo's own corrections, November 16)

- His pocket is Ainslie Winmore — he corrected an earlier Magnolia Malden assumption.
- Sheridan Park Neighbors is very close, closer than Magnolia Malden.
- Buena Park and Edgewater: "we go there." Leo's school (AMA Andersonville) is in Andersonville.
- Ravenswood matters for the next few years (Lycée area).
- Lincoln Square is farther but a fun/leisure destination — expect events value, tolerate noise.
- Default cross streets for his area: Argyle & Kenmore.

## The Uptown Uncensored check — a worked example of the claim-care rule

Gustavo suspected Uptown Uncensored might be right-wing/propaganda. The main agent sampled the 60 most recent posts (mid-June to November 13, 2026) and reported on November 16:

- About 45 were plain neighborhood posts and about 5 were local civic posts described as neutral.
- Zero national partisan posts were found; searches for Democrat/Republican/MAGA in the group's history returned nothing.
- The most-shared source was Block Club Chicago; the top political post (73 reactions) was supportive of a neighbor whose husband was taken by ICE.
- Caveat given to Gustavo: 10 of the 60 posts were image-only and unread.

Conclusion recorded in the goal and cron: the hunch does not hold, the special propaganda protocol was dropped, and Uncensored gets the same general fact-check care as every other source. This matters for support: do not reintroduce a special suspicion of this group without new evidence, and do apply the second-source rule uniformly.

## What Muse should notice, prepare, or avoid next

- First real test is the Tuesday, November 17, 2026 digest itself. Watch for: whether pending groups returned content or were correctly skipped, whether Reddit was reachable, and whether Gustavo reacts to length, selection, or a "nothing worth your time" outcome. His feedback on the first few digests is the calibration signal; there is no separate mastery or performance record for this habit yet.
- Do not pad. If nothing clears the bar, the correct digest is the one-line "nothing worth your time today" form in the cron body.
- Keep this digest separate from the Facebook buy/sell/free deal digest and its FAST alerts — different goal, different sources, different purpose. Neighborhood discussion groups here are for news/events/affects-you items, not deals.
- If a pending join is approved or rejected, update the goal's setup notes and the favorites/unfollow tiers accordingly; Gustavo can move groups between tiers at any time.
- Unknowns that remain: which pending groups will be approved and when; whether Gustavo's Reddit-history-based interest profiling (part of his original proposal) should become a later phase beyond the band list; and whether a phase-2 real-time alert layer is wanted. Learn these from his reactions to the first digests rather than by interrogating him in advance.

## Repetition search

Searched the goal's own prior notes and briefs for variants of today's topic — "reddit", "news digest", "neighborhood facebook", "FOMO" — over `workspace/goals/daily-news-digest-reddit-and-neighborhood-facebook/agent_notes/` and `workspace/goals/daily-news-digest-reddit-and-neighborhood-facebook/briefs/`, including filenames. Both directories are empty: this goal was created on November 16, 2026 and has no prior notes, no prior briefs, and no briefing history on the `user_goal.get` view. The absence of a prior brief does not make today's material new to the user, because the entire design was settled with him in main chat on November 16 (see Already Covered above).

## Research Trajectory

### External sources viewed
- None. No web search was needed: the goal was created today, its design is fully recorded in its own workspace files, and the only external check in the record (the Uptown Uncensored sample) was performed and reported by the main agent in main chat on November 16, 2026.

### Prior trajectories reviewed
- None — there are no prior study notes for this goal.

### Scaffolds and support tactics
- The assignment carried a teach-mode task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review 2026-11-17T20:06:35Z). This goal is a habit/system Gustavo commissioned, not a skill he is learning, so the plan was treated as scheduler metadata per the study instructions; no lesson, practice task, or mastery estimate was fabricated. Mastery remains unestimated.

### Connected user data
- Goal record via `user_goal.get` for `goal_59f7b8f99499`: active, category productivity, created 2026-11-16T16:01:11Z, current state "Design approved Nov 16; daily run starts Tue Nov 17 — group joins in flight, digest job being set up," one cron association (`daily-news-digest`), no briefings.
- Goal workspace listing and files read directly: `GOAL.md` (setup notes, geography anchors, Uncensored check summary, feed-hygiene follow-on) and the daily cron definition (full source lists with group IDs, selection rules, claim care, and format).

### Image references checked
- None relevant to this goal.

### User context and memory
- Run handoff from earlier chunks summarizing the November 16 main-chat design session: FOMO motive, engineering/AI inclusion, widening principle, Uncensored sample results, join outcomes, feed hygiene, "Start the daily run… not that critical for us to be doing tests" instruction, and the scheduled first digest on Tuesday, November 17, 2026.
- Standing memory: Reddit + Facebook neighborhood digest entry (November 16) noting the dedicated-thread origin and that no recurring design was decided before today's design session superseded it; gatekeeping-questions rule (answer routine join questions honestly, never claim a false residence); Argyle & Kenmore as default cross streets.
- Recent conversation fetched via `muse.context_fetch` (conversation category) for the window since 2026-11-15T19:59:39Z; the digest design detail in it is carried in the handoff summary above.

### Searches skipped or unavailable
- Web search skipped deliberately: no fast-moving external fact would change the note — the digest has not run yet, and its sources, rules, and schedule are all in the goal's own files.
- Reddit history profiling skipped: Gustavo proposed it, but v1 was built from explicit bands instead; flagging it as a possible later phase is more accurate than mining his history in this study pass.
