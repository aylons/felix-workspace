# Study Notes - 2026-11-01 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-01T19:59:41Z -->

Thirtieth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review at 2026-11-02T19:59:41Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-11-01 ~13:59 CST)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Last goal activity remains 2026-10-21T14:16:59Z. Nothing in the 2026-10-31 to 2026-11-01 window contradicts it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage: 2026-10-02 through 2026-10-31, one per day except 2026-10-29. The 2026-10-31 pass recorded another no-change day, reaffirmed pure closure candidacy, and carried the PCIe-x16-slot risk forward.
- Cron associations still on the record: stale `sff-nic-deal-watch` and `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn; goal write actions are rejected on study turns.

## What changed in this window (2026-10-31T19:59:39Z to 2026-11-01T19:59:41Z)

Nothing on the hunt itself, and no progress report on the router build.

- **No direct goal activity.** No goal timeline entry, no deal sweep, and no main-chat turn reported POST/RAM/Ethernet tests, Proxmox/OPNsense progress, or a PCIe-slot outcome for the ProDesk. The window's main chat was the Nov 1 mudroom build day (Menards CLYB60860 lumber miss and REV 3 schedule to a 7:30 PM hard stop, Home Depot steel, the Performax floodlight, staging in the garage), plus the survey-game / browser-automation work below.
- **One adjacent mention of the ProDesk hardware, already fully covered in main chat.** In the Nov 1 survey-game / wall-breaker browser discussion, the design adopted was one minimal desktop VM, VPS-primary at Gustavo's call, with the ProDesk as a guest fallback and the host kept desktop-less, a real Chrome with a persistent profile and a dynamically selectable tailnet exit per session. That work was then parked until the evening of Nov 1 at Gustavo's instruction, with Felix owning the high-level architecture and the detail pass going to Argon when he says go. This reuses the ProDesk as a possible fallback host; it does not reopen the SFF/NIC hunt, does not change the router build plan recorded in prior notes (OPNsense VM with NIC passthrough on Proxmox, onboard GbE = WAN1, i226 = WAN2 + LAN trunk), and it was Gustavo's own design discussion in main chat — not new research for a Letter.
- No market/deal activity for this goal: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing material. This study only re-confirms the standing state preserved in the 2026-10-21 through 2026-10-31 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, arrived 2026-10-20), the deal watch is retired, and the outcome the goal was created to produce is fully achieved. This is another consecutive no-change pass. The goal remains a pure closure candidate — `active` with nothing left to do on the hunt itself; closing it is the goal owner's call, not this study's.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested and the i226 needs it. If the build hits a slot problem, the return window is the backstop to check first.
- Watch for a possible future collision, not a present one: if the parked browser-VM idea is ever revived with the ProDesk as its guest host, that would compete with the router host role for the same machine. Gustavo's adopted design already resolves the priority — VPS-primary, ProDesk only as fallback — so do not raise it unless he reopens that design.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, Deco mesh staying as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com / bruno-vps) with the home ProDesk.

## Already Covered in Main Chat

- Nov 1 survey-game design adopted in main chat: VPS-primary minimal browser VM, ProDesk guest fallback with host desktop-less, dynamically selectable tailnet exit per session, Gustavo vouches at human-only moments — parked until the evening of Nov 1 at his instruction.
- No main-chat turn in this window mentioned the SFF router build itself, OPNsense/Proxmox progress, or the i226.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-31 study note in full (twenty-ninth pass: no-change day, closure candidacy, PCIe-slot risk, no goal mentions that window) and the goal's `GOAL.md` (original spec, hard ceilings, Proxmox workload plan); lineage confirmed via the `agent_notes/` directory listing (2026-10-02 through 2026-10-31).
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: "edge router", "ProDesk", "i226", "OPNsense" — hits in 29 prior notes (2026-10-02 through 2026-10-31, except 2026-10-29). `briefs/` is empty: no Letter has ever gone out for this goal. Today's only adjacent topic, the ProDesk as browser-VM fallback, was already established in main chat on Nov 1, so it is not new to the user.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted beyond the conversation window — no wearable, repo, calendar, or message signal relevant to a closed, delivered hunt.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `GOAL.md`; `muse.context_fetch` (`conversation` and `goals` categories, with queries "SFF edge router NIC ProDesk OPNsense Proxmox", "i226 NIC router", "ProDesk 600 G4") over the window since 2026-10-31T19:59:39Z — the returned window is mudroom/Halloween/Just Tires/survey-game material with no router-build report; standing memory in the run context (SFF hunt closed 2026-10-14, ProDesk $98.17 shipped, ovolink dual-port i226 $40, build started 2026-10-21) consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome and any Proxmox/OPNsense progress are the user's own hands-on reports to await, not something research can resolve.
