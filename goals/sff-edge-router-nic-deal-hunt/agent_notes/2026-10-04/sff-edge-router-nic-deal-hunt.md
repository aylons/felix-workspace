# Study Notes - 2026-10-04 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-05T01:22:44.274021+00:00 -->

Third study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and is not preserved here, same as the 2026-10-02 and 2026-10-03 passes. The 2026-10-02 note holds the hunt criteria verbatim; GOAL.md re-read today confirms them unchanged. This note records only today's delta.

## Goal state (2026-10-04)

- Active outcome goal (`goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`), attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Gates (from GOAL.md, unchanged): hard ceilings (delivered) SFF $110 (must have 16GB RAM to justify >$90); i350-T2 $28; i350-T4 $38; i226-V $28. Deal cutoffs: 8th/9th-gen SFF ≤$70; 10th-gen ≤$78; i350-T2 ≤$22; i350-T4 ≤$30; i226-V ≤$28. No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS. NIC must include low-profile bracket; no Broadcom/Mellanox/Realtek.
- Watch cadence unchanged: 3-hour cron (`sff-nic-deal-watch`) over Facebook Marketplace (Chicago 60mi) + eBay web-index snapshots, read-only, plus the once-daily Mercari/OfferUp browser leg added 2026-10-03.
- Briefing history: still none — `briefs/` is empty; no Letter has ever gone out for this goal.

## What changed today

**Eight more sweeps, all silent.** The goal timeline carries eight updates for 2026-10-04 (00:51, 03:51, 06:51, morning, midday, 3:51 PM, 6:51 PM runs), every one reporting zero qualifying listings, logged silently per the standing radar rule ("report only genuine qualifiers"). This makes it ~72 hours / day 3 of the hunt with zero qualifiers.

**Representative rejects today (calibration):** OptiPlex 3020 SFF $60 Chicago (4th-gen Haswell); new eBay 7070 SFF $130 BIN (over the $110 ceiling); Dell 5050 $75 (7th gen); M920s i5-8500 New Berlin, WI $135 (over ceiling); box-truck keyword noise; NIC queries returned nothing valid all day. eBay qualifying SFF units still cluster $150–$280, well above the $110 ceiling.

**Seen list doubled.** `hidden_files/sff-nic-seen.json` now holds 199 entries, up from 98 at the last count in the 2026-10-03 note. Reject-logging volume is high; the pipeline is working, the market is just dry at these gates.

**Watched item standing unchanged.** HP EliteDesk 800 G4 SFF, i5-8500, 8GB, $100 in Chesterton, IN — three days on watch, no price movement, still $30 over the $70 deal cutoff and still only 8GB (fails the >$90-with-16GB rule). Timeline entries keep logging it without user-facing status, which is right: nothing changed, nothing to say.

**Mercari/OfferUp leg ran its daily sweep and found nothing for SFF/NIC** (per the 18:51 run entry: "Mercari/OfferUp skipped — already swept today"). The leg itself was already recorded in the 2026-10-03 note; today only confirms it ran and was quiet.

**Still-unresolved standing tensions (flagged 2026-10-02, unchanged):** GOAL.md/scout-prompt.md say read-only ("never message sellers, bid, or buy"), but Gustavo's revised 2026-10-02 seller-contact rule says first-touch contact goes immediately on a good-fit listing. No qualifier has appeared yet, so nothing hinges on this today. Also still open: his actual home WAN speed / port-count needs (i350-T4 quad GbE vs i226-V dual 2.5G tie-break never discussed); the AliExpress leg stays declined ("nevermind" 2026-10-02).

**Calibration thought worth carrying:** the gates are set substantially below the visible market — eBay qualifying SFF boxes sit at $150–$280 against a $110 ceiling and $70 deal cutoff, and the local Marketplace yield after 199 logged rejections is zero qualifiers. This is consistent with Gustavo's "never overpay" discipline, not a misconfiguration, but the expected time-to-first-qualifier at these gates is long. The watch should stay quiet and patient; the moment to revisit the gates is when Gustavo asks, not before.

## What to monitor / do next

- Price drop on the Chesterton EliteDesk 800 G4; flag only if it reaches ≤$70, or if the box changes (16GB RAM would change the >$90 justification calculus).
- The first *qualifying* listing this watch ever finds triggers three things: (1) resolve the read-only vs. first-touch-contact conflict before any message goes out, (2) NIC counterfeit check (clear chipset photos preferred; flag "for Intel" no-name listings), (3) the port-count/speed tie-break question goes to Gustavo if both NIC classes qualify simultaneously.
- Seen-list hygiene: it doubled in a day; worth watching that the cron's dedup keeps working (the 10-03 pass repaired malformed entries once already).

## Already Covered in Main Chat

- None found. The full conversation window (2026-10-04T01:05 → 2026-10-05T01:23 UTC) was fetched and read; it holds no SFF/NIC content today — all sweep results were logged to the goal timeline silently per radar rules.

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. The goal's evidence base is Gustavo's own spec, today's sweep logs, and memory records; nothing in today's delta needed fresh external facts.
- *Prior trajectories reviewed:* the 2026-10-03 study note for this goal in full (`~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/2026-10-03/sff-edge-router-nic-deal-hunt.md`) — carry-forward of hunt criteria, the Mercari/OfferUp leg addition (2026-10-03T17:31–17:32 CDT), seen-list repair (81 → 98 entries), watched-item standing, and the read-only vs. first-touch-contact conflict; the 2026-10-02 note's criteria block by reference.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own scan artifacts were checked instead: today's run directories (`hidden_files/run-20261004-0951`, `run-20261004-1251`, `run-20261004-1851`) confirm the 3h sweep ran with FB + NIC query files; seen-list count (199) derived via a bounded JSON parse of `hidden_files/sff-nic-seen.json`.
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for goal_c28838f509a8 (goal metadata, eight 2026-10-04 timeline updates, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch", briefings: none); `muse.context_fetch` over the full evidence window with three targeted queries ("SFF edge router NIC deal watch", "EliteDesk 800 G4 price drop", "Intel i350 NIC low profile") — no SFF/NIC turns found; GOAL.md read in full (gates and read-only rule re-verified).
- *Searches skipped or unavailable:* the fleet learnings exchange was not queried this run — the 2026-10-03 pass recorded `fleet_learning_consumption_disabled`, and nothing in today's delta would have changed the ruling regardless. No web search — nothing needed external verification.
- *Repetition search (pre-ruling):* grep-style keyword variants (`qualif`, `elitedesk`, `elite`, `watch`, `mercari`, `offerup`, `seen`, `NIC`) over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. All variants hit only the 2026-10-02 and 2026-10-03 notes; `mercari`/`offerup` hit only the 2026-10-03 note (the leg addition, already recorded). `briefs/` is empty — no Letter has ever gone out. Every hit was read before ruling; today's topic (another full day of silent sweeps, watched item unchanged) is already fully recorded in the 2026-10-03 note.
