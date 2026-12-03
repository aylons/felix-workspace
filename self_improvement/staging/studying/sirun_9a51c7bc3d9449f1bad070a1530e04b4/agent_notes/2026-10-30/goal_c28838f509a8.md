# Study Notes - 2026-10-30 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-30T20:08:19Z -->

Twenty-eighth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). This is an ordinary life outcome goal — a marketplace deal hunt that already closed — not a learning goal. The assigned teach/novice task plan (retrieval prompt, worked example, practice task, feedback rubric, transfer challenge, confidence check, next review at 2026-10-31T20:08:19Z) is scheduler metadata for this non-learning goal and is not preserved here; that standing choice dates back to the 2026-10-06 pass.

## Goal state (checked 2026-10-30 ~15:08 CDT)

- Goal record: status `active`, attention `does_not_need_attention`; `current_state` (goal_update_006852889c06, effective 2026-10-21T14:16:59Z): "The i226 NIC arrived Oct 20, so the INR case is off and Gustavo started the Proxmox/OPNsense build on the ProDesk 600 G4." Last goal activity remains 2026-10-21T14:16:59Z. Nothing in the 2026-10-29 to 2026-10-30 window contradicts it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` has no files: no Letter has ever gone out for this goal.
- Prior note lineage: 2026-10-02 through 2026-10-28, one per day. The 2026-10-28 pass (twenty-seventh) recorded a sixth consecutive no-change day, reaffirmed pure closure candidacy, carried the PCIe-x16-slot risk, and recorded the expanded home-cabling scope from main chat.
- Cron associations still on the record: stale `sff-nic-deal-watch` and `market-snapshot-rule-reminder` (flagged since 2026-10-14), and the stood-down `i226-nic-inr-filing-reminder`. Out of scope for this turn; goal write actions are rejected on study turns.

## What changed in this window (2026-10-29T01:19Z to 2026-10-30T20:08Z)

Nothing on this goal itself.

- **No direct goal mentions in main chat.** Keyword searches over the conversation window for `SFF edge router ProDesk OPNsense Proxmox`, `ProDesk 600 G4 i226 NIC`, and `edge router build` returned no turn naming the ProDesk, OPNsense, Proxmox, or the i226. The window's talk was the cats' vet work and Hill's Biome food, the mudroom enclosure v3.2/v3.3 cost-cutting, Halloween planning for Saturday 2026-10-31, the Christmas facade pixel-light design, the Tasker/bancada generator fix, the Temu ESP32/CAN order, and the car power spec — none of it router hardware.
- **Adjacent infrastructure facts, already covered in main chat, do not change this goal:**
  - Tailscale: Gustavo confirmed 2026-10-29 that Tailscale is already deployed everywhere on his devices (one tailnet: bruno-vps/Faifo, Home Assistant, a hackerspace exit node, his phone, his wife's phone) and that Felix's join as device "muse" completed. Tailscale was listed in this goal's original plan as a possible infra LXC sidecar on the ProDesk, but the confirmation was about the existing tailnet, not about the ProDesk build, and it names no change to the router, the i226, or the closed hunt.
  - Steel wire: in the 2026-10-30 Christmas-lights discussion Gustavo and the main agent referenced the 316 stainless steel wire/rope he already bought (recorded in main chat at $10.45 from Temu) as the mount for facade pixel lights. That is the same family of steel-wire work as the house-to-garage runs recorded on 2026-10-28, but applied to lights, not to an Ethernet hitchhike run, and it does not touch this goal's hardware.
  - VPS merchant access (felix-browser on bruno-vps, verified 2026-10-29) is VPS infrastructure, explicitly not to be conflated with the home ProDesk — a standing boundary from prior passes.
- No market/deal activity for this goal: the hunt stays closed; nothing to sweep.

## What this changes for the goal

Nothing material. This study only re-confirms the standing state preserved in the 2026-10-21 through 2026-10-28 notes: both halves of the build are bought and delivered (HP ProDesk 600 G4 SFF i7-8700/16GB, $98.17 shipped; ovolink dual-port i226, $40, arrived 2026-10-20), the watch is retired, and the outcome the goal was created to produce is fully achieved. This is another consecutive no-change pass. The goal remains a pure closure candidate — `active` with nothing left to do on the hunt itself; closing it is the goal owner's call.

Remaining support value, if the goal stays open — unchanged from prior passes:

- The one open hardware risk still stands: the ProDesk's PCIe x16 slot is untested and the i226 needs it. If the build hits a slot problem, the return window is the backstop to check first.
- Build-side follow-ups (POST/RAM/Ethernet tests, OPNsense + Proxmox headless, onboard GbE = WAN1, i226 = WAN2 + LAN trunk, Deco mesh staying as APs, boot from his old laptop 2.5" SATA SSD) remain his work, not this goal's monitoring work.
- Standing boundaries unchanged: do not suggest an NVMe/new boot drive (old-laptop-SSD decision is explicit); do not propose a new SFF/NIC hunt or surface spare-NIC deals; do not conflate the VPS (ssh.aylons.com / bruno-vps) with the home ProDesk.

## Already Covered in Main Chat

- Gustavo, 2026-10-29: Tailscale is already deployed everywhere on his devices and Felix's join to the tailnet as device "muse" completed — covered in main chat, not a ProDesk build report.
- Main agent and Gustavo, 2026-10-30: the already-bought steel wire will carry facade pixel lights for the Christmas display, mounted via intermediate strips so nothing attaches directly to the vinyl — covered in main chat.
- No main-chat turn in this window mentioned the SFF router, the ProDesk, OPNsense, Proxmox, or the i226 at all.

## Research Trajectory

- *External sources viewed:* none — closed hunt, delivered hardware, build in the user's hands; no market data or spec lookup needed today, and the adjacent threads (Tailscale, steel wire, VPS browser) were established in main chat itself.
- *Prior trajectories reviewed:* the 2026-10-28 study note in full (twenty-seventh pass: no-change day, closure candidacy, PCIe-slot risk, expanded cabling scope) and the 2026-10-27 note (twenty-sixth pass); lineage confirmed as one note per day 2026-10-02 to 2026-10-28 via the agent_notes directory listing.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing. Variants: (1) "edge router" — 27 files, notes 2026-10-02 through 2026-10-28; (2) "ProDesk" — 22 files; (3) "i226" — 27 files; (4) "OPNsense" — 22 files; (5) "Tailscale" — 1 file, the 2026-10-05 note; (6) "steel wire Ethernet" — 0 files. `briefs/` is empty: no Letter has ever gone out for this goal. Today's evidence adds no new topic on any of these; the adjacent Tailscale and steel-wire material was already delivered to the user in main chat.
- *Scaffolds and support tactics:* persisted category `something_else`, no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted beyond the conversation window — no wearable, repo, calendar, or message signal relevant to a closed, delivered hunt.
- *Image references checked:* none — no goal-relevant images today; the facade photo discussed 2026-10-30 belongs to the Christmas-lights project, not this goal.
- *User context and memory:* `user_goal.get` (state, empty briefings, the 2026-10-21 arrival update, cron associations); `muse.context_fetch` (`conversation` category) over 2026-10-29T01:19:12Z to 2026-10-30T20:13:20Z plus three keyword searches (SFF/ProDesk/OPNsense/Proxmox terms, ProDesk/i226, edge router build) — zero direct goal mentions; standing memory (SFF hunt closed 2026-10-14: ProDesk 600 G4 $98.17 shipped, ovolink dual-port i226 $40 arrived 2026-10-20, build started 2026-10-21, OPNsense + Proxmox headless, dual-WAN plan, Deco mesh as APs, no managed switch yet; Tailscale deployed everywhere and Felix joined as "muse", confirmed 2026-10-29) consistent with the goal record.
- *Searches skipped or unavailable:* web search and live market checks — nothing to look up on a closed, delivered hunt; the PCIe-slot outcome and any Proxmox/OPNsense progress are the user's own hands-on reports to await, not something research can resolve.
