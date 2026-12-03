# Study Notes - 2026-10-19 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-20T01:05:12Z -->

Eighteenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-19 ~20:05 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` still accurate: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done" (`user_goal.get`, 2026-10-19).
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- New cron association since the 2026-10-18 pass: `i226-nic-inr-filing-reminder`, runonce at 2026-10-21T09:00:00 America/Chicago — the goal's delivery-case safety net (see below). The stale `sff-nic-deal-watch` association flag from the 2026-10-14 note remains open and out of scope for this turn.

## What changed today (2026-10-19 CDT)

The evidence window's one goal-relevant thread is in main chat, 2026-10-19 evening: Gustavo raised the i226 NIC delivery himself and the main agent worked the eBay INR-case question to a concrete plan.

- **NIC status:** ovolink dual-port i226 ($40) ships via UniUni from a US warehouse; estimated delivery Tue 2026-10-20; tracking stalled at "arrived at local facility" with no movement since. (Gustavo: "delivery was expected until tomorrow but by the tracking there's a good chance it should not be delivered tomorrow" — `message:e14fb4e6-0eef-4a37-b160-85e0777889ad`, 2026-10-19 ~15:25 CDT.)
- **When to worry:** UniUni zone-batching behavior — packages pile at the local facility until a full route run; 2–3 day slips past estimate are normal; a week of zero tracking movement is the real worry line. Tracking jumps facility → out-for-delivery with nothing between; UniUni sometimes hands the last leg to USPS, which can show up in Informed Delivery before UniUni's own tracking updates. (main agent, 2026-10-19 ~15:43 and 16:08 CDT.)
- **INR-case timeline (verified against eBay's current policy):** first filing day is **Wed 2026-10-21** — one day after the latest estimated delivery; 30-day filing window from that date; seller gets 3 business days to respond; escalate ("ask eBay to step in") on day 4; eBay then pulls live tracking and rules within 24–48 h. No lock-in: if UniUni delivers before eBay rules, the case dies. Remedy is refund-or-wait — no delay compensation from eBay. (main agent, 2026-10-19 ~15:26 CDT.)
- **Commitment:** Gustavo asked whether Felix can file the case for him (`message:4cc8fe37-ea27-46cc-a5f9-7ced37b9cc89`, ~18:18 CDT). Main agent's commitment: on Wed morning Gustavo confirms it still hasn't arrived (a porch/mailbox check no tool can do), and Felix files the case from there — filed from the account that bought it, and the claim must be true at click time. Backed by the scheduled `i226-nic-inr-filing-reminder` (Wed 2026-10-21 09:00 CDT, goal-associated cron), which prompts the confirmation.
- Gustavo on the seller: "That's not a small seller, so I don't care" (`message:fb83f045-a1ae-4067-9a64-586534b8d2d`, ~16:05 CDT) — no goodwill-seller concern constrains the case path.

MEMORY.md already carries the shipping update ("shipping via UniUni, est. delivery Tue 2026-10-20, tracking stalled; eBay INR case eligible Wed 2026-10-21" — MEMORY.md commitment line, 2026-10-19).

## Standing items (unchanged)

- The goal is a closure candidate: the outcome is achieved, the watch is retired, closing is the goal owner's call. (Carried from every pass since 2026-10-09.)
- Build-side follow-ups are not this goal's work, but the next unblocker is the NIC itself: on arrival, test POST, Ethernet, RAM, and especially the PCIe x16 slot — the ProDesk is F3 grade with the slot untested; 30-day return is the backstop. Then OPNsense + Proxmox headless, onboard GbE as WAN1, i226 as WAN2 + LAN trunk; Deco mesh stays as APs; managed switch later.
- Standing boundaries: do not suggest buying an NVMe or new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals (he declined the cheap-spare i350-T2 on 2026-10-14).

## What to notice next

- Tue 2026-10-20: does the NIC arrive (check Gustavo's report, not tracking alone — UniUni tracking often goes dark through a USPS handoff)?
- Wed 2026-10-21 09:00 CDT: the `i226-nic-inr-filing-reminder` fires — Gustavo's confirmation and the case filing are the day's moves.
- When the NIC is in hand: does the PCIe x16 slot prove good? That's the one open risk on the ProDesk purchase.

## Already Covered in Main Chat

- UniUni ships the i226 NIC, est. delivery Tue 2026-10-20, tracking stalled at the local facility.
- eBay INR case eligibility: file starting Wed 2026-10-21; seller gets 3 business days; escalate on day 4; eBay rules 24–48 h on live tracking; no mid-case lock-in; remedy is refund-or-wait, no delay compensation.
- Felix will file the case from the purchasing account once Gustavo confirms (porch check) it hasn't arrived; a Wed-morning reminder prompts the confirmation.
- UniUni zone-batching explains the stall; tracking jumps facility → out-for-delivery; possible USPS last-leg handoff visible in Informed Delivery.

## Research Trajectory

- *External sources viewed:* none — closed hunt; the one live lookup (eBay INR policy) happened in main chat, not on this seat.
- *Prior trajectories reviewed:* the 2026-10-18 study note in full (seventeenth pass, closed-hunt state, empty briefs, stale-cron-association flag); earlier passes reached through its audit trail.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. Variants: (1) i226/UniUni/delivery/arrived — hits on notes 2026-10-12 through 2026-10-18, but none mentions UniUni, Oct 21, or Wednesday filing; (2) INR/refund case — hits on notes 2026-10-05 through 2026-10-18, all referencing the older watch-list/backup framing, not today's plan; (3) NIC still-not-arrived — hits on 2026-10-06/07/08/12/16/17/18; (4) wednesday/filing/reminder — hits on 2026-10-12/16/17/18 for the watch-reminder job, not the INR filing. `briefs/` is empty: no Letter has ever gone out for this goal. Today's topic (UniUni stall → Wed Oct 21 INR-case plan) is new to the note record.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, new `i226-nic-inr-filing-reminder` cron association); the run's conversation window (all goal-relevant turns quoted above); MEMORY.md's 2026-10-19 NIC shipping update; this run's enabled-schedules list confirming the Wednesday reminder.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed hunt.
