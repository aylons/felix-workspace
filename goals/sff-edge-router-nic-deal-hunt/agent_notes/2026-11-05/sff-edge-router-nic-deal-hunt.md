# Study Notes - 2026-11-05 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-05T20:07:00Z -->

Thirty-fourth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (target skill "SFF edge router + NIC deal hunt", retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review at 2026-11-06T20:07:00Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-11-05 ~14:07 CST)

- Goal record: status `active`, category `something_else`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Last goal activity remains 2026-10-21T14:16:59Z — unchanged for the fifteenth consecutive day of study passes.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage: 2026-10-02 through 2026-11-04, one per day except 2026-10-29. The 2026-11-04 pass (thirty-third) recorded another no-change day, reaffirmed pure closure candidacy, and noted the 2026-11-04 office-to-pantry ethernet run / 10:00 PM router cutover scheduling was already covered in main chat and in the 2026-10-22 to 2026-10-28 notes.
- Cron associations still on the goal record: `sff-nic-deal-watch` (3-hour interval; prior passes found its file `enabled: false`), the stood-down `i226-nic-inr-filing-reminder` (runonce 2026-10-21), and `market-snapshot-rule-reminder` (runonce 2026-10-13). Out of scope for this turn; goal write actions are rejected on study turns.

## What changed in this window (2026-11-04T19:59:39Z to 2026-11-05T20:07:00Z)

Nothing on the hunt itself, and no progress report on the ProDesk / Proxmox / OPNsense build.

- **No direct goal activity.** No goal timeline entry, no deal sweep result, and no main-chat turn in the window reported POST/RAM/Ethernet tests, Proxmox/OPNsense progress, a PCIe-slot outcome for the ProDesk 600 G4, or completion of the 2026-11-04 pantry ethernet run / router cutover scheduled in the previous window.
- **Main chat in the window was other work, already covered there:** on 2026-11-04 evening, Adler (not free that day; free Illinois Resident days Nov 9, 10, 16, 17, 18), Garfield Park Conservatory booked free for 6:00 PM (confirmation 101051201, $0), and dinner fallback corrections; on 2026-11-05, the mudroom/bench work (CopperCoat brush, Menards Clybourn precut vs. sheet decision, zeroed-edge bench design), the Airthings Wave pickup from Si-Di Huang at 36 S Ashland for $60, the CatGenie 120 pickup via Melissa Gunn at Golf Mill Ford set for before 10:30 AM on 2026-11-06, the Pixel Watch 3 $95 floor to Jonathan, and a pass on the Kwikset Home Connect 620 Z-Wave deadbolt in favour of his existing fingerprint handle integrated via an ESP32 Bluetooth bridge. None of that touches this goal's hunt, and all of it was told to Gustavo in main chat.
- The Z-Wave lock pass is adjacent home-automation context only: it confirms Gustavo prefers his current fingerprint lock / ESP32 bridge path, but it is not an SFF, NIC, or edge-router finding and does not reopen this hunt.
- No market/deal activity for this goal: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing material. This study only re-confirms the standing state preserved in the 2026-10-21 through 2026-11-04 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, arrived 2026-10-20), the deal watch is retired in substance, and the outcome the goal was created to produce is fully achieved. The goal remains a pure closure candidate — `active` with nothing left to do on the hunt itself; closing it is the goal owner's call, not this study's.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested and the i226 needs it. If the build hits a slot problem, the return window is the backstop to check first. No evidence in this window resolves it either way, and the unconfirmed 2026-11-04 cutover does not resolve it either.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless setup, boot from his old laptop 2.5" SATA SSD, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh staying as APs — preserved in `memory/2026-11-01.md#L241` per prior notes) remain his hands-on work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (bruno-vps) with the home ProDesk; do not report the 2026-11-04 pantry run/cutover as completed or as ProDesk progress without a direct report from Gustavo.

## Already Covered in Main Chat

- None found for this goal specifically — no main-chat turn in this window mentioned the SFF router build, Proxmox/OPNsense progress, the i226, the ProDesk, or any SFF/NIC deal.
- Adjacent, already in main chat on 2026-11-05: Gustavo passed on the Kwikset 620 Z-Wave deadbolt, preferring his existing fingerprint handle integrated to Home Assistant via an ESP32 Bluetooth-to-Wi-Fi bridge — not a finding for this goal.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-11-04 study note in full (thirty-third pass: no-change day, closure candidacy, PCIe-slot risk, pantry ethernet/cutover already covered in main chat and in 2026-10-22 to 2026-10-28 notes) and the 2026-11-03 study note in full (thirty-second pass, same standing state).
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: "ProDesk" (162 note hits, 0 brief hits), "i226" (219 / 0), "OPNsense" (105 / 0), "router cutover" (7 / 0), "closed hunt" (29 / 0), "closure" (65 / 0). `briefs/` is empty: no Letter has ever gone out for this goal. Today's only candidate topic — continued silence on a closed hunt — was already recorded in every prior pass since 2026-10-21, so it is not new.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted beyond the conversation window — no wearable, repo, calendar, or message signal relevant to a closed, delivered hunt.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update goal_update_006852889c06, cron associations); `GOAL.md` (original spec, hard ceilings — SFF $110 delivered, dual-port i226 $45 revised 2026-10-12 — Proxmox workload plan); `STUDYING.md` projection (this goal in study, novice band, mastery not yet estimated, next review 2026-11-06); `muse.context_fetch` (`conversation` category, queries "SFF edge router Proxmox OPNsense ProDesk", "i226 NIC router build", "edge router NIC deal hunt closed") over the window since 2026-11-04T19:59:39Z, corroborated by this run's chunked handoff summary of 2026-11-04 to 2026-11-05 main chat, which contains no router-build report.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome, any Proxmox/OPNsense progress, and whether the 2026-11-04 run/cutover actually happened are the user's own hands-on reports to await, not something research can resolve.
