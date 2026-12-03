# Study Notes - 2026-11-14 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-11-14T20:39:58Z -->

Forty-first study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life outcome goal, not a learning goal: the assigned teach/novice task plan (retrieval prompt, worked example, practice task, rubric, transfer challenge, confidence check, next review 2026-11-15T20:39:58Z) is scheduler metadata and is not preserved as a lesson, consistent with every pass since 2026-10-06.

## Goal state (checked 2026-11-14)

- Goal record: status `active`, category `something_else`, attention `does_not_need_attention`, `briefings` empty, and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` still contains no files — no Letter has ever gone out for this goal.
- Record `current_state` unchanged since the 2026-11-12 note caught it up: "ProDesk 600 G4 is live as kecho, the home router at 192.168.68.1" (goal `updated_at` 2026-11-11T21:56:37Z).
- The hunt itself remains closed and is not reopened by anything in this window: HP ProDesk 600 G4 SFF (i7-8700/16GB, $98.17 shipped) and ovolink dual-port i226 ($40, arrived 2026-10-20) were delivered in October and cut over as kecho on 2026-11-09. No new deal search is warranted. What changed is, again, what the box the hunt bought is now doing — this time its guest VM.

## What changed since the 2026-11-12 note

All of the following was directed and worked live in main chat on 2026-11-14 and is listed in Already Covered below. It does not reopen the hunt; it extends the services guest first reported on 2026-11-12, and renames it.

### 1. The guest VM is now `thanglong` everywhere — guest hostname and libvirt domain

- On 2026-11-14 Gustavo corrected the main agent: "Thanglong is the hostname of the VM inside ke cho" (`message:32848ee6-93d0-4819-8d5c-62bef5a72479`, 2026-11-14T17:33:54Z / 11:33 AM CST). The main agent checked kecho live and pushed back: at that moment there was exactly one VM and it was still `kecho-svc` as both libvirt domain and guest hostname — no thanglong existed yet. That push-back matters: the name had been in the 2026-11-11/12 build spec Gustavo approved, but it had never been applied.
- Gustavo then directed explicitly: "Rename both the VM hostname and the libvirt domain to thanglong" (`message:5ca6b691-48ab-475d-adff-ed758a801e1e`, 2026-11-14T17:35:07Z / 11:35 AM CST).
- Reported done and verified after a full reboot (`message:assistant-msg-0e73f3f5-c318-445e-9172-762e98932175`): guest hostname `thanglong` (hostnamectl, plus a cloud-init `preserve_hostname` guard so it cannot revert — the reboot proved it sticks); libvirt domain `kecho-svc` → `thanglong` (domain XML backed up on kecho first, clean shutdown for the rename, autostart still enabled); IP 172.16.68.10 and pinned MAC unchanged; disk file still named `kecho-svc.qcow2` (filename only). Services back up after ~1 minute down: Docker, ntfy (200), Uptime Kuma (302), CUPS (200), Avahi active. Router networking, dnsmasq and firewall on kecho itself were not changed.
- Name meaning, from the same thread: Thanglong = Thăng Long, Hanoi's old walled imperial citadel city. Older docs and specs saying `kecho-svc` refer to this same VM.
- Supersession to carry forward: do not call this guest `kecho-svc` in new work. `kecho` is the ProDesk host/router at 192.168.68.1; `thanglong` is its guest at 172.16.68.10; `saopaulo` (192.168.68.10 on the LAN) and bruno-home are different boxes again. The CUPS queue, when created, will advertise as `canon @ thanglong`.

### 2. CUPS print server prepped inside thanglong — not on baremetal

- Gustavo on 2026-11-14: "Kecho should host a cups server and whatever makes it easy for using the printer, for Mac, Linux iPhone and Android. The printer must be offline now, but you can prepare things for when it's back" (`message:5bbde4b8-4960-40b4-b441-a6221ab46ba8`, 11:19 AM CST), then clarified: "Not baremetal. In the VM, or make a new one" (`message:c34d7f6a-cac2-42bd-b62e-882d41003eba`).
- Decision taken in chat: use the existing guest, no new VM — it had headroom (reported 3.3 GiB RAM free, 35 GB disk, load ~0) alongside ntfy and Uptime Kuma, and the kecho host stays a pure router, untouched. This fits the standing kecho doctrine (priority hierarchy, isolated guests) and the network hard rule.
- Verified live in chat (`message:assistant-msg-cf67a079-039a-4ec6-b376-d2cfd67c7326`): CUPS + cups-filters + driverless IPP Everywhere + Gutenprint fallback + Avahi installed in thanglong; cups and avahi-daemon active and enabled, scheduler running, listening on 631, sharing / remote admin on, web UI answering 200 at http://172.16.68.10:631/. ntfy and Uptime Kuma in the same VM untouched and healthy.
- No queue yet, on purpose. The printer is a Canon at reserved 192.168.68.81 (`canon-printer`, MAC b4:8c:9d:fc:d0:0c), confirmed offline on 2026-11-14 from both kecho and the VM (no ping; 631/9100/515/80/443 all closed), and its exact model is not recorded anywhere — do not guess it. A staged script in the guest (`~/add-printer-when-back.sh` in the guest) probes the printer when it returns, reads its real model/capabilities, creates the shared driverless `canon` queue, and prints a test page.
- Plan file: `~/workspace/kecho-router/cups-print-server-plan-2026-11-14.md`.

### 3. Scan landing prepped in thanglong — one folder, push and pull

- Gustavo on 2026-11-14: "Also, I want a setup so I can scan things easily and have them available and ready straight from the scanner" (`message:3a352a89-5000-4106-ade5-dab49294ef1f`, 11:43 AM CST).
- Ready and verified in chat (`message:assistant-msg-f4649939-1c4b-4fb3-a616-149c7f431e37`): sane-airscan + Samba installed; scans land in `/srv/scans` in thanglong via share [scans] (`smb://172.16.68.10/scans`), openable from Mac, Linux, iPhone (Files) and Android. A dedicated SMB account `scanpush` was created for push-from-panel — named `scanpush`, not `scanner`, because SANE owns a system group named `scanner` (the first attempt silently failed on that collision, its install-log trace was scrubbed and the password rotated). The credential exists only in the guest at `/home/felix/scan-smb-cred.txt` (mode 600) — never reproduce it, and it is not in chat or memory. Round-trip verified from inside the guest: a test file pushed through the share landed and pulled back identical.
- Staged for the printer's return (`~/add-scanner-when-back.sh` in the guest): probe the Canon's actual scan capabilities first — some Canons do Scan-to-SMB from the panel, some are eSCL/airscan-pull only, some only talk to Canon PC utilities; that is unverified until the unit is back — then register the panel destination (host 172.16.68.10, share `scans`, user `scanpush`) or wire the pull path accordingly. `scanimage` finds no scanner now, as expected while it is offline.
- Paperless-ngx layer on top of the landing folder was offered on 2026-11-14; Gustavo's decision is pending. Do not treat it as adopted.
- Plan file: `~/workspace/kecho-router/scans/scan-setup-plan-2026-11-14.md`.

### 4. Two network openings remain gated on Gustavo's go — neither done

Per the network hard rule (2026-11-09: never run a state-changing command on network/mission-critical infrastructure without reporting the exact change and getting his go first; activation is not preparation):

1. Firewall LAN → guest: add tcp 631 (printing) and tcp 445 (scans) to the LAN→VM rule — today it allows only 22, 2586, 3001 in the terms reported in chat. Tailnet → VM is already open, so remote access works before this. The main agent's recommendation in chat was to wait on 631 until a queue exists.
2. iPhone AirPrint discovery: Mac/Linux/Android can add `ipp://172.16.68.10:631/printers/canon` manually, but AirPrint has no manual add — it needs mDNS reflected from the guest segment onto the LAN. Reflector-on-host vs. a LAN-bridged second guest interface is undecided, and is best decided after the Canon's model/AirPrint capability is known; if the Canon is AirPrint-native, direct printing may not need the reflector at all.

## What this changes for Muse's support

- Nothing reopens the hunt, and no purchase is implied. The goal remains a pure closure candidate: active in the record, complete in the world — hardware delivered (October), live router (2026-11-09), services guest built (2026-11-12), and now that guest renamed and extended with print/scan prep (2026-11-14). Closing it is the goal owner's call; goal writes are rejected on study turns.
- When the Canon printer returns, the next agent's job is the staged ~5-minute runs in thanglong (identify model/capabilities, create the `canon` queue, test page; probe scan capabilities, register the destination) — plus surfacing the two gated network changes above for Gustavo's explicit go, not performing them unasked.
- Use the name `thanglong` for the guest in all new references; treat `kecho-svc` in older files as the same VM.
- Standing boundaries carried forward: no state-changing network commands without Gustavo's go; do not slot the parked Quadro K600 or build its passthrough VM without his go (the thanglong services work does not lift that park); Uptime Kuma still awaits Gustavo's own admin/API-key step from the 2026-11-12 arc — do not complete it for him.

## Already Covered in Main Chat

- Gustavo directed a CUPS server for Mac/Linux/iPhone/Android on 2026-11-14, specified "not baremetal, in the VM," and Felix built it in the existing guest VM instead of a new one, keeping kecho as a pure router.
- Felix reported CUPS verified live in the guest on 2026-11-14: cups and avahi active/enabled, listening on 631, web UI 200 at 172.16.68.10:631, no queue yet because the Canon at 192.168.68.81 is offline and its model is unrecorded, with a staged script to identify it and create the `canon` queue when it returns.
- Felix flagged the two gated items in chat: the LAN→guest firewall opening for tcp 631, and the AirPrint mDNS discovery choice (reflector vs. LAN-bridged second interface), to be decided after the printer's model is known.
- Gustavo said the VM inside kecho is named thanglong; Felix checked live, pushed back that it was still kecho-svc at that moment, and Gustavo directed renaming both the guest hostname and the libvirt domain to thanglong.
- Felix reported the rename done and verified after reboot on 2026-11-14: hostname and domain both thanglong, IP/MAC/autostart unchanged, Docker/ntfy/Kuma/CUPS/Avahi all back up, router untouched.
- Gustavo asked for easy scanning straight from the scanner; Felix reported the scan landing prepped in thanglong: /srv/scans via the `scans` SMB share, dedicated `scanpush` account with its credential only in the guest, round-trip verified, sane-airscan installed, staged probe script for the Canon's return, tcp 445 opening gated, and a Paperless-ngx layer offered with decision pending.

## Research Trajectory

- *External sources viewed:* none — no web or market lookup was needed; the hunt is closed and delivered, and today's evidence is the user's own network, printer, and VM, worked in main chat. No external URL is relied on for any claim in this note.
- *Prior trajectories reviewed:* 2026-11-12 study note in full (record caught up to kecho-live state, kecho-svc guest built, ntfy verified / Kuma awaiting Gustavo, kecho-exit CAPTCHA A/B, HA presence blind spot) and the 2026-11-09 note's CUPS grep hit (a false substring hit in unrelated cutover text, not a print server).
- *Repetition search (pre-ruling):* grep-style shell search over `workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus the `briefs/` filename listing (empty). Variants: "thanglong" (0 hits in notes, 0 in briefs), "CUPS" (1 hit, the 2026-11-09 false substring noted above), "print server" (0 / 0), "Canon" (0 / 0), "scanning" / "scans" / "scanpush" (0 / 0), "kecho-svc" (hit only in the 2026-11-12 note, as the guest's then-current name). So the rename, print, and scan topics are new to the note record — but every one of them was directed by Gustavo and reported verified in main chat on 2026-11-14, so a Letter's centre would re-say what the user already read and decided there.
- *Scaffolds and support tactics:* persisted category `something_else`; no matched registry tactics. The assigned novice-band teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* `user_goal.get` for `goal_c28838f509a8` (current_state "ProDesk 600 G4 is live as kecho, the home router at 192.168.68.1", updated 2026-11-11T21:56:37Z, empty briefings); `muse.context_fetch` conversation window 2026-11-13T19:59:40Z to 2026-11-14T20:41:38Z, including the 2026-11-14 thanglong/CUPS/scan thread (`message:5bbde4b8-4960-40b4-b441-a6221ab46ba8`, `message:c34d7f6a-cac2-42bd-b62e-882d41003eba`, `message:32848ee6-93d0-4819-8d5c-62bef5a72479`, `message:5ca6b691-48ab-475d-adff-ed758a801e1e`, `message:3a352a89-5000-4106-ade5-dab49294ef1f` and the assistant verification reports cited in the body).
- *Image references checked:* none relied on for this goal.
- *User context and memory:* MEMORY.md entries confirming the thanglong rename (2026-11-14, hostname and libvirt domain, verified after reboot, IP 172.16.68.10 unchanged), the CUPS prep inside thanglong (Canon at 192.168.68.81 offline, model unknown, nft openings gated), and the scan landing prep (`scanpush` account, credential only in the guest); AGENTS.md network hard rule (2026-11-09).
- *Searches skipped or unavailable:* live market/deal sweeps — hunt closed, hardware delivered and in service; live kecho/thanglong probing — this study seat does not run network or state-changing commands, and the main agent's live verifications in chat are the evidence of record; the Canon's model and scan capabilities — unknowable until the printer returns, explicitly staged rather than guessed.
