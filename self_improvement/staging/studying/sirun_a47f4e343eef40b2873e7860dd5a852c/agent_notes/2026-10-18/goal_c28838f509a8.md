# Study Notes - 2026-10-18 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-19T01:22:53Z -->

Seventeenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-18 ~20:25 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` is still accurate for the hunt: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done" (`user_goal.get`).
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- This run's enabled-schedules list contains no SFF/NIC watch job; the goal record still carries cron associations for `sff-nic-deal-watch` and `market-snapshot-rule-reminder`, so the stale-association flag from the 2026-10-14 note remains open and is out of scope for this turn.

## What changed today (2026-10-18 CDT)

Nothing goal-relevant. The evidence window (2026-10-18T01:05Z → 2026-10-19T01:25Z) contains no SFF/NIC content: the conversation was about the C5 price drop, ZigBee vs WiFi architecture, the ESP32 C6/H2 half-and-half buy, BLE arrival/departure and the front-door auto-unlock correction, the Pinecil soldering-iron accessories, the Phomemo D30 label printer, the purge-loop valve hunt, the Monsieur Madame French book lot, the avatar, and the Z-Wave controller correction. The last recorded build-side status is unchanged: the ProDesk 600 G4 is in hand and the ovolink dual-port i226 had still not arrived as of the evening of 2026-10-16 (`memory://md:memory/2026-10-17.md:16`; also `memory://md:MEMORY.md:44`), with Proxmox/OPNsense setup waiting on the NIC.

Standing items carried forward (unchanged): the goal is a closure candidate because the outcome is achieved and the watch is retired; closing is the goal owner's call. Build-side follow-ups are not this goal's work: i226 arrival test first (POST, Ethernet, RAM, and especially the PCIe x16 slot — the unit is F3 grade with the slot untested, 30-day return as backstop), then OPNsense + Proxmox headless with onboard GbE as WAN1 and the i226 as WAN2 + LAN trunk; Deco mesh stays as distributed APs; managed switch later. Do not suggest buying an NVMe or a new boot drive (the old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals (he declined the cheap-spare i350-T2).

## What to notice next

- Any sign the i226 has arrived or shipped (tracking, ETA) — that unblocks the whole build.
- Whether the PCIe x16 slot proves good on arrival — the one open risk on the ProDesk purchase.
- Whether the old laptop SSD is healthy/wiped — an unexamined open unknown since the 2026-10-16 note.

## Already Covered in Main Chat

None found

## Research Trajectory

- *External sources viewed:* none — closed hunt, no market data needed.
- *Prior trajectories reviewed:* the 2026-10-17 study note in full (sixteenth pass, no-change confirmation, empty briefs, retired watch) and the 2026-10-16 note's state/evidence sections (ProDesk-in-hand inference, NIC still missing, old-laptop-SSD decision); earlier passes reached through those notes' audit trails.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. Variants: (1) i226 arrival/status — hit the 2026-10-16 and 2026-10-17 notes; (2) ProDesk arrival/photos/PCIe — hit the 2026-10-05, 2026-10-13, 2026-10-14, 2026-10-15, 2026-10-16, and 2026-10-17 notes; (3) boot-storage decision — hit the 2026-10-02, 2026-10-03, 2026-10-04, 2026-10-09, 2026-10-11, 2026-10-12, 2026-10-13, 2026-10-16, and 2026-10-17 notes; (4) hunt closure/watch done — hit the 2026-10-09, 2026-10-10, 2026-10-13, 2026-10-14, 2026-10-15, 2026-10-16, and 2026-10-17 notes. `briefs/` listing is empty: no Letter has ever gone out for this goal. Every candidate Letter topic is already recorded in the notes, and today's conversation added no SFF/NIC content — there is no new topic to rule on.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation transcript already in the evidence window.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, cron associations); `muse.context_fetch` with targeted queries (`SFF edge router ProDesk NIC`, `i226 NIC arrived`, `ProDesk 600 G4`) over the 2026-10-18 conversation window — no goal-relevant turns; `muse.memory_search` (`memory://md:MEMORY.md:44`, `memory://md:memory/2026-10-17.md:16`, `memory://md:memory/2026-10-13.md:502`); the STUDYING.md projection; this run's enabled-schedules list confirming no SFF watch is scheduled.
- *Searches skipped or unavailable:* web search and any live eBay/Scout market check — nothing to look up on a closed hunt.
