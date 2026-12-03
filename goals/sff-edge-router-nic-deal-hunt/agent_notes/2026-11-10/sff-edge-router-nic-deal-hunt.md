# Study Notes - 2026-11-10 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-10T22:36:54.896910+00:00 -->

Thirty-ninth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life outcome goal, not a learning goal: the assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review 2026-11-11T22:36:57Z) is scheduler metadata and is not preserved as a lesson, per the standing choice since 2026-10-06.

## Goal state (checked 2026-11-10)

- Goal record unchanged: status `active`, category `something_else`, attention `does_not_need_attention`, last activity 2026-10-21T14:16:59Z. Its `current_state` still says the i226 NIC arrived 2026-10-20 and Gustavo "started the Proxmox/OPNsense build on the ProDesk 600 G4" (`goal_update_006852889c06`). That framing has been superseded in the world since 2026-11-09 (see prior note): the box is kecho, a bare-metal Debian 13 router at 192.168.68.1, live and routing the house. No goal timeline entry records the cutover or anything after it.
- `briefings` is empty and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` contains no files: no Letter has ever gone out for this goal.
- The hunt itself remains closed: HP ProDesk 600 G4 SFF (i7-8700/16GB, $98.17 shipped) and ovolink dual-port i226 ($40, arrived 2026-10-20) were delivered in October. No new deal search is warranted.

## What changed since the 2026-11-09 note

The 2026-11-09 note left three kecho-adjacent items open: (1) Tailscale on kecho staged after a 24-48h soak, not done; (2) Alexa -> Home Assistant via home.aylons.com returning 502, with a HA Tailscale add-on restart proposed, not done; (3) double NAT / bridge mode as a later deliberate step. Two of the three resolved in main chat on 2026-11-09; the third is unchanged.

### 1. Kecho is now the tailnet anchor - supersedes "staged, not done"

- Per MEMORY.md and the run handoff: "Kecho tailnet-anchor migration COMPLETED 2026-11-09: Gustavo approved kecho's subnet route (192.168.68.0/24) and exit node in the admin console, Felix verified both functionally and added the nftables forwarding rules on kecho; Felix's LAN access now routes through kecho alone with no Home Assistant involvement."
- Home Assistant's exit node was left switched on as a hot standby; its demotion is deferred until kecho has soaked for a few days. The nginx door at home.aylons.com points at HA's node :8123 and does not move automatically.
- Implication for support: do not re-propose "install Tailscale on kecho after a soak" as an open step. The open tailnet items are now the soak/demotion decision and the separate LHC exit problem (below), not kecho's own enrolment.

### 2. Alexa -> HA path fixed - supersedes the 502 open item

- On 2026-11-09 at Gustavo's explicit request ("Restart the Tailscale add-on on Home Assistant for me now (via the LAN-side API) and re-verify Alexa's path", `message:ff46f39e-6f23-4c72-a688-a2696105511b`), Felix restarted HA's Tailscale add-on and verified end to end in chat: tailnet TCP to HA :8123 open again, home.aylons.com/api/ returning 401 from HA itself rather than 502, and a fresh direct Tailscale session flowing. Durable lesson recorded in chat and MEMORY.md: whenever the LAN changes shape under HA, its Tailscale add-on needs a restart to re-settle.
- This was a Gustavo-authorised state change, consistent with the 2026-11-09 hard rule (never run a state-changing command on network/mission-critical infrastructure without reporting the exact change and getting his go first).

### 3. Quadro K600 - asked, answered, and parked (2026-11-10, main chat)

- Gustavo asked on 2026-11-10: "Would a quadro k600 have any value for us, on kecho or elsewhere?" (`message:d20c4f74-6140-4599-a53d-08c7b31013af`). Felix's answer in chat: no for kecho (its i7-8700 UHD 630 already beats the K600 for video, with Quick Sync HEVC/VP9, near-zero idle, no fan; the K600 adds ~41W, takes a PCIe slot, and is on the legacy Kepler driver branch) and no for saopaulo (Frigate/Jellyfin already on the 13600K UHD 770, AI services on the RTX 3060 12GB; CUDA Compute Capability 3.0 is dropped by modern CUDA/PyTorch, 1GB VRAM, ~0.34 TFLOPS, first-gen NVENC H.264-only).
- Gustavo then said he has the card for free (`message:23b021da-a9fc-4730-ac36-18240b4947eb`); Felix's revised advice was to keep it only as a bench diagnostic spare (low-profile, single-slot, DVI+DP display-out for POST-testing / a no-iGPU board), labelled in an anti-static bag, with a 2-minute video-out/fan check next time a non-critical box is open, and e-waste it if it fails.
- Gustavo pushed back that he had hoped it could add processing power for a Proxmox VM (`message:7aeb4b86-ef63-4ed9-b53e-c63925844c7b`); Felix explained in chat why passthrough does not change the arithmetic above, and named the classes that would actually deliver a second-GPU workload (Arc A310-class for transcode/OpenVINO, Turing-class e.g. T600 / GTX 1650 for CUDA+NVENC) without recommending a purchase.
- MEMORY.md records a related, Gustavo-owned exploration in parallel: rehabilitating his Lenovo Yoga 2 Pro (3200x1800 panel, Linux, tablet-first, candidate HA kiosk role) comes first, and a KVM VM inside kecho with the K600 passed through as a media/transcode engine for the projector / dumb devices (1080p H.264 targets), with kecho's UHD 630 reserved for real-time voice, is "UNDECIDED and parked by Gustavo: do not slot the card or build the VM without his go." Both records agree on the operative rule: the card is not installed anywhere, and no kecho VM build happens without Gustavo's go. Note also his doctrine clarification the same day: kecho's priority hierarchy (network + latency-sensitive functions are king) is not a blanket prohibition on other loads, provided a load is provably isolated and non-interfering - but that revisability does not itself authorise the K600 VM.

### 4. Follow-on network seams still open (from the run handoff, not new goal work)

- LHC exit node (`bruno-lhc-exit`): retest 2026-11-10 06:32 CST, after the LHC network manager said he had made a change and started a tag system, was still down with the identical `rejected due to acl` log; `aylons-lhc` still has no tags and self/exit-node still absent from srcs - likely the node was never tagged/covered by the new tag-based grant. Fix must come from LHC admins. This is a separate exit path, not kecho's tailnet enrolment.
- Static-reservation batch 1 was staged, not applied, in the handoff record (cameras .76/.78, Pi-hole .87, printer .81, uptown .97; HA .53 and four Tuya bulbs already reserved). Do not report it as applied.
- A tentative WireGuard hub move to kecho, service-placement decisions (ntfy as a kecho candidate; web/Matrix/AnythingLLM explicitly not kecho), and double NAT / modem bridge mode all remain deliberate, Gustavo-gated decisions. None changes the closure picture for this hunt goal.

## What this changes for Muse's support

Nothing reopens the hunt, and nothing here needs a new purchase, hunt, or build. The goal remains a pure closure candidate: `active` in the record, complete in the world - first as delivered hardware (October), then as a live bare-metal router (2026-11-09), now also as the tailnet anchor (2026-11-09). Closing it is the goal owner's call; goal writes are rejected on study turns.

Standing boundaries, updated:

- Never run a state-changing command on kecho or other network infrastructure without reporting the exact change and getting Gustavo's go first (hard rule, 2026-11-09). Read-only inspection and staged-but-inert files are fine; activation is not preparation.
- Do not slot the free Quadro K600 into kecho or saopaulo, and do not build the parked kecho KVM/K600 VM, without Gustavo's explicit go.
- Do not conflate kecho (ProDesk 600 G4, 192.168.68.1), bruno-home/bruno-vps, and saopaulo/housebrain (ATX, 192.168.68.10) - three different boxes.
- Do not repeat the goal record's "Proxmox/OPNsense build" framing for kecho, and do not suggest Pi-hole as the DNS answer without noting the settled AdGuard-on-kecho design from the 2026-11-09 note (nothing installed/flipped there in this window).

## Already Covered in Main Chat

- Gustavo asked whether a Quadro K600 would have any value on kecho or elsewhere; Felix answered no for kecho and saopaulo, with the UHD 630/770, wattage, slot, driver, CUDA 3.0, and NVENC reasons above.
- Gustavo said he has the K600 for free; Felix advised keeping it only as a labelled bench diagnostic spare, with a brief video-out/fan check, and e-wasting it if it fails.
- Gustavo said he had hoped it could be extra processing power for a Proxmox VM; Felix explained passthrough does not change its compute/transcode limits and named the card classes that would actually serve a second-GPU workload.
- Gustavo directed, and Felix executed and verified, the restart of Home Assistant's Tailscale add-on on 2026-11-09, restoring Alexa's path to HA (401 not 502, tailnet :8123 open).
- The kecho tailnet-anchor migration (subnet route 192.168.68.0/24 + exit node approved by Gustavo, verified by Felix, nftables forwarding added, HA exit left as hot standby) was completed and recorded on 2026-11-09, per MEMORY.md and the run handoff.

## Research Trajectory

- *External sources viewed:* none - no web or market lookup was needed; the hunt is closed and delivered, and today's evidence is the user's own network and hardware, worked in main chat. No external URL is relied on for any claim in this note.
- *Prior trajectories reviewed:* 2026-11-09 study note in full (cutover completion, architecture pivot to bare-metal Debian, open items: Tailscale-on-kecho staged, Alexa 502, double NAT); GOAL.md (original hunt spec, ceilings, and the now-superseded Proxmox/OPNsense workload plan).
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing (empty). Variants: "Quadro K600" (0 hits in notes, 0 in briefs), "kecho Tailscale" (0 / 0), "subnet route" (hit only in the 2026-11-09 note, where it was a future staged step), "exit node" (hits in 2026-10-30, 2026-11-02, 2026-11-09 notes, all pre-completion), "static reservation" (0 / 0), "LHC exit" (0 / 0). So today's topics are new to the note record - but every one of them was already established in main chat on 2026-11-09/10 by Gustavo and Felix, so a Letter's centre would re-say what the user already read and decided there.
- *Scaffolds and support tactics:* persisted category `something_else`; no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* `user_goal.get` for `goal_c28838f509a8` (stale 2026-10-21 state, empty briefings); `muse.context_fetch` conversation window 2026-11-09T19:59:39Z to 2026-11-10T22:59:15Z (HA Tailscale restart thread); the run's chunked evidence / chunk 4 (K600 exchange, 2026-11-10 19:53-19:58 CST) and the chunks 1-3 handoff (kecho tailnet completion, LHC retest, static batch staged).
- *Image references checked:* none relied on for this goal.
- *User context and memory:* MEMORY.md entries for the kecho tailnet-anchor migration (completed 2026-11-09), the Yoga 2 Pro / free K600 idea (parked, do not slot or build without Gustavo's go, 2026-11-10), the kecho doctrine clarification, and the home LAN layout; AGENTS.md network hard rule (2026-11-09); STUDYING.md projection (goal in study, novice band, mastery not yet estimated).
- *Searches skipped or unavailable:* live market/deal sweeps - hunt closed, hardware delivered and in service; live kecho/HA probing - this study seat does not run network or state-changing commands, and the main agent's live verifications in chat are the evidence of record; web search on the K600 - its specs and verdict were already worked in main chat from Felix's in-chat analysis, and no new external claim is introduced here.
