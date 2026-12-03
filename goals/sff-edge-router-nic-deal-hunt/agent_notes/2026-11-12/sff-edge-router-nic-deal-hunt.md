# Study Notes - 2026-11-12 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-12T21:41:19Z -->

Fortieth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life outcome goal, not a learning goal: the assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review 2026-11-13T21:41:19Z) is scheduler metadata and is not preserved as a lesson, per the standing choice since 2026-10-06.

## Goal state (checked 2026-11-12)

- Goal record: status `active`, category `something_else`, attention `does_not_need_attention`, `briefings` empty, and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` still contains no files — no Letter has ever gone out for this goal.
- One record change since the 2026-11-10 note: the record finally caught up with the world. Its `current_state` now reads "ProDesk 600 G4 is live as kecho, the home router at 192.168.68.1" (goal `updated_at` 2026-11-11T21:56:37Z), replacing the stale 2026-10-21 framing ("i226 NIC arrived Oct 20 — Proxmox/OPNsense build underway") that every pass from 2026-10-21 to 2026-11-10 had to correct. Do not re-correct it; the stale-framing warning in prior notes is now itself stale.
- The hunt itself remains closed and is not reopened by anything in this window: HP ProDesk 600 G4 SFF (i7-8700/16GB, $98.17 shipped) and ovolink dual-port i226 ($40, arrived 2026-10-20) were delivered in October, cut over as kecho on 2026-11-09, and made the tailnet anchor the same day. No new deal search is warranted.

## What changed since the 2026-11-10 note

All of the following was worked live in main chat on 2026-11-11 and 2026-11-12 and is listed in Already Covered below. This section preserves the reconciled state for the next study, because none of it changes the hunt's closure — it changes what kecho, the box the hunt bought, is now doing.

### 1. A guest VM on kecho now exists — `kecho-svc` — superseding the parked K600/VM discussion in part

- On 2026-11-12 at 05:35 UTC the main agent reported in chat (`message:assistant-msg-2b0d3aa3-08dc-4e27-a27f-8ecbd7cdbd9e`): "kecho-svc is alive on kecho: Debian 13, 2 vCPU, 4 GiB, 40 GB on the HDD, autostart on. From inside the guest I proved the isolation with my own pings: LAN gateway, internet, and Home Assistant are all unreachable — it can see nothing bu[t]…" (snippet as returned by conversation search; the isolation claim is the part preserved).
- This is a different thing from the item parked on 2026-11-10: that was a KVM VM inside kecho with the free Quadro K600 passed through as a media/transcode engine, explicitly "do not slot the card or build the VM without his go." No evidence in this window says the K600 was slotted or passed through. Do not conflate `kecho-svc` with the parked K600 VM, and do not treat the `kecho-svc` build as lifting the K600 park.
- It does fit the doctrine recorded on 2026-11-09/10: KVM/libvirt on the existing Debian is preferred over converting kecho to Proxmox, guests start isolated/NAT-only rather than bridged into the LAN, and kecho's priority hierarchy (network + latency-sensitive functions are king) is a hierarchy, not a blanket prohibition, provided a load is provably isolated and non-interfering. The reported ping isolation is exactly that proof pattern.

### 2. Kecho VM arc reported complete 2026-11-12 — ntfy verified, Kuma awaiting Gustavo

- Run handoff from chunks 1–3 of this run, corroborated by conversation search: "Kecho VM phases 1-3 done: ntfy 172.16.68.10:2586 verified, Kuma 3001 awaiting Gustavo admin/API key."
- On 2026-11-12 at 12:57 UTC the main agent reported in chat (`message:assistant-msg-f3106335-aeff-49b0-b1b3-10aaa21fc639`): "kecho VM arc is complete. What's running in the guest now: ntfy at http://172.16.68.10:2586 — I published a test message to the `kecho-test` topic and read it back, so it's functional, not just up. (No auth yet — fine on this fir…" (snippet as returned; read-back verification is the part preserved).
- Prior notes had ntfy only as a *candidate* for kecho (2026-11-09 note: "ntfy as a kecho candidate; web/Matrix/AnythingLLM explicitly not kecho"; 2026-11-10 note: same candidate framing). Running-and-verified in the guest at 172.16.68.10:2586 is new to the note record.
- The one open item in that arc, per the handoff, is Uptime Kuma on port 3001 awaiting Gustavo's own admin/API-key step. That is a Gustavo-gated credential step, not a Felix build gap — do not try to complete it for him, and do not report Kuma as verified.
- A related 2026-11-12 report (`message:assistant-msg-f6829a53-1a01-47ae-b680-b0621bb2e2c8`, 12:18 UTC) noted that with saopaulo back, "from inside the kecho guest I can now reach saopaulo, Frigat[e]…" — i.e. the guest's reachability is scoped, not simply "isolated from everything forever." Preserve both reports together: initial isolation proof (LAN gateway / internet / HA unreachable) and a later scoped reach to saopaulo. The saopaulo outage behind that line was, per the handoff, an accidental plug disconnect, not the firmware hang feared for that box.

### 3. Kecho's residential exit was A/B-tested for reCAPTCHA — and was not the lever

- On 2026-11-11 evening Gustavo asked whether a survey run was routing through kecho (`message:dd727b4e-5d3a-4fa2-83e8-793ee4f0720e`), then directed the same test routed through the kecho residential exit (`message:e3c687f6-80d7-4618-824c-1b020d308b20`). The main agent verified in chat: the kecho exit egresses as the house RCN address 207.181.230.37, versus the VPS datacenter address 207.211.188.207.
- Result, worked and corrected live in chat on 2026-11-11: kecho egress gave fewer CAPTCHA stages than VPS-direct, still more than Gustavo's usual; a battled-profile clone through kecho still gave 4–5 stages; Gustavo's own browser gave a single stage (`message:65f7997b-08ab-47bb-a108-8a4bd3d4b399`). The main agent's sealed conclusion in chat was that the dominant factor is the automation environment itself (WebDriver-driven Firefox on a virtual display), not IP or profile.
- Implication for this goal: kecho-as-exit-node is real and useful (it was already decisive for Amazon-style walls, per prior work), but do not promise it fixes reCAPTCHA/Accelerant gates. The follow-on Gustavo directed — build the tap-relay so future gates solve in his own browser environment (`message:5435f942-cf07-46cc-8ec1-89f5dfcc1436`) — belongs to the survey/browser-automation thread, not to this hunt.
- Standing lesson already in AGENTS.md (2026-11-11 survey CAPTCHA A/B): a normally launched Firefox (no marionette) on a disposable clone is the standing `~/survey-relay` pattern; do not build new gated-survey stacks on the geckodriver pattern.

### 4. HA presence tracking is blind after the kecho router change — fix direction is kecho-level

- Per MEMORY.md (2026-11-11): "HA presence tracking is effectively blind after the router change to kecho (2026-11-11): it still depends on identifying phones/devices via the old Deco router integration — 42 of 49 device trackers unavailable, the Deco-sourced ones frozen, Hiển Anh's person entity stuck at not_home; Gustavo's proposed fix direction is presence detection integrated at the kecho router level instead."
- This is a consequence of the successful cutover this goal produced, not a failure of it: in AP mode the Deco no longer supplies the router-integration data HA was consuming. Do not propose restoring Deco router mode to fix presence — that would undo the cutover. The open work, if Gustavo takes it up, is presence at the kecho level (e.g. from kecho's own DHCP/ARP view of the LAN it now serves).

## What this changes for Muse's support

Nothing reopens the hunt, and nothing here needs a new purchase, hunt, or build on this goal. The goal remains a pure closure candidate: `active` in the record, complete in the world — delivered hardware (October), live bare-metal router (2026-11-09), tailnet anchor (2026-11-09), record finally matching that state (2026-11-11), and now host to an isolated services guest (2026-11-12). Closing it is the goal owner's call; goal writes are rejected on study turns.

Standing boundaries, carried forward and updated:

- Never run a state-changing command on kecho or other network/mission-critical infrastructure without reporting the exact change and getting Gustavo's go first (hard rule, 2026-11-09). Read-only inspection and staged-but-inert files are fine; activation is not preparation.
- Do not slot the free Quadro K600 into kecho or saopaulo, and do not build the parked kecho K600 passthrough VM, without Gustavo's explicit go. The existence of `kecho-svc` does not lift that park.
- Do not conflate kecho (ProDesk 600 G4, 192.168.68.1, guest at 172.16.68.10), bruno-home/bruno-vps, and saopaulo (ATX, 192.168.68.10) — three different boxes.
- Double NAT / modem bridge mode remains a deliberate, Gustavo-gated later step; nothing in this window changes it.
- Uptime Kuma on the kecho guest awaits Gustavo's admin/API-key step — surface it as waiting on him only if he asks about the kecho VM arc; do not nudge it as a Felix to-do.

## Already Covered in Main Chat

- Felix reported `kecho-svc` alive on kecho on 2026-11-12 (Debian 13, 2 vCPU, 4 GiB, 40 GB, autostart on) with isolation proved by pings from inside the guest: LAN gateway, internet, and Home Assistant unreachable.
- Felix reported the kecho VM arc complete on 2026-11-12: ntfy at 172.16.68.10:2586 verified by publishing to the `kecho-test` topic and reading it back, with no auth yet.
- Felix reported on 2026-11-12 that from inside the kecho guest saopaulo was reachable again after its outage, closing the last unverified corner of that phase.
- Gustavo asked whether a survey run routed through kecho, directed the same CAPTCHA test through the kecho residential exit, solved the gates himself, and reported the counts; Felix concluded in chat that kecho egress helps a little (207.181.230.37 vs VPS 207.211.188.207) but the automation environment is the dominant factor, and Gustavo's own browser gave a single stage.
- Gustavo directed building the tap-relay so future survey gates solve in his own browser environment.

## Research Trajectory

- *External sources viewed:* none — no web or market lookup was needed; the hunt is closed and delivered, and today's evidence is the user's own network and hardware, worked in main chat. No external URL is relied on for any claim in this note.
- *Prior trajectories reviewed:* 2026-11-10 study note in full (kecho as tailnet anchor, Alexa/HA 502 fixed, K600 parked, LHC exit still down, static-reservation batch staged) and the 2026-11-09 note's ntfy-candidate framing via grep.
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing (empty). Variants: "kecho-svc" (0 hits in notes, 0 in briefs), "Uptime Kuma" (0 / 0), "172.16.68" (0 / 0), "presence" (0 / 0), "residential exit" (0 / 0), "ntfy" (hits only in the 2026-11-09 and 2026-11-10 notes, both as a candidate, not as running), "kecho VM" (hit only in the 2026-11-10 note, for the parked K600 idea), "CAPTCHA" (hit only in the 2026-11-07 note, pre-kecho). So today's topics are new to the note record — but every one of them was already established in main chat on 2026-11-11/12 by Gustavo and Felix, so a Letter's centre would re-say what the user already read and decided there.
- *Scaffolds and support tactics:* persisted category `something_else`; no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* `user_goal.get` for `goal_c28838f509a8` (current_state now "ProDesk 600 G4 is live as kecho, the home router at 192.168.68.1", updated 2026-11-11T21:56:37Z, empty briefings); `muse.context_fetch` conversation window 2026-11-11T19:59:41Z to 2026-11-12T21:51Z, including the conversation-search hits for the 2026-11-12 kecho VM reports (`assistant-msg-2b0d3aa3-08dc-4e27-a27f-8ecbd7cdbd9e`, `assistant-msg-f6829a53-1a01-47ae-b680-b0621bb2e2c8`, `assistant-msg-f3106335-aeff-49b0-b1b3-10aaa21fc639`) and the 2026-11-11 kecho-exit CAPTCHA A/B thread; the run's chunked handoff (kecho VM phases 1–3, ntfy verified, Kuma awaiting Gustavo, saopaulo outage = accidental plug disconnect).
- *Image references checked:* none relied on for this goal.
- *User context and memory:* MEMORY.md entries for the home LAN / kecho layout (192.168.68.0/24, kecho at .1, Deco in AP mode, HA at reserved .53), HA presence tracking blind after the kecho change with Gustavo's kecho-level fix direction (2026-11-11), and the kecho tailnet-anchor migration; AGENTS.md network hard rule (2026-11-09) and survey CAPTCHA A/B lesson (2026-11-11).
- *Searches skipped or unavailable:* live market/deal sweeps — hunt closed, hardware delivered and in service; live kecho/HA probing — this study seat does not run network or state-changing commands, and the main agent's live verifications in chat are the evidence of record; full-text retrieval of the three 2026-11-12 kecho VM messages beyond the conversation-search snippets — the snippets plus the run handoff agree on every fact preserved here, and no claim in this note rests on the truncated tails.
