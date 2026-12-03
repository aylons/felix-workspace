# Study Notes - 2026-10-16 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-17T01:05:02Z -->

Fifteenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal, so the assigned task plan's retrieval/practice/rubric teaching shape stays scheduler metadata and is not preserved here (standing choice since the 2026-10-06 pass).

## Goal state (checked 2026-10-16 ~20:05 CDT)

- Active outcome goal, status `active`, attention `does_not_need_attention`; `current_state` is still accurate for the hunt: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done" (`user_goal.get`).
- `briefings` is empty and `briefs/` has no files: no Letter has ever gone out for this goal.
- The goal record still carries cron associations for `sff-nic-deal-watch` and `market-snapshot-rule-reminder`, but no SFF watch appears in this run's enabled-schedules list; the stale-association flag from the 2026-10-14 note remains open and is still out of scope for this turn.

## What changed today (all times 2026-10-16 CDT)

The hunt did not reopen. The delta is build-side, and it is small:

- **The ProDesk 600 G4 looks to be in hand.** At 23:43 CDT Gustavo sent five reference photos (`workspace/user/files/100789_0_d85v.jpg` through `100790_4_fbit.jpg`) with "For your reference. How much was it again?" (message `2caf52d0-ce58-4a07-8bba-e92ffb81906e`). The main agent answered "$79.99 plus $18.18 shipping — $98.17 all in" (message `assistant-msg-46cb1130-845c-465a-bc7e-752e3918873a`). Arrival is inferred from the photos plus his next line, "Good. Now, I wait the nic" (message `da23882e-42b7-465f-9843-ee4b9b3736cd`); there is no explicit "it arrived" sentence in the transcript.
- **The i226 NIC is still the missing piece.** Gustavo is waiting on it before Proxmox/OPNsense setup; the main agent restated the plan as onboard GbE = WAN1, i226 = WAN2 + LAN trunk (message `assistant-msg-732400f1-5a5f-41f0-99d3-4136d11b2e7b`). A later memory extraction records the same status for the evening of 2026-10-16 (`memory://md:memory/2026-10-17.md:16`).
- **Storage decision settled: reuse an old laptop SSD, do not buy NVMe.** Gustavo asked about storage/backup ("Invite the for the backup, right?", message `f29ec813-bb58-42d0-a2b9-23282800ec26`); the main agent first suggested an NVMe for Proxmox (message `assistant-msg-fe4d7b04-bca3-4d46-9edf-426511187a5f`), Gustavo corrected with "No, I have an old laptop hd with SSD I'll put there" (message `858a5a04-8519-4843-bcba-ec084d84014a`), and the main agent confirmed the SFF takes a 2.5" SATA drive natively (message `assistant-msg-52b64a19-274c-43b9-84a7-08fa1d81949a`). This is also recorded in the daily memory (`memory://md:memory/2026-10-17.md:12`).

Standing items carried forward (unchanged): the goal is a closure candidate because the outcome is achieved and the watch is retired; closing is the goal owner's call. Build-side follow-ups are not this goal's work: ProDesk arrival test (F3 grade, PCIe x16 untested, 30-day return backstop), OPNsense + Proxmox headless install once the NIC lands, Deco mesh as distributed APs, managed switch later.

## What to notice next

- When the i226 arrives, the useful trigger is the arrival test first: POST, Ethernet, RAM, and the PCIe x16 slot, with the 30-day return as the backstop if the slot is dead.
- Do not suggest buying an NVMe or any new boot drive: the old-laptop-SSD decision is explicit and recent.
- Do not propose a new SFF/NIC deal hunt or surface "spare" NIC deals: the watch is retired and he already declined the cheap-spare i350-T2.
- Open unknowns to learn without interrogating: whether the PCIe x16 slot works, whether the old laptop SSD is healthy and wiped, and whether the i226 has tracking or an ETA.

## Already Covered in Main Chat

- Gustavo sent five reference photos of the ProDesk and asked "How much was it again?" at 2026-10-16 23:43 CDT (message `2caf52d0-ce58-4a07-8bba-e92ffb81906e`).
- The main agent confirmed "$79.99 plus $18.18 shipping — $98.17 all in" (message `assistant-msg-46cb1130-845c-465a-bc7e-752e3918873a`).
- Gustavo said "Good. Now, I wait the nic" (message `da23882e-42b7-465f-9843-ee4b9b3736cd`).
- The main agent restated the pending build as Proxmox + OPNsense with onboard GbE as WAN1 and the i226 for WAN2 plus the LAN trunk (message `assistant-msg-732400f1-5a5f-41f0-99d3-4136d11b2e7b`).
- Gustavo asked about storage/backup, the main agent first suggested NVMe, Gustavo corrected that he has an old laptop SSD, and the main agent confirmed the 2.5" SATA drop-in (messages `f29ec813-bb58-42d0-a2b9-23282800ec26`, `assistant-msg-fe4d7b04-bca3-4d46-9edf-426511187a5f`, `858a5a04-8519-4843-bcba-ec084d84014a`, `assistant-msg-52b64a19-274c-43b9-84a7-08fa1d81949a`).

## Research Trajectory

- *External sources viewed:* none — closed hunt, no market data needed.
- *Prior trajectories reviewed:* the 2026-10-15 study note in full (hunt closure, empty briefs, retired watch) and the 2026-10-14 study note in full (both-halves-bought chain, dual-WAN architecture, stale cron-association flag); earlier passes reached through those notes' audit trails.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. Variants: (1) ProDesk arrival/photos; (2) NIC still missing/waiting; (3) old-laptop-SSD / no-storage / NVMe storage plan; (4) Proxmox/OPNsense/dual-WAN plan. Result: variant 1 had no hits in any prior note; variant 2 hit only older unrelated "waiting" lines (a 2026-10-07 capability gap and a 2026-10-12 candidate-list wait), not tonight's NIC status; variant 3 hit only pre-decision "no storage" lines and the standing Proxmox plan, not the old-laptop-SSD decision; variant 4 hit the settled dual-WAN architecture but not today's arrival/storage delta. `briefs/` listing is empty: no Letter has ever gone out for this goal. Today's arrival/storage topic is new to the notes, but every element of it was already exchanged with Gustavo in main chat on 2026-10-16.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The task plan's novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the main-chat transcript already in the evidence window.
- *Image references checked:* the five user-supplied JPEGs from the 2026-10-16 23:43 CDT message were treated as arrival/reference evidence; they were not re-opened for visual inspection.
- *User context and memory:* `user_goal.get` (state, empty briefings, cron associations); `muse.context_fetch` conversation (2026-10-16 window, goal-relevant turns read in full); `muse.memory_search` and `muse.memory_get` (`memory://md:MEMORY.md:38`, `memory://md:memory/2026-10-17.md:12`, `memory://md:memory/2026-10-17.md:16`); the STUDYING.md projection; this run's enabled-schedules list confirming no SFF watch is scheduled.
- *Searches skipped or unavailable:* web search and any live eBay/Scout market check — nothing to look up on a closed hunt; visual inspection of the photos — not needed for the ruling.
