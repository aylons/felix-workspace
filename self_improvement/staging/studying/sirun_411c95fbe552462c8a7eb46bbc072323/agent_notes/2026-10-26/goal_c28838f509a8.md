# Study Notes - 2026-10-26 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-27T01:20:49Z -->

Twenty-fifth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-26 ~20:20 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Accurate against the record; nothing in today's window contradicts it. Last goal activity remains 2026-10-21.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage intact: 2026-10-02 through 2026-10-25, one per day. The 2026-10-25 pass (twenty-fourth) recorded a fourth consecutive no-change day, reaffirmed the pure closure candidacy, and carried forward the PCIe-x16-slot risk and the i226-as-iperf3-endpoint cross-thread from 2026-10-22.
- Cron associations still carried on the record: stale `sff-nic-deal-watch` + `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn.

## What changed today (2026-10-26 CDT)

Effectively nothing on this goal. The evidence window (2026-10-26T01:05:02Z → 2026-10-27T01:05:05Z, i.e. Monday 2026-10-26 in America/Chicago) held no SFF build progress, no user report, and no deal activity:

- **No goal mentions in main chat.** Conversation searches over the day's window returned "No user-visible turns matched" for all three queries: `ProDesk OPNsense Proxmox`, `edge router i226 SFF`, and `Proxmox build`. The day's talk was the cats' vet-price hunt and the Tuesday 2026-10-27 call sequence, the Facebook buy/sell/free-groups monitor and its jump authorization, the Pixel Watch 3 eBay/Swappa listing work, the car vacuum/blower hunt and its restated USB-C/power-first spec, the Jewel Schedule & Save cancellations, and Leo's class items — none of it router hardware.
- **No adjacent signal this time.** Unlike 2026-10-22 (i226-as-iperf3-endpoint) and 2026-10-23 (generic iperf3 line), today's conversation contains no ethernet-run test-plan reference touching this goal's hardware either. The one overnight deal-radar message (2026-10-26, 00:27 CDT run) is the separate home-automation deal radar, not this goal's watch, and names no SFF or NIC target.
- No market/deal activity: the hunt stays closed; nothing to sweep. Gustavo reported no build progress today, which is consistent with a day spent on the vet calls, the Facebook-groups setup, and the selling and shopping threads above.

## What this changes for the goal

Nothing. Today's study only re-confirms the standing state already preserved in the 2026-10-21 through 2026-10-25 notes: both halves of the build are bought and delivered (ProDesk 600 G4 i7-8700 $98.17 shipped; ovolink dual-port i226 $40, arrived 2026-10-20), the watch is retired, and the outcome the goal was created to produce is fully achieved. The goal remains a pure closure candidate — `active` with nothing left to do; closing it is the goal owner's call (goal write actions are rejected on study turns).

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested (F3-grade unit) and the i226 needs it. If the build hits a slot problem, the 30-day return is the backstop, and that same slot gates the ethernet run's iperf3 proof.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com) with the home ProDesk.

## Already Covered in Main Chat

None found — no conversation on 2026-10-26 mentioned this goal, its hardware, or its build.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-25 study note in full (twenty-fourth pass: no-change day, closure candidacy, PCIe-slot risk, iperf3 cross-thread) and the 2026-10-21 note in full (twentieth pass: i226 arrival confirmed, build started, INR thread closed); lineage confirmed as one note per day 2026-10-02 → 2026-10-25 via the agent_notes directory listing; the goal's GOAL.md (spec, ceilings, and closed-hunt context) re-read.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router" — 24 hits, notes 2026-10-02 through 2026-10-25 (standing goal subject, not a new finding); (2) "ProDesk" — 19 hits, notes 2026-10-02 and 2026-10-05 through 2026-10-25 except 2026-10-03, 2026-10-04, 2026-10-08, 2026-10-09, and 2026-10-10; (3) "i226" — 24 hits, notes 2026-10-02 through 2026-10-25; (4) "OPNsense" — 19 hits, notes 2026-10-05 through 2026-10-25 except 2026-10-06 and 2026-10-12; (5) "Proxmox build" — 2 hits, the 2026-10-24 and 2026-10-25 notes' standing build context; (6) "build started" — 5 hits, notes 2026-10-21 through 2026-10-25. `briefs/` is empty: no Letter has ever gone out for this goal. Today's evidence adds nothing to any of these topics, so there is no new topic to rule on.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `muse.context_fetch` (`conversation` category) over 2026-10-26T01:05:02Z → 2026-10-27T01:21:30Z — full day's turns scanned and three keyword searches run for ProDesk/OPNsense/Proxmox, edge router/i226/SFF, and Proxmox build, all zero matches; standing memory (ProDesk 600 G4 $98.17 shipped, ovolink dual-port i226 $40 arrived 2026-10-20, build started 2026-10-21, boot from old-laptop 2.5" SATA SSD) consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome is the user's own hands-on report to await, not something research can resolve.
