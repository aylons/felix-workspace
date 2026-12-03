# Study Notes - 2026-10-31 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-31T20:10:04Z -->

Twenty-ninth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review at 2026-11-01T20:10:04Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-31 ~15:10 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Last goal activity remains 2026-10-21T14:16:59Z. Nothing in the 2026-10-30 to 2026-10-31 window contradicts it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage: 2026-10-02 through 2026-10-30, one per day except 2026-10-29 (no note that day; the 2026-10-30 pass covered the 2026-10-29 to 2026-10-30 window). The 2026-10-30 pass recorded another no-change day, reaffirmed pure closure candidacy, and carried the PCIe-x16-slot risk forward.
- Cron associations still on the record: stale `sff-nic-deal-watch` and `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn; goal write actions are rejected on study turns.

## What changed in this window (2026-10-30T19:59:39Z to 2026-10-31T20:10:04Z)

Nothing on this goal itself.

- **No direct goal mentions in main chat.** Keyword searches over the conversation window for `SFF edge router ProDesk OPNsense Proxmox`, `i226 NIC ProDesk 600 G4`, and `edge router build` returned no turn naming the ProDesk, OPNsense, Proxmox, or the i226. The window's talk was Halloween with Leo (Harley Clarke Mansion on 2026-10-30, the 2026-10-31 parade and trick-or-treating), the mudroom enclosure merge to the FRP-roof baseline and its Menards procurement, the Just Tires Tuesday 2026-11-03 appointment, Tool Library holds for Sunday 2026-11-01, and gift-card checks for the mudroom stores — none of it router hardware.
- **No adjacent infrastructure fact changes this goal.** The window's agent-infrastructure work (the new browser-automation domain, the ComEd bill automation build with bancada, Felix's VPS browser) is VPS/agent infrastructure, explicitly not to be conflated with the home ProDesk — a standing boundary from prior passes. No Tailscale, cabling, or LAN item in this window named the router build either.
- No market/deal activity for this goal: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing material. This study only re-confirms the standing state preserved in the 2026-10-21 through 2026-10-30 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, genuine, arrived 2026-10-20), the deal watch is retired, and the outcome the goal was created to produce is fully achieved. This is another consecutive no-change pass. The goal remains a pure closure candidate — `active` with nothing left to do on the hunt itself; closing it is the goal owner's call, not this study's.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested and the i226 needs it. If the build hits a slot problem, the return window is the backstop to check first.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh staying as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com / bruno-vps) with the home ProDesk.

## Already Covered in Main Chat

- None found — no main-chat turn in this window mentioned the SFF router, the ProDesk, OPNsense, Proxmox, or the i226 at all.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today.
- *Prior trajectories reviewed:* the 2026-10-30 study note in full (twenty-eighth pass: no-change day, closure candidacy, PCIe-slot risk, adjacent Tailscale/steel-wire material already covered in main chat) and the 2026-10-28 note (twenty-seventh pass, including the expanded home-cabling scope); lineage confirmed via the `agent_notes/` directory listing.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router" — 28 files, notes 2026-10-02 through 2026-10-30; (2) "ProDesk" — 23 files; (3) "i226" — 28 files; (4) "OPNsense" — 23 files; (5) "Proxmox" — 23 files; (6) "closure" — 18 files. `briefs/` is empty: no Letter has ever gone out for this goal. Today's evidence adds no new topic on any of these variants.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted beyond the conversation window — no wearable, repo, calendar, or message signal relevant to a closed, delivered hunt.
- *Image references checked:* none — no goal-relevant images today.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `GOAL.md` (original spec, hard ceilings, Proxmox workload plan); `muse.context_fetch` (`conversation` category) over 2026-10-30T19:59:39Z to 2026-10-31T20:11:04Z plus three keyword searches (SFF/ProDesk/OPNsense/Proxmox terms, ProDesk/i226, edge router build) — zero direct goal mentions; `muse.memory_search` confirming standing memory (MEMORY.md: SFF hunt closed 2026-10-14 — ProDesk 600 G4 $98.17 shipped, ovolink dual-port i226 $40 arrived 2026-10-20, build started 2026-10-21, OPNsense + Proxmox headless, dual-WAN failover with onboard GbE = WAN1 and i226 = WAN2 + LAN trunk, Deco mesh as APs, no managed switch yet; old laptop 2.5" SATA SSD as boot drive) consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome and any Proxmox/OPNsense progress are the user's own hands-on reports to await, not something research can resolve.
