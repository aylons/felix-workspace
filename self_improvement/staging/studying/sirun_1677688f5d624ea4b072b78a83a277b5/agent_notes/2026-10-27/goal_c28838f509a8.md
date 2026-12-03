# Study Notes - 2026-10-27 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-28T01:20:43Z -->

Twenty-sixth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review at 2026-10-29T01:20:43Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-27 ~20:20 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Accurate against the record; nothing in today's window contradicts it. Last goal activity remains 2026-10-21T14:16:59Z.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage intact: 2026-10-02 through 2026-10-26, one per day. The 2026-10-26 pass (twenty-fifth) recorded a fourth consecutive no-change day, reaffirmed the pure closure candidacy, and carried forward the PCIe-x16-slot risk and the standing build context.
- Cron associations still carried on the record: stale `sff-nic-deal-watch` + `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn; goal write actions are rejected on study turns.

## What changed today (2026-10-27 CDT)

Effectively nothing on this goal. The evidence window (2026-10-27T01:05:05Z → 2026-10-28T01:05:01Z, i.e. Tuesday 2026-10-27 in America/Chicago) held no SFF build progress, no user report, and no deal activity:

- **No goal mentions in main chat.** A `muse.context_fetch` conversation fetch over the full window, plus keyword searches for `SFF edge router ProDesk OPNsense Proxmox i226`, `ProDesk 600 G4 router build`, and `edge router NIC`, returned no router, ProDesk, OPNsense, Proxmox, or i226 turns. The day's talk was the cats' vet hunt (Symba's Uptown visit 2026-10-27 14:30 CDT, Ada's pending Riser booking), the 2015 Honda Fit EX hidden power / Coolgear split-module and aux-battery design, the Cat in the Hat film/book/library thread for Leo, Facebook selling and digest feedback, the Temu car vacuum/blower lineup, and the Muse Power / Accelerant threads — none of it router hardware.
- **No adjacent signal.** Unlike 2026-10-22 (i226-as-iperf3-endpoint), today's conversation contains no ethernet-run or network-test reference touching this goal's hardware either. The car thread's networking-adjacent items (a future 5G router and a Raspberry Pi head unit in the Fit) are automotive, not the home ProDesk build, and do not change this goal.
- No market/deal activity: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing. Today's study only re-confirms the standing state already preserved in the 2026-10-21 through 2026-10-26 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, arrived 2026-10-20), the watch is retired, and the outcome the goal was created to produce is fully achieved. This is a fifth consecutive no-change pass. The goal remains a pure closure candidate — `active` with nothing left to do; closing it is the goal owner's call.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested (F3-grade unit) and the i226 needs it. If the build hits a slot problem, the 30-day return is the backstop.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh staying as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com) with the home ProDesk.

## Already Covered in Main Chat

None found — no conversation on 2026-10-27 mentioned this goal, its hardware, or its build.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-26 study note in full (twenty-fifth pass: no-change day, closure candidacy, PCIe-slot risk); lineage confirmed as one note per day 2026-10-02 → 2026-10-26 via the agent_notes directory listing; the goal's GOAL.md (spec, ceilings $110 SFF / $45 dual-port i226, closed-hunt context) re-read.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router" — 25 hits, notes 2026-10-02 through 2026-10-26; (2) "ProDesk" — 20 hits; (3) "i226" — 25 hits; (4) "OPNsense" — 20 hits; (5) "Proxmox build" — 3 hits, the 2026-10-24, 2026-10-25, and 2026-10-26 notes; (6) "build started" — 6 hits, notes 2026-10-21 through 2026-10-26. `briefs/` is empty: no Letter has ever gone out for this goal. Today's evidence adds nothing to any of these topics, so there is no new topic to rule on.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `muse.context_fetch` (`conversation` category) over 2026-10-27T01:05:05Z → 2026-10-28T01:22:46Z — full day's turns scanned and three keyword searches run for SFF/ProDesk/OPNsense/Proxmox/i226 terms, all zero matches for this goal; standing memory (ProDesk 600 G4 $98.17 shipped, ovolink dual-port i226 $40 arrived 2026-10-20, build started 2026-10-21, OPNsense + Proxmox headless, boot from old-laptop 2.5" SATA SSD, no managed switch yet) consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome is the user's own hands-on report to await, not something research can resolve.
