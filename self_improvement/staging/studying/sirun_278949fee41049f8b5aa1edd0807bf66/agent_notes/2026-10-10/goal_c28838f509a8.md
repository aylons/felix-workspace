# Study Notes - 2026-10-10 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-11T01:18:55Z -->

Ninth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and not preserved here (standing choice since the 2026-10-06 pass, per the step's instruction for non-learning goals). The delta today is negative space again: four silent sweeps, both price-drop-watch units unchanged, NIC leg still dry. `briefs/` remains empty — no Letter has ever gone out for this goal.

## Goal state (2026-10-10)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Current state (goal view, 2026-10-10T23:53:35Z): "No qualifiers this sweep; the $100 HP EliteDesk 800 G4 and the $100 OptiPlex 3080 both stay on price-drop watch."
- Gates (unchanged since 2026-10-05, per the 2026-10-08 note): delivered ceilings SFF $110 (16GB+ to justify >$90), i350-T2 $28, i350-T4 $38, i226-V $28; deal lines 8th/9th-gen SFF ≤$70, 10th-gen ≤$78, i350-T2 ≤$22, i350-T4 ≤$30, i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS; NIC needs a low-profile bracket. Read-only: never message sellers, bid, or buy. Gustavo's workload note: Proxmox host (OPNsense VM + infra LXC sidecars); prefers better CPU over more RAM; spare drive on hand so disk/SSD adds nothing.
- Watch cadence (unchanged): 3h cron `sff-nic-deal-watch` covers Facebook Marketplace (Chicago 60mi) plus a once-per-calendar-day Mercari/OfferUp leg; the eBay leg runs on Gustavo's VPS Scout daemon with hits returning via the Faifo intake as tier-2 candidates.

## What changed today

**1. Four sweeps in the window, all silent (2026-10-10 ~00:55, 03:51, 06:51, 12:51, 15:51, 18:51 CDT legs across goal timeline updates and the daily log; goal updates logged at 00:10, 02:52, 14:52, and 23:53 UTC).** Each ran 8–10 rotated FB queries around Chicago; new hits were all rejects or already-classified noise. Representative evidence: the 12:51 CDT run (`hidden_files/run-20261010-1551/`) shows the Intel i226 NIC query returning an empty `data` array; the 00:51 CDT daily-log leg found 13 unique hits, all already in the seen list, zero new IDs. Per the stay-silent rule nothing went to main chat.

**2. Both price-drop-watch units unchanged.** The $100 HP EliteDesk 800 G4 SFF (i5-8500, 8GB, Chesterton IN) — still $30 over the $70 8th/9th-gen deal line, no price movement all week — and the $100 Dell OptiPlex 3080 SFF (i5-10505, 8GB, Plainfield IL, bulk-negotiable seller with 23 units) — still $22 over the $78 10th-gen deal line — both still listed at unchanged prices (confirmed in the 18:51 CDT sweep, `goal_update_3cee62edd34f`).

**3. The FB NIC market stays dry.** i350-T2/T4, Intel i226/i225, and low-profile-NIC queries returned zero genuine results across today's sweeps; the only NIC-ish hit was the already-seen Broadcom BCM5719 quad-port LP at $15 in Hanover Park — Broadcom silicon is an instant disqualifier. Ten days in, no genuine Intel NIC has appeared on Facebook Marketplace.

**4. No Scout eBay hits surfaced.** Nothing arrived via the Faifo intake in this window. That leg remains unobservable from this side — "no hits" could mean no deals or no runs.

**5. Seen list at 407 entries** (`hidden_files/sff-nic-seen.json`, up from ~390 at the 2026-10-09 pass). The once-daily Mercari/OfferUp leg stayed within its once-per-calendar-day rule and stayed silent.

## What to monitor / do next

- The two watch items ($100 EliteDesk 800 G4 Chesterton, $100 OptiPlex 3080 Plainfield): drops to ~$70 / ~$78 are the triggers, not re-reports. The Plainfield seller's 23-unit bulk posture makes it the more likely mover.
- Whether the Scout eBay leg is actually firing — still the least observable and most shipping-advantaged leg.
- The system_developer local-pickup leg (routed 2026-10-05) — still no status update; silence = missing capability, not missing deals.
- The $13.99 i350-T4 veto reason (unknown since 2026-10-05) — still the missing filter for any future NIC flag.
- Calibration holds: Gustavo's gates sit well below the visible market (local 8th-gen at $100, stuck; eBay SFF $150–280) — that's his never-overpay discipline, not a misconfiguration. The hunt is designed to be a long, quiet wait; that is the current steady state, not a failure.

## Already Covered in Main Chat

None found — the recent main-chat conversation held nothing about this goal. Today's chat traffic was the Home Depot last-call list, the Grok-read Temu video deal list and coupon math, the order-history API build request, the Temu cart audit, the Woot order arrival, the agent-misroute disclosure, Saturday family logistics (Musicologie, Lycée open house), and the ThirdReality Zigbee router delivery. None of it touched the SFF router hunt.

## Research Trajectory

- *External sources viewed:* none — no external web research needed. Today's evidence base is the goal timeline (four sweep updates in window), the 2026-10-10 daily memory log, and the latest sweep's raw scan JSONs. The market read from the 2026-10-05 through 2026-10-09 passes needed no refresh.
- *Prior trajectories reviewed:* the 2026-10-09 note read in full (gates, eight silent sweeps, both watched units, dry NIC leg, eBay-on-Scout split, stay-silent rule, repetition-search audit trail). Its audit trail covers the 2026-10-02 through 2026-10-08 notes; nothing in today's window required reopening those earlier notes.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal (standing treatment since the 2026-10-06 pass, per the step's instruction).
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. Watch state read via `user_goal.get` (full timeline, current_state, `briefings: []`); raw sweep JSONs read from `hidden_files/run-20261010-1551/` (i226 query returned empty `data`).
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for `goal_c28838f509a8` (metadata, 60+ timeline entries, briefing history empty); `muse.context_fetch` (conversation) — full window read, zero SFF mentions; daily log `~/memory/2026-10-10.md` grepped for the four logged sweep legs.
- *Searches skipped or unavailable:* the fleet learnings exchange — the harness returned `fleet_learning_consumption_disabled` (consistent with the last six passes); no web search — no external fact was needed.
- *Repetition search (pre-ruling):* grep variants over `agent_notes/` and `briefs/` plus both filename listings: (1) `silent|no qualifiers|zero qualifiers`, (2) `EliteDesk 800 G4|OptiPlex 3080|price-drop|price drop watch`, (3) `i350|i226|NIC.*dry|zero results`. All eight prior notes (2026-10-02 through 2026-10-09) matched on all three variants; `briefs/` is empty — no Letter has ever gone out for this goal. The 2026-10-09 note was read in full and covers today's standing state exactly — silent sweeps, the two watched units at unchanged prices, the dry NIC leg, the eBay-on-Scout split — which today only re-confirms.
