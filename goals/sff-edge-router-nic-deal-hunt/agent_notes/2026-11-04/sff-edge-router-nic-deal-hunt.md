# Study Notes - 2026-11-04 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-04T20:01:28Z -->

Thirty-third study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (target skill "SFF edge router + NIC deal hunt", retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review at 2026-11-05T20:01:28Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-11-04 ~14:01 CST)

- Goal record: status `active`, category `something_else`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Last goal activity remains 2026-10-21T14:16:59Z — unchanged for the fourteenth consecutive day of study passes.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage: 2026-10-02 through 2026-11-03, one per day except 2026-10-29. The 2026-11-03 pass (thirty-second) recorded another no-change day and reaffirmed pure closure candidacy.
- Cron associations still on the goal record: `sff-nic-deal-watch` (3-hour interval; prior passes found its file `enabled: false`), the stood-down `i226-nic-inr-filing-reminder` (runonce 2026-10-21), and `market-snapshot-rule-reminder` (runonce 2026-10-13). Out of scope for this turn; goal write actions are rejected on study turns.

## What changed in this window (2026-11-03T19:59:39Z to 2026-11-04T20:01:28Z)

Nothing on the hunt itself, and no progress report on the ProDesk / Proxmox / OPNsense build.

- **No direct goal activity.** No goal timeline entry, no deal sweep result, and no main-chat turn in the window reported POST/RAM/Ethernet tests, Proxmox/OPNsense progress, or a PCIe-slot outcome for the ProDesk 600 G4.
- **One adjacent thread, fully covered in main chat on 2026-11-04:** the office-to-pantry ethernet run was re-scoped and scheduled. Per the run handoff (messages in the 2026-11-04 12:26-12:32 UTC exchange and the Routines entries that followed):
  - Gustavo corrected an initial ~3-hour finished-version estimate as overdone: the definitive version is conduit spots in office + pantry, ONE single cable hanging completely outside on the messy north wall (where the old owner's cables are being removed anyway), router in the pantry connected to the office switch, and the router cutover at night so Hiển Anh's work internet is not interrupted.
  - A pre-terminated-cable clarification followed: RJ45 plug ~11-12 mm, rigid plug+boot ~55 mm; 1/2-inch conduit borderline, 3/4-inch comfortable; bends, not diameter, are the constraint.
  - Revised estimate ~45-60 min daytime + ~30 min night cutover. It was put in Routines as 1:30-2:45 PM ethernet run on 2026-11-04, with router cutover 10:00-10:30 PM that night.
  - Later on 2026-11-04 (~19:04 UTC) Gustavo was stuck in a long work string, and the main agent noted the ethernet run, mudroom prep, and the 10:00 PM router cutover are self-imposed and movable — they can slide a day at zero cost. Completion of either the run or the cutover is not confirmed in the window.
  - This thread is not new to the user (he scoped it himself in main chat), and the office-to-pantry run itself is not new to this goal's notes: the 2026-10-22 note already recorded the i226 as the planned 2.5G / iperf3 validation endpoint for this same run, and the 2026-10-23 through 2026-10-28 notes carried that thread forward. Whether today's pantry router is the ProDesk OPNsense build or the existing router being relocated is not stated in the evidence — do not assume the ProDesk build has advanced.
- No market/deal activity for this goal: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing material. This study only re-confirms the standing state preserved in the 2026-10-21 through 2026-11-03 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, arrived 2026-10-20), the deal watch is retired in substance, and the outcome the goal was created to produce is fully achieved. The goal remains a pure closure candidate — `active` with nothing left to do on the hunt itself; closing it is the goal owner's call, not this study's.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested and the i226 needs it. If the build hits a slot problem, the return window is the backstop to check first. No evidence in this window resolves it either way, and today's cutover scheduling does not resolve it either.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless setup, boot from his old laptop 2.5" SATA SSD, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh staying as APs — preserved in `memory/2026-11-01.md#L241`) remain his hands-on work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (bruno-vps) with the home ProDesk; do not report the 2026-11-04 pantry cutover as completed or as ProDesk progress without a direct report from Gustavo.

## Already Covered in Main Chat

- Office-to-pantry ethernet run re-scoped on 2026-11-04 in main chat: single outside cable on the north wall, router in the pantry to the office switch, ~45-60 min daytime plus ~30 min cutover, scheduled 1:30-2:45 PM with router cutover 10:00-10:30 PM, so Hiển Anh's work internet is not interrupted.
- Later on 2026-11-04 the main agent told Gustavo the ethernet run and the 10:00 PM router cutover are self-imposed and movable and can slide a day at zero cost while he was stuck in work.
- No main-chat turn in this window mentioned Proxmox/OPNsense progress, the i226 by name in a build report, or any SFF/NIC deal.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-11-03 study note in full (thirty-second pass: no-change day, closure candidacy, PCIe-slot risk); the 2026-10-22 note's pantry/ethernet passage (i226 named as the planned 2.5G iperf3 validation endpoint for the office-to-pantry run) via grep hits, with the 2026-10-23 to 2026-10-28 notes carrying the same thread; lineage confirmed via the `agent_notes/` directory listing (2026-10-02 through 2026-11-03).
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: "router cutover" (0 note hits, 0 brief hits), "pantry" (2 / 0), "ethernet run" (6 / 0), "ProDesk" (27 / 0), "i226" (32 / 0), "OPNsense" (27 / 0). `briefs/` is empty: no Letter has ever gone out for this goal. Today's only candidate topic — the re-scoped pantry ethernet run and its scheduled night cutover — was already covered in the 2026-10-22 to 2026-10-28 notes as a thread and was fully discussed with Gustavo in main chat on 2026-11-04, so it is not new to the user.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted beyond the conversation window — no wearable, repo, calendar, or message signal relevant to a closed, delivered hunt; the Routines scheduling of the run/cutover is known only through the main-chat handoff summary.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update goal_update_006852889c06, cron associations); `GOAL.md` (original spec, hard ceilings — SFF $110 delivered, dual-port i226 $45 revised 2026-10-12 — Proxmox workload plan); `STUDYING.md` projection (this goal in study, novice band, mastery not yet estimated, next review 2026-11-05); `muse.context_fetch` (`conversation` category, queries "SFF edge router ProDesk OPNsense Proxmox i226", "router cutover pantry ethernet", "ProDesk 600 G4 NIC") over the window since 2026-11-03T19:59:39Z, corroborated by this run's chunked handoff summary of 2026-11-04, which carries the ethernet-run / cutover exchange with message-level detail.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome, any Proxmox/OPNsense progress, and whether the 2026-11-04 run/cutover actually happened are the user's own hands-on reports to await, not something research can resolve.
