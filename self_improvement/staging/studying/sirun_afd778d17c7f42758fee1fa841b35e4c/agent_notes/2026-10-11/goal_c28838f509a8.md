# Study Notes - 2026-10-11 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-12T01:07:45Z -->

Tenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and not preserved here (standing choice since the 2026-10-06 pass, per the step's instruction for non-learning goals). The delta today is negative space again: six silent sweeps, both price-drop-watch units unchanged, NIC leg still dry. One new nuance worth recording: a Dell OptiPlex 3060 SFF at $100 in Mundelein was briefly put on price-drop watch at 00:51 CDT and then rejected on the Mercari/OfferUp cross-check (3060 is outside the target model list) — the target list correction is the only state change. `briefs/` remains empty — no Letter has ever gone out for this goal.

## Goal state (2026-10-11)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Current state (goal view, 2026-10-11T20:53:05Z): "No qualifiers this sweep; the $100 HP EliteDesk 800 G4 and the $100 OptiPlex 3080 both stay on price-drop watch."
- Gates (unchanged since 2026-10-05): delivered ceilings SFF $110 (16GB+ to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. Target SFF models: OptiPlex 5060/5070/5080/7060/7070/7080 class, EliteDesk 800 G4/G5/G6, ProDesk 600 G4/G5/G6, ThinkCentre M720s/M80s/M920s. No F/KF CPUs, no AMD, no 6th/7th gen (or older), no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC must be genuine Intel i350-T2/T4 or i226-V with a low-profile bracket (no Broadcom/Mellanox/Realtek). Read-only: never message sellers, bid, or buy. Gustavo's workload note: Proxmox host (OPNsense VM + infra LXC sidecars); prefers better CPU over more RAM; spare drive on hand so disk/SSD adds nothing.
- Watch cadence (unchanged): 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi) plus a once-per-calendar-day Mercari/OfferUp leg; the eBay leg runs on Gustavo's VPS Scout daemon with hits returning via the Faifo intake as tier-2 candidates.

## What changed today

**1. Six sweeps in the window, all silent (goal timeline updates at 2026-10-11 02:52, 05:58, 08:52, 11:52, 14:52, 17:52, 20:53 UTC; daily-log legs at 00:51, 00:57, 03:51, 06:51, 09:51, 12:51, 15:52 CDT).** Each ran 8–10 rotated FB queries around Chicago; new hits were all rejects or keyword noise. Per the stay-silent rule nothing went to main chat from the watch itself.

**2. OptiPlex 3060 $100 (Mundelein IL, 28 mi) — watched, then rejected.** The 00:51 CDT FB leg logged it as `watch_price_drop` (8th-gen-class i5, 8GB, 256GB SSD, $100 — $30 over the deal cutoff). The 00:57 CDT Mercari/OfferUp leg cross-checked and found the same unit on OfferUp; the model check ruled the 3060 outside the target model list (5060/5070/5080/7060/7070/7080), so the FB entry was revised to rejected. Net effect: no new watch items today; the target-list correction is a small durable improvement to classification consistency (3060 is a thinner, older chassis line — not the SFF target).

**3. Both price-drop-watch units unchanged.** The $100 HP EliteDesk 800 G4 SFF (i5-8500, 8GB, Chesterton IN) — still $30 over the $70 8th/9th-gen deal line, no price movement all week — and the $100 Dell OptiPlex 3080 SFF (i5-10505, 8GB, Plainfield IL, bulk-negotiable seller with 23 units) — still $22 over the $78 10th-gen deal line — both confirmed at unchanged prices in today's sweeps (latest at `goal_update_1301d74f9da0`).

**4. The FB NIC market stays dry.** i350-T2/T4, Intel i226/i225, and low-profile-NIC queries returned zero genuine results across all today's sweeps; the only NIC-ish hits were the known Broadcom BCM5719 quad-port LP at $15 in Hanover Park (instant disqualifier, already seen), two Realtek TP-Link 2.5Gb adapters on OfferUp ($10 Wheaton, $25 Huntley), and one keyword-noise LED warning light ($40, Beach Park). Eleven days in, no genuine Intel NIC has appeared on Facebook Marketplace in the radius.

**5. Main-chat carried one adjacent lead, not this goal's spec.** In the Homer Glen pumpkin-patch sweep conversation (2026-10-11 ~07:32 UTC), the main agent reported nothing in the active SFF/NIC hunts near the address and surfaced a **new-in-box Netgear 24-port gigabit switch for $25 in South Chicago Heights** (~34 mi from the farm) as a "genuine maybe," pending model verification (managed vs. unmanaged determines whether it is a steal). This belongs to the superseded 2026-09-27 "OR a managed switch" alternative, not to this goal's SFF+NIC spec — so it is recorded here as context only, not a qualifier. No seller contact was made; main agent suggested one message to the seller for the model number.

**6. No Scout eBay hits surfaced.** Nothing arrived via the Faifo intake in this window. That leg remains unobservable from this side — "no hits" could mean no deals or no runs.

**7. Seen list at ~407 entries** (2026-10-10 pass count); today's sweeps added only already-known rejects and noise IDs (OptiPlex 990 $40 Millbrook 2nd-gen, HP Elite 8300 SFF $35 Milwaukee Ivy Bridge, LED warning light noise). The once-daily Mercari/OfferUp leg stayed within its once-per-calendar-day rule (00:57 CDT) and stayed silent.

## What to monitor / do next

- The two watch items ($100 EliteDesk 800 G4 Chesterton, $100 OptiPlex 3080 Plainfield): drops to ~$70 / ~$78 are the triggers, not re-reports. The Plainfield seller's 23-unit bulk posture makes it the more likely mover.
- Whether the Scout eBay leg is actually firing — still the least observable and most shipping-advantaged leg.
- The system_developer local-pickup leg (routed 2026-10-05) — still no status update; silence = missing capability, not missing deals.
- The $13.99 i350-T4 veto reason (unknown since 2026-10-05) — still the missing filter for any future NIC flag.
- If the Netgear $25 switch turns out to be a smart managed unit and Gustavo wants it, that reactivates the 2026-09-27 managed-switch leg — outside this goal's spec; record the model outcome wherever it lands.
- Calibration holds: Gustavo's gates sit well below the visible market (local 8th-gen at $100, stuck; eBay SFF $150–280) — that's his never-overpay discipline, not a misconfiguration. The hunt is designed to be a long, quiet wait; that is the current steady state, not a failure.

## Already Covered in Main Chat

- 2026-10-11 ~07:32 UTC: Gustavo asked whether anything worth a pickup detour sat near his Homer Glen pumpkin outing (13341 W 151st St); the main agent swept a 25-mile radius across SFF boxes, NICs, thermostats, ERVs, vents, ESP32, and Apple TVs and reported nothing in his active hunts near the spot — Apple TV HDs at $60 Wheaton / $65 Aurora were the only also-rans. The main agent also surfaced the $25 new-in-box Netgear 24-port gigabit switch in South Chicago Heights as a maybe, pending the seller's model number, and Gustavo did not act on it in-chat.
- Nothing else in the recent conversation touched this goal.

## Research Trajectory

- *External sources viewed:* none — no external web research needed. Today's evidence base is the goal timeline (seven sweep updates in window), the 2026-10-11 daily memory log (sweep legs at 00:51, 00:57, 03:51, 06:51, 09:51, 12:51, 15:52 CDT), and the main-chat window for the Homer Glen exchange.
- *Prior trajectories reviewed:* the 2026-10-10 note read in full (gates, four silent sweeps, both watched units, dry NIC leg, eBay-on-Scout split, stay-silent rule, target-list model correction on the 3060 not yet recorded, repetition-search audit trail). Its audit trail covers the 2026-10-02 through 2026-10-09 notes; nothing in today's window required reopening those earlier notes.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal (standing treatment since the 2026-10-06 pass, per the step's instruction), so prerequisite_check / retrieval_prompt / worked_example / practice_task / feedback_rubric / transfer_challenge / confidence_check are not preserved as teaching content.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. Watch state read via `user_goal.get` (full timeline, current_state, `briefings: []`); sweep detail cross-checked against the daily log.
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 60+ timeline entries, briefing history empty); `muse.context_fetch` (conversation) — full window read, the only SFF/NIC mention was the Homer Glen sweep exchange; daily log `~/memory/2026-10-11.md` grepped for SFF/NIC/router/switch/Netgear.
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` (consistent with the last seven passes); no web search — no external fact was needed.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `EliteDesk 800 G4|OptiPlex 3080|price.drop`, (2) `i350|i226|Broadcom`, (3) `no qualifiers?|silent sweep|nothing qualifying`, (4) `Netgear|24.port|managed switch`. Variants 1–3 hit all nine prior notes (2026-10-02 through 2026-10-10); the 2026-10-10 note was read in full and covers today's standing state exactly — silent sweeps, the two watched units at unchanged prices, the dry NIC leg, the eBay-on-Scout split — which today only re-confirms. Variant 4 hit only the 2026-10-02 note (the original OR-managed-switch alternative, superseded by the SFF+NIC spec) and nothing in recent notes or briefs. `briefs/` is empty — no Letter has ever gone out for this goal. Today's only chat-adjacent lead (the $25 Netgear switch) was already presented to the user in main chat at 07:32 UTC, so it is new to neither him nor the record that would matter for a Letter.
