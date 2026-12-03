# Study Notes - 2026-10-08 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-09T01:24:36Z -->

Seventh study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and not preserved here (same as the 2026-10-06 pass and the step's standing instruction for non-learning goals). The delta today is negative space again: seven logged sweep reports, all silent, plus a pipeline confirmation that already reached main chat.

## Goal state (2026-10-08)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Briefing history: still none — `briefs/` is empty; no Letter has ever gone out for this goal.
- Gates (unchanged, from GOAL.md): delivered ceilings SFF $110 (16GB+ required to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC needs a low-profile bracket, no Broadcom/Mellanox/Realtek. Read-only: never message sellers, bid, or buy. Gustavo's refinements (2026-10-05): spare drive on hand so disk/SSD in a listing is worthless; prefers better CPU over more RAM; workload = Proxmox host (OPNsense VM + infra LXC sidecars).
- Watch cadence (per the cron definition and GOAL.md, unchanged since 2026-10-05): Felix's 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi) and runs the Mercari/OfferUp leg once per calendar day; the eBay leg runs on Gustavo's VPS Scout daemon, with hits returning via the Faifo intake as tier-2 candidates.
- Seen list: 376 entries in `hidden_files/sff-nic-seen.json` (up from 328 at the 2026-10-07 pass).

## What changed today

**1. Seven FB sweeps in the window, all silent (2026-10-08 00:55 → 18:51 CDT).** Runs at 00:55, 03:55, 06:51, 09:51, 12:51, 15:51, and 18:51 CDT; each ran 8–14 rotated FB Marketplace queries around Chicago (37–67 listings per run). Every SFF hit was already seen or rejected (wrong generation, MT towers, Mini/Micro/AIO, over-ceiling, search noise). Per the stay-silent rule nothing went to main chat. Evidence: goal timeline updates `goal_update_c6f1afdbc3f6` through `goal_update_eb8b8a3016ee`; `memory/2026-10-08.md` #L32 (00:55), #L136 (03:55), #L217 (06:51), #L325 (09:51), #L425 (12:51), #L533 (15:51), #L671 (18:51).

**2. The FB NIC market stays dry.** The i350-T2/T4, Intel i226, and low-profile-NIC queries returned zero genuine results across all seven sweeps today; "low profile NIC" hits were furniture/tires/airmover noise. This is now a week-long pattern since the goal's creation.

**3. The watched $100 EliteDesk 800 G4 still hasn't moved.** HP EliteDesk 800 G4 SFF (i5-8500, 8GB, 500GB SSD, Chesterton IN, listing id 1067118556127329) sits at $100 — $30 over the $70 deal line — unchanged across all seven sweeps. Standing pattern holds: local 8th-gen SFF boxes keep listing at $100, persistently $30 over the line. Gustavo already rejected this unit as bad value once (`memory/2026-10-05.md#L1011`); it is on price-drop watch, never re-offered.

**4. Pipeline confirmation, not a pipeline change.** At 2026-10-08T20:38:09Z the main agent told Gustavo the SFF deal-watch cron is now "Facebook Marketplace + Mercari/OfferUp only — the eBay leg lives on your Scout, as planned." That is a confirmation of the standing split, not a new move: the cron definition and GOAL.md both date the eBay move to 2026-10-05 ("Do NOT check eBay from this side"), and the 2026-10-06/10-07 notes record the same. Worth noting in case a future pass mistakes today's message for a fresh change.

**5. No Scout eBay hits surfaced today.** Nothing arrived via the Faifo intake in this window. That leg is unobservable from this side, so "no hits" could mean no deals or no runs; no lost-hit report appeared, and the bridge has been healthy since the 2026-10-06 ~19:00 CDT token migration.

**6. One price drift on a reject, worth logging but not reporting.** The 18:51 CDT sweep noted listing 1429873215780717 (Dell OptiPlex 5050, 7th-gen, Romeoville IL) moved $75→$65 — still a spec fail (7th-gen). Minor: price movement below the ceiling on non-qualifying generations is only interesting if 8th-gen units start drifting too; none have.

**7. Open threads, all unchanged.** The reason for the $13.99 i350-T4 veto is still unknown (`memory/2026-10-05.md#L872`) — the missing counterfeit/appearance filter for all future NIC flags. The Dell 0T34F4 low-profile card at $29 is still the next NIC candidate and still not purchased. The system_developer local-pickup leg (routed 2026-10-05, the scope that would make $65–70 item prices real at zero shipping) has no status update. Mercari is still Cloudflare-blocked; the daily Mercari/OfferUp leg ran at 00:27 CDT with nothing qualifying.

## What to monitor / do next

- Whether the Scout eBay leg is actually firing — it remains the least observable and most shipping-advantaged leg; any Faifo intake hit deserves immediate attention.
- The system_developer local-pickup leg: still the most likely source of a genuine ≤$70 box; silence = missing capability, not missing deals.
- The $13.99 i350 veto reason — don't re-pitch that card blind.
- Calibration carried from 2026-10-05: Gustavo's gates sit well below the visible market (eBay SFF $150–280 vs $110 ceiling, local $100 listings stuck $30 over the deal line) — that's his never-overpay discipline, not a misconfiguration.

## Already Covered in Main Chat

- The SFF deal-watch cron is now Facebook Marketplace + Mercari/OfferUp only; the eBay leg lives on Gustavo's Scout, as planned (assistant, 2026-10-08T20:38:09Z) — a confirmation of the 2026-10-05 split, not a new change.

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. Today's evidence base is the goal timeline, the daily memory log, GOAL.md, the cron definition, and main chat. The market read from the 2026-10-05/10-06/10-07 passes needed no refresh.
- *Prior trajectories reviewed:* the 2026-10-07 and 2026-10-06 notes read in full (gates, silent sweeps, bridge-outage window, open threads, the teaching-shape treatment); the 2026-10-02 through 2026-10-05 notes' gates and sweep history checked by reference via the prior summaries and the repetition search below.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal (2026-10-06 approach, per the step's standing instruction); the 2026-10-07 pass's contrary choice is noted and set aside.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own state was read via `user_goal.get` (full timeline through 2026-10-08T23:52:57Z; `briefings: []`) and the seen-list count from today's memory log (376 entries).
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 50+ timeline entries, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch.", briefings: none); `muse.context_fetch` (conversation) — only the pipeline-confirmation message at 2026-10-08T20:38:09Z; memory grep of `memory/2026-10-08.md` (seven sweeps #L32–#L676, watch item, NIC-empty notes); MEMORY.md and the alignment synthesis for gates and standing prefs; the cron definition read directly (eBay move dated 2026-10-05); GOAL.md read directly (gates, local-pickup routing).
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` (same as the 2026-10-03, 2026-10-05, 2026-10-06, and 2026-10-07 passes); no web search — no external fact was needed today.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `no qualifiers|zero qualifiers|silent|nothing qualifying`, (2) `EliteDesk 800 G4|price.?drop|price drop`, (3) `i350|i226|NIC.*empty|zero results`, (4) `ebay leg|scout daemon|faifo` — all hits landed only in the six prior notes; `briefs/` is empty, so no Letter has ever gone out. The 2026-10-06 and 2026-10-07 notes were read in full before ruling; the 2026-10-02 through 2026-10-05 hits were checked by reference via the prior summaries and the primary sources (cron definition, GOAL.md). Every overlap covers today's standing state exactly — seven silent sweeps, the $100 watch item, the dry NIC leg, the eBay-on-Scout split — which today only re-confirms.
