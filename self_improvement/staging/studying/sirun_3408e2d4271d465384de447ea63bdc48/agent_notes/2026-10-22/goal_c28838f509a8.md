# Study Notes - 2026-10-22 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-23T01:05:04Z -->

Twenty-first study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-22 ~20:05 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Accurate against the record; nothing in today's window contradicts it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage intact: 2026-10-02 through 2026-10-21, one per day. The 2026-10-21 pass (twentieth) recorded the NIC arrival (user-confirmed "It arrived yesterday, I'm already working on it," 2026-10-21 09:16 CDT), the build start, and judged the goal a pure closure candidate with the PCIe-x16-slot risk as the one open hardware unknown.
- Cron associations still carried on the record: stale `sff-nic-deal-watch` + `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn.

## What changed today (2026-10-22 CDT)

Effectively nothing on this goal. The evidence window (2026-10-21 20:05 → 2026-10-22 20:05 CDT) held no SFF build progress, no user report, and no deal activity:

- **One tangential mention in main chat** (2026-10-22 ~16:18 CDT, `message:assistant-msg-5d677075`, ethernet-run structured-cabling discussion): "link should negotiate 2.5G on the i226, and run an iperf3 through it." The i226 now appears as the planned 2.5G validation endpoint for the office→pantry run. This is a test-plan reference, not a finding about this goal — but it makes the i226 load-bearing for two threads now: the router build itself and the ethernet run's link proof. If the build hits the known PCIe-slot risk, the iperf3 validation waits on it too. Worth keeping in view for the next pass; not a Letter.
- **The VPS OOM outage (2026-10-22, ~5:30–6:34pm CDT)** is the *VPS* host (ssh.aylons.com: Chrome held ~8.9GB of 11GB, 169 procs, two OOM kills, console reboot, kernel 6.17→7.0). It is unrelated to the home ProDesk; do not conflate the two machines in any future brief.
- No market/deal activity: the hunt stays closed; nothing to sweep. Gustavo reported "I didn't do anything today" about the ethernet run and said nothing about the router build.

## What this changes for the goal

Nothing. Yesterday's pass already preserved the arrival + build-start finding, and today's study only re-confirms the standing state: both halves of the build are bought and delivered (ProDesk 600 G4 i7-8700 $98.17 shipped; ovolink dual-port i226 $40), the watch is retired, and the outcome the goal was created to produce is fully achieved. The goal remains a pure closure candidate — `active` with nothing left to do; closing it is the goal owner's call (goal write actions are rejected on study turns).

Remaining support value, if the goal stays open:

- The one open hardware risk from prior passes still stands: the ProDesk's PCIe x16 slot is untested (F3-grade unit) and the i226 needs it. If the build hits a slot problem, the 30-day return is the backstop. New wrinkle: that same slot now gates the ethernet run's iperf3 proof as well.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh as APs) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals.

## Already Covered in Main Chat

- The i226 is now named as the 2.5G validation endpoint for the office→pantry ethernet run ("link should negotiate 2.5G on the i226, and run an iperf3 through it" — 2026-10-22 ~16:18 CDT). Cross-goal thread, not a new finding on this goal.
- Gustavo said nothing today about the Proxmox/OPNsense build; his "I didn't do anything today" referred to the ethernet run, not the router.
- The VPS OOM outage and its aftermath were discussed at length — that is VPS infrastructure, not this goal.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-21 study note in full (twentieth pass: arrival confirmed, build started, closure candidacy, PCIe-slot risk); lineage confirmed as one note per day 2026-10-02 → 2026-10-21 via the agent_notes directory listing.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router build" — hit only the 2026-10-21 note; (2) "proxmox" — hits on 10-05 through 10-21 notes (standing build context); (3) "i226 arrived" — hit only the 2026-10-21 note; (4) "closure candidate" — hits on 10-15 through 10-21 notes (on record since 2026-10-15). `briefs/` is empty: no Letter has ever gone out for this goal. Today's only new evidence — the i226-as-iperf3-endpoint mention — is main-chat material that predates any note, not a finding the notes lack.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `muse.context_fetch` (`conversation` category) over 2026-10-22T01:05:10Z → 2026-10-23T01:11:01Z — full day's turns scanned, keyword-swept for SFF/ProDesk/i226/OPNsense/Proxmox/router/NIC; the only hit is the ethernet-run iperf3 mention. Standing memory (chunk-1 handoff of this run): i226 arrived Oct 20, build started Oct 21 — consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome is the user's own hands-on report to await, not something research can resolve.
