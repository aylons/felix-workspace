# Study Notes - 2026-10-02 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-03T01:05:21Z -->

First study pass on this goal (created 2026-10-02 05:51 UTC from Gustavo's own detailed procurement spec). It is an ordinary life goal — a deal hunt — not a learning goal, so no learning-science scaffolding applies. This note preserves the full hunt criteria so future passes can evaluate listings without re-reading the spec files.

## Goal state

- Active outcome goal (`goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`), attention: does_not_need_attention.
- Purpose: cheap used SFF desktop + genuine low-profile Intel NIC to build an always-on home edge router / infrastructure gateway. Refines his 2026-09-27 procurement need ("light computer / thin client / mini PC OR managed switch for a home router build").
- Read-only watch: 3-hour cron (`sff-nic-deal-watch`) over Facebook Marketplace (Chicago, 60mi) + eBay search snapshots. Alerts must be concise natural prose — Gustavo explicitly waived the JSON output format he originally requested.
- Never message sellers, bid, or buy (this goal is read-only; note the newer 2026-10-02 seller-contact rule change — first-touch contact immediately on good-fit listings — is documented in MEMORY.md, but this goal's GOAL.md and spec still say read-only; the conflict should be resolved before this watch ever produces a qualifier).
- Briefing history: none. Prior study notes: none (this is the first).

## Hunt criteria (verbatim from the spec, `hidden_files/scout-prompt.md`)

**Target A — SFF router base unit:**
- Chassis MUST be standard SFF: Dell OptiPlex (7060/7070/7080, 5060/5070/5080), HP EliteDesk/ProDesk (800 G4/G5/G6, 600 G4/G5/G6 SFF), Lenovo ThinkCentre (M920s, M720s, M80s).
- Reject Micro/Tiny/Mini/USFF (no LP PCIe slot), full-height MT towers, bare boards/cases/adapters.
- CPU: Intel i5/i7, 8th–10th gen only, integrated graphics (QuickSync UHD 630) required. F/KF chips are instant disqualifiers; 6th/7th gen rejected on idle efficiency; no AMD.
- ≥8GB DDR4 installed (16GB preferred); SSD/HDD optional (he supplies drives); reject BIOS/computrace/password-locked or "for parts".
- Price (delivered): baseline floors $81 (8th/9th gen) and $90 (10th gen). Deal cutoffs: ≤$70 (8th/9th), ≤$78 (10th). Hard ceiling $110 — must have 16GB RAM to justify >$90.

**Target B — PCIe NIC:**
- Genuine Intel silicon only: i350-T2 or 82576/82575 (dual GbE), i350-T4 (quad GbE), i225-V or i226-V (dual 2.5G). Instant disqualifiers: Broadcom BCM5706/HP NC380T, Mellanox 10G/40G, Realtek dongles. No full-height-only server cards.
- MUST include low-profile bracket; reject full-height-only listings.
- Price (delivered): i350-T2 ≤$22 (hard $28), i350-T4 ≤$30 (hard $38), i226-V ≤$28.

## What today (2026-10-02) actually found

Seven sweeps ran (initial 05:52 UTC, then 3-hour cadence through 23:53 UTC / 18:55 CDT). Zero qualifying listings in any run. Seen-list is at 63 entries (`hidden_files/sff-nic-seen.json`). Representative rejects, useful as a calibration baseline:

- FB: OptiPlex 3010 (3rd gen) and an untested XP-era unit — cheap but ancient silicon traps.
- FB Dell 5050 SFF, i5, $75 (Romeoville) — 7th gen, rejected on idle efficiency.
- eBay 7060 Micro — form factor rejected (no LP slot).
- eBay 357487732197 Supermicro AOC-STG-I4T 10GbE — wrong silicon (not allowed).
- FB i350-T4 listing — out of stock.
- NIC hits were otherwise search noise (over-price i226, already logged).

**Watched item:** HP EliteDesk 800 G4 SFF, i5-8500, 8GB — $100 in Chesterton, IN. Compatible chassis/CPU/RAM floor, but $30 over the $70 deal cutoff and only 8GB (not >$90-justified). On price-drop watch only.

**China/AliExpress assessment (2026-10-02, from the spec notes):** SFF desktops from China are a dead end — US off-lease market wins, freight kills it. For NICs, AliExpress OEM pulls (HP NC365T = i350-T4, HP 361T/366T = i350-T2, Dell equivalents) exist at $15–25 and are viable, but reject "new Intel retail" Shenzhen listings (counterfeit risk: remarked chips, wrong PCI IDs). OEM pulls usually ship with full-height brackets, so LP bracket must be confirmed per listing. Temu/Banggood not worth it for NICs. Gustavo declined adding the AliExpress leg ("nevermind" 2026-10-02) — do not re-litigate unless the domestic well stays dry for a long stretch.

## Implications and watch-list for future passes

- Market gap is real: the best local find is $100 vs. a $70 deal cutoff, and eBay baselines sit around $81–90. Expect the hunt to run weeks; staying quiet per radar rules is correct — Gustavo wants sparse briefs.
- Watch for a price drop on the Chesterton EliteDesk 800 G4 (the only standing candidate).
- If/when a qualifier appears, two things must happen before acting: (1) resolve the read-only vs. new seller-contact-rule conflict (spec says never message sellers; MEMORY says first-touch contact is now immediate on good-fit listings); (2) NIC counterfeit check — prefer listings with clear chipset photos, flag "for Intel" no-name listings.
- Gustavo's engineering context is a strength here: comms/RF/DSP/FPGA background, peer-level register on protocols — a Letter can speak plainly about idle power, PCI IDs, and bracket mechanics without explanation.
- Open unknown: his actual home WAN speed / port count needs. The i350-T4 (quad GbE) vs i226-V (dual 2.5G) choice implies a tradeoff between port count and per-port speed that hasn't been discussed with him. If both appear at target prices, the tie-break question goes to Gustavo.

## Already Covered in Main Chat

- 2026-10-02T05:50:37Z · user: supplied the full strict procurement spec (SFF + NIC) and later waived the JSON output format — prose reporting only.
- 2026-10-02T07:39:25Z · assistant: hunts running on 3-hour sweeps (message summarized GPU/thermostat hunts; SFF watch included by reference).
- All seven 2026-10-02 sweeps found zero qualifiers and reported silently per radar rules — no user-facing status was sent today.

## Research Trajectory

- *External sources viewed:* none — no external research was needed; the goal's evidence base is Gustavo's own spec plus today's sweep logs, and the topic needs no fresh web facts.
- *Prior trajectories reviewed:* none exist (goal created 2026-10-02).
- *Scaffolds and support tactics:* category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch.
- *Image references checked:* none.
- *User context and memory:* `user_goal.get` for goal_c28838f509a8 (goal metadata, 7 sweep updates, current_state, briefings: none); `muse.context_fetch` conversation window 2026-10-02T01:05 → 2026-10-03T01:05 (SFF/NIC mentioned only in the 05:50 creation message and the 07:39 hunts summary; no user-facing status sent); `muse.memory_search` / `muse.memory_get` on memory/2026-10-02.md (goal creation, spec summary, sweep logs at L727/L878, seen-list location, China/AliExpress assessment and Gustavo's "nevermind"); scout spec read at `~/workspace/goals/sff-edge-router-nic-deal-hunt/hidden_files/scout-prompt.md`; GOAL.md read in full.
- *Searches skipped or unavailable:* fleet learnings exchange — `muse.learnings_search` returned `fleet_learning_consumption_disabled`, so no fleet priors were available (local evidence decided everything).
- Repetition search: grep-style search over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` (keywords: router, sff, nic, intel, optiplex, elitedesk, thinkcentre, i350, i226) plus filename listings — both directories are empty; no prior notes or briefs exist to repeat.
