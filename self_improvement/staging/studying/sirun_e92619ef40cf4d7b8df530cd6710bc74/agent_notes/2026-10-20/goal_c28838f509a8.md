# Study Notes - 2026-10-20 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-21T01:08:23Z -->

Nineteenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-20 ~20:10 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` still accurate: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done" (`user_goal.get`, 2026-10-20).
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- The goal record still carries the stale `sff-nic-deal-watch` and `market-snapshot-rule-reminder` cron associations flagged since 2026-10-14; still out of scope for this turn. The `i226-nic-inr-filing-reminder` runonce (Wed 2026-10-21 09:00 America/Chicago) remains active per this run's enabled-schedules list.
- Delivery day arrived with no arrival signal: the ovolink dual-port i226's UniUni estimated delivery was Tue 2026-10-20; nothing in the conversation window confirms arrival or further tracking movement. This matches the 2026-10-19 expectation (2–3 day UniUni slips are normal).

## What changed today (2026-10-20 CDT)

Nothing goal-relevant. The evidence window (2026-10-20T01:05Z → 2026-10-21T01:08Z) holds Faifo/AXI mailbox work, the overnight deal radar (Gustavo declined all four finds), the IEC C13 cord question and Salvation Army store lookup, Halloween costume threads (Tin Man chosen), the Dell Pro Max 16 Plus adapter correction and under-desk power recommendation, Craigslist renewals, and a security login check — no SFF/NIC content anywhere. The standing state from the 2026-10-19 pass carries forward unchanged:

- NIC status: UniUni from US warehouse, est. Tue 2026-10-20, tracking stalled at the local facility; UniUni zone-batching explains the stall.
- INR-case timeline: first filing day Wed 2026-10-21 (one day after latest estimated delivery); seller gets 3 business days; escalate day 4; eBay rules 24–48 h on live tracking; no mid-case lock-in; remedy is refund-or-wait.
- Commitment: main agent files the eBay INR case from the purchasing account once Gustavo confirms (porch check) it hasn't arrived; the Wed-morning reminder prompts that confirmation.
- Goal remains a closure candidate: outcome achieved, watch retired, closing is the goal owner's call.
- Build-side follow-ups are not this goal's work: on NIC arrival, test POST, Ethernet, RAM, and especially the PCIe x16 slot (ProDesk is F3 grade, slot untested; 30-day return is the backstop). Then OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk; Deco mesh stays as APs; managed switch later.
- Standing boundaries: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals (he declined the cheap-spare i350-T2 on 2026-10-14).

## What to notice next

- Wed 2026-10-21 09:00 CDT: the `i226-nic-inr-filing-reminder` fires — Gustavo's porch-check confirmation and the case filing are the day's moves.
- When the NIC is in hand: does the PCIe x16 slot prove good? That's the one open risk on the ProDesk purchase.

## Already Covered in Main Chat

None found

## Research Trajectory

- *External sources viewed:* none — closed hunt; no market data needed; the live delivery-tracking question is already answered by main chat's standing UniUni assessment.
- *Prior trajectories reviewed:* the 2026-10-19 study note in full (eighteenth pass, closed-hunt state, empty briefs, UniUni stall → Wed Oct 21 INR-case plan, new reminder cron association); the 2026-10-18 note's state sections; earlier passes reached through their audit trails.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` listing. Variants: (1) UniUni — hits only on the 2026-10-19 note; (2) INR — hits only on the 2026-10-19 note; (3) NIC arrival — no hits beyond the ones covered in the 2026-10-19 note. `briefs/` is empty: no Letter has ever gone out for this goal. No new topic exists in today's window to rule on.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, cron associations); `muse.context_fetch` (`conversation` category) over the full 2026-10-20 window plus a grep check for `i226|ProDesk|NIC|edge router|UniUni` — the only hit was "electronics" in the Village Discount Outlet line; no goal-relevant turns; the run's enabled-schedules list confirming the Wednesday reminder; MEMORY.md's NIC shipping update.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed hunt.
