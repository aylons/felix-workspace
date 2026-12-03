# Study Notes - 2026-10-09 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-10T01:39:45Z -->

Eighth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and not preserved here (standing choice since the 2026-10-06 pass, per the step's instruction for non-learning goals). The delta today is negative space once more: a full day of silent sweeps, plus one new watch-list unit. `briefs/` remains empty — no Letter has ever gone out for this goal.

## Goal state (2026-10-09)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Current state (from the goal view, 2026-10-10T00:10:19Z): "No qualifiers this sweep; the $100 HP EliteDesk 800 G4 and the $100 OptiPlex 3080 both stay on price-drop watch."
- Gates (unchanged since 2026-10-05, per the 2026-10-08 note): delivered ceilings SFF $110 (16GB+ to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC needs a low-profile bracket. Read-only: never message sellers, bid, or buy. Gustavo's workload note: Proxmox host (OPNsense VM + infra LXC sidecars); prefers better CPU over more RAM; spare drive on hand so disk/SSD adds nothing.
- Watch cadence (unchanged): 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi) plus a once-per-calendar-day Mercari/OfferUp leg; the eBay leg runs on Gustavo's VPS Scout daemon with hits returning via the Faifo intake as tier-2 candidates.

## What changed today

**1. Eight sweeps in the window, all silent (2026-10-09 00:55 → 19:10 CDT).** Timeline updates `goal_update_05ed34064613`, `goal_update_cd6ab317a3a4`, `goal_update_ce4c5eb2802f`, `goal_update_48580d7bd78b`, `goal_update_d6ba4ad96236`, `goal_update_adffb18d40b9` plus the daily-log legs at 00:55, 03:51, 06:51, and 09:51 CDT (`~/memory/2026-10-09.md` #L29, #L131, #L242, #L391). Each ran 8–14 rotated FB queries around Chicago; new hits were all rejects (3rd-gen 7010, $999 14th-gen F gaming rig, $160 5070, rack server, laptop, SSD/car-dealer noise). Per the stay-silent rule nothing went to main chat.

**2. One new price-drop-watch unit — still a non-qualifier.** The 06:51 CDT sweep logged a NEW Dell OptiPlex 3080 SFF, i5-10505 (10th gen), 8GB DDR4, 256GB SSD, $100, Plainfield IL (38 mi), bulk-negotiable seller with 23 units. It meets spec but sits $22 over the $78 10th-gen deal cutoff and lacks 16GB to justify >$90, so it went on watch per the standing rule, not to chat (`goal_update_ce4c5eb2802f`). The older watched unit is unchanged: HP EliteDesk 800 G4 SFF (i5-8500, 8GB, Chesterton IN, id 1067118556127329) at $100 — $30 over the $70 8th/9th-gen deal line — no price movement all week.

**3. The FB NIC market stays dry.** i350-T2/T4, Intel i226/i225, and low-profile-NIC queries returned zero genuine results across today's sweeps; the only NIC-ish hits were the known X550 10G reject and furniture/tire/airmover noise. Nine days in, no genuine Intel NIC has appeared on Facebook Marketplace.

**4. No Scout eBay hits surfaced.** Nothing arrived via the Faifo intake in this window. That leg remains unobservable from this side — "no hits" could mean no deals or no runs; no lost-hit report appeared.

**5. Seen list at ~390+ entries** (`~/workspace/goals/sff-edge-router-nic-deal-hunt/hidden_files/sff-nic-seen.json`, 390 at the 09:51 CDT leg) — up from 376 at the 2026-10-08 pass. The daily Mercari/OfferUp leg ran once and stayed silent; the Oct 8 near-misses ($120 EliteDesk 800 SFF Glenview unverified, $130 8th-gen 7060 Aurora) are not qualifying.

## What to monitor / do next

- The OptiPlex 3080 watch item: bulk-negotiable seller with 23 units — price-drop watch applies, and a drop to ~$78 is the trigger, not a re-report.
- Whether the Scout eBay leg is actually firing — still the least observable and most shipping-advantaged leg.
- The system_developer local-pickup leg (routed 2026-10-05) — still no status update; silence = missing capability, not missing deals.
- The $13.99 i350-T4 veto reason (unknown since 2026-10-05) — still the missing filter for any future NIC flag.
- Calibration holds: Gustavo's gates sit well below the visible market (local 8th-gen at $100, stuck; eBay SFF $150–280) — that's his never-overpay discipline, not a misconfiguration.

## Already Covered in Main Chat

None found — the recent main-chat conversation held nothing about this goal. (All of today's chat traffic was the Temu ESP32/sensor procurement, the Glenview Apple TV lead closure, the DIY voice-satellite/mic-clock-sync thread, and his lane clarification that Felix sticks to ideas/architecture; none of it touched the SFF router hunt.)

## Research Trajectory

- *External sources viewed:* none — no external web research needed. Today's evidence base is the goal timeline (six sweep updates in window), the daily memory log, and the prior notes. The market read from the 2026-10-05 through 2026-10-08 passes needed no refresh.
- *Prior trajectories reviewed:* the 2026-10-08 note read in full (gates, seven silent sweeps, watched EliteDesk unit, dry NIC leg, eBay-on-Scout split, stay-silent rule). Its audit trail covers the 2026-10-06 and 2026-10-07 notes in full and the 2026-10-02 through 2026-10-05 notes by reference; nothing in today's window required reopening those earlier notes.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal (standing treatment since the 2026-10-06 pass, per the step's instruction); the 2026-10-07 pass's contrary choice remains set aside.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. Watch state read via `user_goal.get` (full timeline, current_state, `briefings: []`).
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 50+ timeline entries, briefing history empty); `muse.context_fetch` (conversation) — full window read, zero SFF mentions; grep of `~/memory/2026-10-09.md` (four logged sweep legs plus the OptiPlex 3080 watch add); MEMORY.md and the alignment synthesis for standing gates and prefs.
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` (consistent with the last five passes); no web search — no external fact was needed.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `silent|no qualifiers|zero qualifiers`, (2) `EliteDesk 800 G4|price.?drop`, (3) `i350|i226|zero results|nic.*dry`, (4) `scout|ebay leg`. All seven prior notes matched on all four variants; `briefs/` is empty — no Letter has ever gone out for this goal. The 2026-10-08 note was read in full; the remaining hits were checked by reference through that note's audit trail. Every overlap covers today's standing state exactly — silent sweeps, the watched units, the dry NIC leg, the eBay-on-Scout split — which today only re-confirms. The one new unit (OptiPlex 3080 on watch) is a standing watch-rule outcome, not a qualifying find.
