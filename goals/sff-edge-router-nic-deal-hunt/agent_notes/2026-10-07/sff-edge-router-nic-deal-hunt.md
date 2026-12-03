# Study Notes - 2026-10-07 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-08T01:09:54Z -->

Sixth study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). The selection trigger is `in_study`, and the current study task plan names teach mode at the novice band with the learning-science outputs as required study outputs. The 2026-10-06 pass treated that plan as scheduler metadata for an ordinary life goal; this pass instead carries it, because the run's assignment lists `prerequisite_check`, `retrieval_prompt`, `worked_example`, `practice_task`, `feedback_rubric`, `transfer_challenge`, `confidence_check`, and `next_review` as required study outputs, and STUDYING.md's next retrieval prompt assumes the teaching shape. The target skill is the evaluation discipline itself: turning a raw marketplace listing into a pass/fail/watch verdict against Gustavo's delivered-price gates and compatibility rules. No numeric mastery estimate is made — fewer than three observed performances exist, and the evidence label for this pass is tentative.

## Goal state (2026-10-07)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Briefing history: none — `briefs/` is still empty; no Letter has ever gone out for this goal.
- Gates (unchanged, from GOAL.md): delivered ceilings SFF $110 (16GB+ required to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC needs low-profile bracket, no Broadcom/Mellanox/Realtek. Read-only: never message sellers, bid, or buy. Gustavo's refinements: spare drive on hand so disk/SSD in a listing is worthless; prefers better CPU over more RAM; workload = Proxmox host (OPNsense VM + infra LXC sidecars).
- Watch cadence (per GOAL.md, unchanged): Felix's 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi); eBay runs as live Scout-daemon sweeps on Gustavo's VPS with hits returning via the Faifo intake as tier-2 Telegram cards; Mercari/OfferUp get one browser sweep per calendar day.
- Seen list: 328 entries in `hidden_files/sff-nic-seen.json` (up from 288 at the 2026-10-06 pass).

## What changed today

**1. Seven FB sweeps in the window, all silent (2026-10-07 00:51 → 18:51 CDT).** Runs at 00:51, 03:51, 06:51, 09:51, 12:51, 15:51, and 18:51 CDT, each with 8–10 rotated queries around Chicago; every SFF hit was already seen and spec-rejected (wrong generation, MT towers, Mini, over ceiling, search noise), and the i350-T2/T4 and i226-V queries returned zero results for several consecutive runs. The only NIC silicon surfaced was noise or rejects: a mislabeled StarTech i350 card at $120 in Racine (03:51, over the $28 cap) and the known $100 X550 10GbE in Bolingbrook (10G, wrong silicon). Per the stay-silent rule nothing went to main chat. Evidence: goal timeline updates `goal_update_5d5abaaa3032` through `goal_update_85a504b76ffd`; `memory/2026-10-07.md` #L52 (00:51), #L143 (03:51), #L230 (06:51), #L322 (09:51), #L400 (12:51), #L505 (15:51), #L612 (18:51).

**2. The watched $100 EliteDesk 800 G4 still hasn't moved.** The HP EliteDesk 800 G4 SFF (i5-8500, 8GB, $100, Chesterton IN) sits $30 over the $70 deal line, unchanged across all seven sweeps today. Standing pattern from the 2026-10-06 note holds: local 8th-gen SFF boxes keep listing at $100, persistently $30 over Gustavo's line. Note Gustavo already rejected this unit as bad value once (`memory/2026-10-05.md#L1011`) — it is on price-drop watch, not on re-offer.

**3. No Scout eBay hits surfaced today.** The eBay leg has run on Gustavo's VPS Scout daemon since 2026-10-05, with hits returning via the Faifo intake. Nothing arrived via that path in this window. The 2026-10-06 note left an open check on whether the bridge 401 outage (~18:00–19:00 CDT on 2026-10-06) swallowed any Scout cycle; that check is still open — no lost-hit report and no post-migration hit log have appeared. The bridge token migration completed and the poller verified working (`memory/2026-10-07.md#L18`), so transport is healthy; the question is only whether a Scout run ever fired through the outage.

**4. Open threads, all unchanged.** The reason for Gustavo's "Not that one" on the $13.99 i350-T4 (eBay 326689560367) is still unknown — the missing counterfeit/appearance filter for all future NIC flags. The Dell 0T34F4 low-profile card at $29 is still the next NIC candidate and still not purchased. The eBay local-pickup leg routed to system_developer on 2026-10-05 (the scope that would turn $65–70 item prices into real deals at zero shipping) has no status update today. Mercari is still Cloudflare-blocked; the daily Mercari/OfferUp leg ran once at 00:27 CDT with nothing qualifying.

## Study task plan — SFF edge router + NIC deal hunt (teach, novice band)

### Prerequisite check

Prerequisites in place: the full spec and gates live in GOAL.md; the seen list (328 entries) dedupes sweeps; the 3h FB cron plus Scout/Faifo eBay leg plus daily Mercari/OfferUp leg give full coverage; the read-only and report-only-qualifiers rules are settled. **The first gap to close: the $13.99 i350-T4 veto reason is still unknown.** Without it, every future NIC flag risks the same silent rejection — a counterfeit/appearance filter can't be learned from a "Not that one" with no explanation. Second gap: the system_developer local-pickup leg has no status; it is the most likely source of a genuine ≤$70 box, so its silence should be treated as missing capability, not missing deals.

### Retrieval prompt

From memory, state the core idea of SFF edge router + NIC deal hunt in your own words, then check it against the worked example: the goal is to land a used 8th–10th gen Intel SFF desktop plus a genuine low-profile Intel NIC at shipping-inclusive delivered totals under hard gates — $70 deal line for 8th/9th-gen boxes ($110 ceiling), NIC caps $28–$38 — with spec-first filtering (no F/KF, no 6th/7th gen, no Micro/MT, no locked BIOS, Intel-only silicon) and a read-only, report-only-qualifiers posture.

### Worked example

Listing: HP EliteDesk 800 G4 SFF, i5-8500, 8GB, $100, Chesterton IN (the watched unit).

- **Step 1 — Identify platform generation:** EliteDesk 800 G4 = 8th-gen platform. Allowed band is 8th–10th gen Intel → generation check passes.
- **Step 2 — Check CPU:** i5-8500. Not an F or KF suffix, not AMD → CPU check passes.
- **Step 3 — Check form factor:** SFF. Allowed; Micro/Tiny/USFF and MT towers are excluded → form factor passes.
- **Step 4 — Check RAM against the >$90 rule:** 8GB. The $110 ceiling allows units over $90 only with 16GB+ → the price point is weak on RAM (Gustavo also prefers better CPU over more RAM, and he has a spare drive, so storage/RAM specs weigh little).
- **Step 5 — Apply the delivered-price gates:** FB local pickup, so $100 is the delivered total. $110 hard ceiling → passes. Deal line for 8th/9th gen is ≤$70 → $100 fails the deal line by $30.
- **Verdict:** compatible but over the deal line → price-drop watch, never re-offered (Gustavo already rejected it as bad value once).

### Practice task

Classify one listing, in one line per gate, then give the verdict: "HP ProDesk 600 G5 SFF, i5-9500, 16GB RAM, 256GB SSD, $85, pickup in Skokie." Expected answer: 9th-gen ✓; i5-9500 ✓ (no F/KF); SFF ✓; 16GB satisfies the >$90 rule; delivered $85 ≤ $110 ceiling ✓; but $85 > $70 deal line ✗ → verdict: watch-list, not a reportable qualifier. Immediate feedback after each step: the common novice slip is reporting on ceiling-pass alone; the deal line is the actual bar.

### Feedback rubric

Stay task- and process-focused. Name what the verdict got right (generation, CPU suffix check, form-factor check — these are the cheap disqualifiers that should be evaluated first). Then name the one most useful next adjustment — typically: check the deal line before the ceiling, because the deal line is the binding constraint, or: treat $85 with 16GB as watch material rather than a qualifier. No praise, no shame, no overload: one correct thing, one adjustment, then the next listing.

### Transfer challenge

Apply the same delivered-total, spec-first discipline to the thermostat hunt: before flagging any Venstar or T6 Pro Z-Wave listing, compute shipping-inclusive delivered price against the $100 total budget and check the control-authority requirement (heat-source visibility + remotely writable staging) — the same two-step pattern of gate-then-spec that the SFF evaluation uses.

### Confidence check

After retrieval, ask the user to rate confidence in the SFF/NIC evaluation discipline (1–5) and compare it to actual verdict accuracy on the practice task. A high rating with a wrong verdict flags the ceiling-vs-deal-line confusion as the specific thing to drill.

### Next review

2026-10-09T01:09:54Z (assignment-specified).

### Evidence strength and uncertainty

Tentative. Seven silent FB sweeps are solid negative evidence for the local pickup-radius market, but the eBay leg is unobservable from this side — "no hits" there could mean no deals or no runs. The market read (8th-gen SFF trades $65–70 item price, shipping is the blocker; local $100 listings persist $30 over the line) is stable across the 2026-10-05, 2026-10-06, and today's passes. The single biggest uncertainty is not market-side but filter-side: the unexplained $13.99 NIC veto.

## Already Covered in Main Chat

- None found. Today's main-chat conversation held nothing about this hunt — it covered only the purge-loop AliExpress cart (Gleco probe SuperDeals timing flag from the assistant at 2026-10-07T05:15:28Z, Gustavo's "Bought most of the Aliexpress cart and actually pop put some extra probes" at 2026-10-07T17:45:24Z, and the assistant's follow-up asking probe count and cart leftovers at 2026-10-07T23:55:34Z). The user already read all of it.

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. Today's evidence base is the goal timeline, the daily memory log, GOAL.md, and main chat. The market read from the 2026-10-05/10-06 passes needed no refresh; the 2026-10-07 sweeps' run READMEs were summarized in memory and needed no re-open.
- *Prior trajectories reviewed:* the 2026-10-06 note in full (gates, silent sweeps, bridge-outage window, open threads, the shift away from the teaching shape); the 2026-10-02/10-03/10-04/10-05 notes' gates and sweep history checked by reference. GOAL.md re-read for gates, plan, and Gustavo's CPU-over-RAM / spare-drive refinements.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The per-tactic boundary is moot — the step's own instruction set governs this note. This pass departs from the 2026-10-06 pass by carrying the study task plan's teaching shape, because the run assignment lists the learning-science outputs as required; future passes should re-check whether the assignment still requires them.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own state was read via `user_goal.get` (full timeline through 2026-10-07T23:54:19Z; `briefings: []`) and the seen-list count from today's memory log (328 entries).
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 40+ timeline entries, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch.", briefings: none); `muse.context_fetch` (conversation) — only the purge-loop probe exchange; memory_search hits in `memory/2026-10-07.md` (seven sweeps, #L52–#L633), `memory/2026-10-05.md` (#L872 veto, #L873/#L889/#L893 local-pickup routing, #L829 pickup-leg analysis, #L1011 G4 rejection), `memory/2026-10-06.md` (sweeps #L29–#L462, bridge outage note); MEMORY.md and the alignment synthesis for gates and standing prefs.
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` on prior passes for this goal family, and no fleet query was available this turn; no web search — no external fact was needed today.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `zero qualifiers|no qualifiers|silent|sweep.*nothing|nothing qualifying`, (2) `EliteDesk 800 G4|price.?drop|watch.*list|deal line|deal cutoff`, (3) `NIC.*empty|i350.*zero|zero results|no genuine`, (4) `local pickup|local-pickup|0T34F4|veto|13\.99` — all hits landed only in the five prior notes; `briefs/` is empty, so no Letter has ever gone out. Every overlapping hit was read before ruling; none cover anything beyond today's standing state (silent sweeps, $100 watch item, empty NIC leg), which today only re-confirms.
