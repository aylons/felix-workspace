# Study Notes - 2026-10-06 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-07T01:29:27Z -->

Fifth study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and not preserved here, same as the four prior passes. The delta today is small and negative-space: seven logged sweep reports in the window, all silent. This note records what stayed quiet, what the bridge outage touched, and what remains open.

## Goal state (2026-10-06)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Briefing history: still none — `briefs/` is empty; no Letter has ever gone out for this goal.
- Watch cadence (per GOAL.md, unchanged): Felix's 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi); eBay runs as live Scout-daemon sweeps on Gustavo's VPS with hits returning via the Faifo intake as tier-2 Telegram cards; Mercari/OfferUp get one browser sweep per calendar day. The read-only rule stands: never message sellers, bid, or buy.
- Gates (unchanged, from GOAL.md): delivered ceilings SFF $110 (16GB+ required to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC needs a low-profile bracket, no Broadcom/Mellanox/Realtek.
- Seen list: 288 entries in `hidden_files/sff-nic-seen.json` (up from 255 at the 2026-10-05 18:51 CDT sweep).

## What changed today

**1. Seven sweep reports logged in the window, all silent (2026-10-05 21:51 CDT → 2026-10-06 18:51 CDT).** Each ran 7–10 rotated FB Marketplace queries around Chicago; every SFF hit was already seen or rejected (wrong generation, MT towers, over-ceiling, search noise), and the i350-T2/T4 and i226-V queries returned genuine zero results all day. Per the stay-silent rule nothing went to main chat. Evidence: goal timeline updates `goal_update_d6cd4b91d89c` through `goal_update_961e3bcb72f0`; `memory/2026-10-06.md#L29` (00:51 run), `#L299` (09:51), `#L462` (15:51).

**2. One new 8th-gen box, one familiar pattern.** The 18:51 CDT sweep surfaced an HP ProDesk i5-8500 at $100 — it failed the $70 deal line. That is the second $100 8th-gen box in the record alongside the watched HP EliteDesk 800 G4 (i5-8500, 8GB, Chesterton IN, $100, unchanged). Observation to carry: local 8th-gen SFF boxes keep getting listed at $100 — persistently $30 over Gustavo's line. The line is reachable only via price drops or pickup-leg listings; the Chesterton box stays on price-drop watch.

**3. The bridge 401 outage touched the hunt's his-side legs (~18:00–19:00 CDT).** The bridge began rejecting polls around 18:08 CDT (main chat 2026-10-06T23:08:12Z) and the migration to the rotated token completed ~19:00 CDT (2026-10-07T00:00:30Z). During that window the Scout eBay sweeps and Faifo intake — both on Gustavo's side via the bridge — could neither deliver hits nor receive source jobs. No evidence any Scout hits were actually lost; the 18:51 CDT FB sweep ran inside that window and is bridge-independent, so the hunt's own legs stayed healthy. Open check for the next pass: whether a Scout eBay cycle ran through the outage window or its results are still pending.

**4. Open threads from 2026-10-05, unchanged.** The reason for the $13.99 i350-T4 veto is still unknown (`memory/2026-10-05.md#L872`); the Dell 0T34F4 at $29 is still the next NIC candidate and still not purchased; the eBay local-pickup leg was routed to the system developer on 2026-10-05 (`memory/2026-10-05.md#L889`; GOAL.md) with no status update today; the read-only vs first-touch-contact tension is still unresolved. None of these appeared in main chat today.

## What to monitor / do next

- Whether the Scout eBay leg resumed normally after the ~19:00 CDT migration — any hit gap around 18:00–19:00 CDT deserves a re-sweep check next pass.
- The system_developer local-pickup leg: its first results are still the most likely source of a real $70-or-under box; no progress signal today.
- The $13.99 i350 veto reason — still the missing counterfeit/appearance filter for all future NIC flags; don't re-pitch it blind.
- If the Dell 0T34F4 $29 card gets bought or rejected, the NIC half of this goal closes; the box half stays a patience game.
- Calibration carried from 2026-10-05: Gustavo's gates sit well below the visible SFF market ($150–280 vs $110 ceiling) — that's his never-overpay discipline, not a misconfiguration.

## Already Covered in Main Chat

- None found. Today's main-chat conversation held nothing about this hunt — it covered only the bridge 401 outage and the token-rotation migration (~18:08–19:00 CDT), which is transport for this goal's eBay/Faifo legs, not hunt content, and the user already read it.

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. The goal's evidence base today is the goal timeline, the daily memory log, and main chat. The market read from the 2026-10-05 pass is one day old and needed no refresh.
- *Prior trajectories reviewed:* the 2026-10-05 note in full (pipeline restructure, shipping fix, live-sweep results, local-pickup leg, infra plan, watch item, veto); the 2026-10-02/10-03/10-04 notes' gates and sweep history checked by reference via the repetition search below. GOAL.md re-read for gates and plan.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal, per all prior passes.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own state was read via `user_goal.get` (full timeline through 2026-10-06T23:58:03Z) and the seen-list JSON (288 entries).
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 30+ timeline entries, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch.", briefings: none); `muse.context_fetch` (conversation) — only the bridge-outage exchange; memory_search hits in `memory/2026-10-06.md` (#L29, #L299, #L462: today's sweeps) and `memory/2026-10-05.md` (#L872 veto, #L873 pending decision, #L889 pickup-leg routing); MEMORY.md and the alignment synthesis for gates and standing prefs.
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` (same as the 2026-10-03 and 2026-10-05 passes); no web search — no external fact was needed today.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `no qualif|no new qualif|silent|sweep.*nothing|nothing qualif`, (2) `bridge|faifo|scout|outage|401|token`, (3) `price.?drop|watch.*list|EliteDesk 800 G4|ProDesk|deal line|deal cutoff`, (4) `veto|13\.99|0T34F4|bought|purchase|buy` — all hits landed only in the four prior notes; `briefs/` is empty, so no Letter has ever gone out. Every overlapping hit was read before ruling; none cover today's would-be topic (seven silent sweeps plus a bridge-outage window), and the standing state they record is exactly what today re-confirms.
