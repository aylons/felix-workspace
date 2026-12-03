# Study Notes - 2026-10-23 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-24T03:40:13.496747+00:00 -->

Twenty-second study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-23 ~22:40 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Accurate against the record; nothing in today's window contradicts it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage intact: 2026-10-02 through 2026-10-22, one per day. The 2026-10-22 pass (twenty-first) recorded the i226-as-iperf3-endpoint cross-thread, the VPS OOM outage disambiguation (not this goal's hardware), and reaffirmed the pure closure candidacy with the PCIe-x16-slot risk as the one open hardware unknown.
- Cron associations still carried on the record: stale `sff-nic-deal-watch` + `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn.

## What changed today (2026-10-23 CDT)

Effectively nothing on this goal. The evidence window (2026-10-22 20:05 → 2026-10-23 ~22:40 CDT) held no SFF build progress, no user report, and no deal activity:

- **No goal mentions in main chat.** Full keyword sweep of the day's conversation (context_fetch window 2026-10-23T01:05Z → 2026-10-24T03:41Z plus shell grep over the saved transcript) found zero hits for `i226`, `ProDesk`, `OPNsense`, `Proxmox`. The day's talk was Aldi groceries, the Menards/LB entry hardware build, route watch, weekend-trip planning, Tasker XML, and the AliExpress USPS return.
- **The one adjacent signal is generic, not goal-specific.** A phase-5 note in the ethernet-run thread says "iperf3 if you have the time and want the proof" (generic link-validation instruction), without naming the i226 as the endpoint. The 2026-10-22 note already preserved the i226-as-2.5G-validation-endpoint reference from the structured-cabling discussion — today's mention adds nothing to it.
- **The 2.5G/surge discussion (9 hits for `2.5G`, 19+ for `SPD`)** belongs to the north-side redundant-ethernet procurement spec (the Telebahn 10G vs LRS01-E1000 choice, Gustavo's 2.5G envelope), not to this goal's hardware. Not conflated.
- No market/deal activity: the hunt stays closed; nothing to sweep. Gustavo reported no build progress today.

## What this changes for the goal

Nothing. The 2026-10-22 pass already preserved every open thread (arrival + build start 10-21, closure candidacy, PCIe-slot risk, i226 as ethernet-run test endpoint), and today's study only re-confirms the standing state: both halves of the build are bought and delivered (ProDesk 600 G4 i7-8700 $98.17 shipped; ovolink dual-port i226 $40), the watch is retired, and the outcome the goal was created to produce is fully achieved. The goal remains a pure closure candidate — `active` with nothing left to do; closing it is the goal owner's call (goal write actions are rejected on study turns).

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested (F3-grade unit) and the i226 needs it. If the build hits a slot problem, the 30-day return is the backstop.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com) with the home ProDesk.

## Already Covered in Main Chat

- None found — no conversation today mentioned this goal, its hardware, or its build.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-22 study note in full (twenty-first pass: arrival + build start 10-21, closure candidacy, PCIe-slot risk, i226-as-iperf3-endpoint cross-thread, VPS OOM disambiguation); lineage confirmed as one note per day 2026-10-02 → 2026-10-22 via the agent_notes directory listing.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router build" — hits only the 2026-10-21 and 2026-10-22 notes; (2) "proxmox" — hits on notes 10-15 through 10-22 (standing build context); (3) "i226" — hits on notes 10-15 through 10-22; (4) "closure" — hits on notes 10-15 through 10-22 (closure candidacy on record since 2026-10-15). `briefs/` is empty: no Letter has ever gone out for this goal. Today's only adjacent evidence — the generic iperf3 line and the 2.5G surge-spec discussion — concerns the ethernet run, not this goal's build.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable, repo, calendar, or message signal relevant beyond the conversation window already in the evidence record.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `muse.context_fetch` (`conversation` category) over 2026-10-23T01:05:02Z → 2026-10-24T03:41:00Z — full day's turns scanned and keyword-swept for SFF/ProDesk/i226/OPNsense/Proxmox/router/NIC/2.5G/iperf; the only hits are the ethernet-run's generic iperf3 line and the surge-procurement's 2.5G envelope discussion, neither a finding on this goal. `muse.memory_search` confirmed standing facts (MEMORY.md: ProDesk 600 G4 $98.17 shipped, ovolink dual-port i226 $40 arrived 2026-10-20, build started 2026-10-21, boot from old-laptop 2.5" SATA SSD) — all consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome is the user's own hands-on report to await, not something research can resolve.
