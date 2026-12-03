# Study Notes - 2026-10-17 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-18T01:21:07Z -->

Sixteenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life outcome goal — a marketplace deal hunt that closed on 2026-10-14 — not a learning goal, so the assigned task plan's retrieval/practice/rubric teaching shape stays scheduler metadata and is not preserved here (standing choice since the 2026-10-06 pass).

## Goal state (checked 2026-10-17 ~20:25 CDT)

- Active outcome goal, status `active`, attention `does_not_need_attention`; `current_state` remains accurate: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done" (`user_goal.get`).
- `briefings` empty; `briefs/` has no files: no Letter has ever gone out for this goal.
- No SFF/NIC watch in this run's enabled-schedules list (consistent with the 2026-10-14 retirement); the goal record still carries cron associations for `sff-nic-deal-watch` and `market-snapshot-rule-reminder` — the stale-association flag from the 2026-10-14 note remains open and is out of scope for this turn.

## What changed today (2026-10-17 CDT)

Nothing. Today's main-chat window (2026-10-17T01:05Z → 2026-10-18T01:22Z) contains zero SFF/NIC content: the day's exchanges were Leo's Musicologie cancellation, the T6 installer-setup prep (ISU 218=O, dual-fuel correction to gas backup, -10°C/14°F balance point), the old Nest 3rd-gen sale valuation (~$55–65 on Swappa), the parked HA dashboard hunt, the greenlit door/window-sensor DIY build (cost, 22/2 alarm wire vs ghost wire sourcing, ESP32-C6 Zigbee backhaul), lux/pipe sensor arrival with the first ESP32 landing, and the Milktooth Shrimp switches. Memory carries no update past the 2026-10-16 evening status: ProDesk in hand (photos), ovolink dual-port i226 (eBay 198436490193, $40) still not arrived, Proxmox/OPNsense setup still blocked on it, boot drive = Gustavo's old laptop 2.5" SATA SSD (no NVMe purchase, per his explicit 2026-10-16 correction).

Standing items carried forward (unchanged): the goal is a closure candidate — outcome achieved, watch retired, closing is the goal owner's call. Build-side follow-ups are not this goal's work: i226 arrival test first (POST, Ethernet, RAM, and especially the PCIe x16 slot — the unit is F3 grade with the slot untested, 30-day return as backstop), then OPNsense + Proxmox headless with onboard GbE as WAN1 and the i226 as WAN2 + LAN trunk; Deco mesh stays as distributed APs; managed switch later. Do not suggest buying an NVMe or a new boot drive; do not propose a new SFF/NIC hunt or surface spare-NIC deals (he declined the cheap-spare i350-T2).

## What to notice next

- Any sign the i226 has arrived or shipped (tracking, ETA) — that unblocks the whole build.
- Whether the PCIe x16 slot proves good on arrival — the one open risk on the ProDesk purchase.
- Whether the old laptop SSD is healthy/wiped — an unexamined open unknown since the 2026-10-16 note.

## Already Covered in Main Chat

None found

## Research Trajectory

- *External sources viewed:* none — closed hunt, no market data needed.
- *Prior trajectories reviewed:* the 2026-10-16 study note in full (arrival inference, NIC-waiting status, storage decision, its pre-ruling repetition search) and the 2026-10-14 note in full (closure chain, dual-WAN architecture, lessons banked); earlier passes reached through those notes' audit trails.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. Variants: (1) NIC waiting/arrival status — hit 2026-10-12 and 2026-10-16 notes; (2) ProDesk arrival/photos — hit 2026-10-02/03/04/13/14/15/16 notes; (3) laptop-SSD/NVMe/2.5" SATA storage decision — hit 2026-10-09/11/13/14/16 notes; (4) hunt/watch closure/retirement — hit 2026-10-13/14/15/16 notes. `briefs/` listing is empty: no Letter has ever gone out for this goal. Every candidate Letter topic is already recorded in the notes, and today's conversation added no SFF/NIC content — there is no new topic to rule on.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The task plan's novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the main-chat transcript already in the evidence window.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, cron associations); `muse.context_fetch` conversation (full 2026-10-17 window read, zero goal-relevant turns); `muse.memory_search` (`memory://md:memory/2026-10-17.md:16`, `memory://md:memory/2026-10-17.md:12`, `memory://md:memory/2026-10-17.md:49`, `memory://md:MEMORY.md:39`); the STUDYING.md projection; this run's enabled-schedules list.
- *Searches skipped or unavailable:* web search and any live eBay/Scout market check — nothing to look up on a closed hunt.
