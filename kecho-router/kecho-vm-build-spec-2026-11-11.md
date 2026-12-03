# Kecho services VM — build spec (2026-11-11, Felix; decisions by Gustavo)

## Decisions locked
- Non-network workloads on kecho live in ONE isolated KVM VM (libvirt on kecho's Debian 13, NOT Proxmox). Host stays a pure router.
- VM network: own ROUTED subnet behind kecho, explicit nftables allowances (Felix recommendation, Gustavo's isolation model).
- Tenants wave 1: ntfy + Uptime Kuma (watching dashboard, Gustavo confirmed 2026-11-11, Uptime Kuma chosen by tap).
- SSD: used Samsung PM9F1 512GB, $55.89 delivered (eBay) — approved in principle, purchase DEFERRED until this setup exists. Guest disk starts on the HDD and migrates to the SSD.

## Verified host state (read-only inspection, 2026-11-11 22:48 CST)
- kecho up 2d15h, load ~0.02. i7-8700: 12 threads, vmx present. RAM 15 GiB, 14 free.
- Disk: single 465 GB HDD; root fs 449 G, 417 G free, 1.6 G used.
- qemu/libvirt NOT installed (0 packages, no virsh).
- Interfaces: enp3s0 WAN 192.168.0.11/24 (modem 192.168.0.1); enp4s0 LAN 192.168.68.1/24; eno1 DOWN, configured 192.168.99.1/24 mgmt (99-mgmt.network); tailscale0 100.114.116.23.
- networkd files: 10-wan.network, 20-lan.network, 99-mgmt.network. No bridges exist.
- dnsmasq: LAN pool 192.168.68.100–250 (enp4s0); mgmt pool 192.168.99.50–100 (eno1).
- nft: table inet filter (his) + ip/ip6 nat/filter/mangle (tailscale iptables-compat).
- Debian 13 trixie, kernel 6.12.113+deb13-amd64.
- Felix SSH path WORKS: ~/workspace/agent-bridge/ssh-kecho1.sh (via VPS kecho1-pipe.sh sidecar to 192.168.68.1, known_hosts_kecho1). The old ssh-kecho.sh (.67) is obsolete.

## Guest spec
- Name: kecho-svc (hostname svc.kecho / guest). Debian 13 cloud image.
- 2 vCPU, 4 GiB RAM, 40 GB thin qcow2 at /var/lib/libvirt/images (HDD now, SSD later).
- Autostart on host boot, AFTER networkd/dnsmasq are up (ordering unit override).

## Network design (Phase 2 — needs its own go, network rule)
- Guest segment: 172.16.68.0/24 (no collision: house uses 192.168.0/24 WAN, .68 LAN, .99 mgmt).
- Host side: 172.16.68.1/24 on the guest bridge (new networkd file 30-guest.network); guest static 172.16.68.10 via cloud-init. No dnsmasq on this segment (static only).
- nftables allowances (added to inet filter, each line reported before loading):
  - guest -> WAN (enp3s0 out): allow (fetchers, updates, ntfy egress if any)
  - guest -> LAN named services only: HA 192.168.68.53:8123 (checks), saopaulo ports for checks — checks are mostly ICMP/TCP connects FROM guest; return traffic via ct state.
  - LAN -> guest: only dashboard/ntfy ports (Uptime Kuma 3001, ntfy 2586) and SSH from Felix's path.
  - guest -> kecho host itself: DENY except DNS? Guest uses 172.16.68.1? NO — guest DNS = 1.1.1.1 via WAN or kecho LAN DNS 192.168.68.1 as a named allowance. Decide at build: simplest is guest -> 192.168.68.1:53 allowed (uses house DNS), guest -> host all other ports denied.
  - guest -> mgmt net 192.168.99.0/24: DENY. guest -> WAN-side net 192.168.0.0/24: DENY (except default route transit).
- Tailscale subnet route: NOT advertised for the guest segment in wave 1 (LAN-local access only). Revisit if remote dashboard access is wanted (Felix reaches LAN via kecho subnet route; dashboard reachable at its LAN-routed path only if routed — the segment IS routed from kecho, and kecho advertises only 192.168.68.0/24, so Felix remote access to the guest needs either the naming/DHCP trick or a route ad. Wave-1: access via kecho host SSH jump.)

## Phases
- Phase 1 (host change, Gustavo go required): apt install qemu-system-x86 libvirt-daemon-system virtinst cloud-image; create guest with ISOLATED virtual network only (no LAN/WAN attachment). Libvirt inserts its own iptables-compat rules for its networks (same family as tailscale's existing ip tables) — flagged honestly.
- Phase 2 (network change, separate go): 30-guest.network + nft lines above + guest reattach to routed segment.
- Phase 3 (guest-internal): Docker + compose: ntfy (2586), Uptime Kuma (3001). Monitors: WAN ping/HTTPS, DNS check against 192.168.68.1, Deco APs (need their IPs — ties to the staged DHCP naming pass), saopaulo ping + Frigate :5000 + Jellyfin :8096, HA :8123, cameras ping, printer ping, VPS tailnet ping. Kuma notifications -> guest ntfy. Status page published on Kuma.
- Phase 4 (later): buy PM9F1, migrate qcow2 to SSD-backed storage dir, re-point libvirt, verify.

## Hard-rule compliance
Read-only inspection done. No state changed on kecho. Phases 1 and 2 each wait for Gustavo's explicit go, with exact changes reported (this file).

## AS-BUILT — Phase 1 COMPLETE + Felix-verified 2026-11-11 ~23:34 CST
- Packages: qemu-system-x86 (QEMU 10.0.13), libvirt 11.3.0, virtinst, genisoimage — installed via apt on kecho. libvirt default NAT network destroyed + autostart disabled (no NAT footprint).
- Network svc-iso: libvirt isolated (NO forward element), bridge virbr-svc, host 172.16.68.1/24, libvirt dnsmasq DHCP range .100–.200 (note: guest DHCP is BLOCKED by Gustavo's inet input chain — see below — so the guest uses static).
- Guest kecho-svc: Debian 13 (debian-13-generic-amd64.qcow2, SHA512-verified; the trixie dir has NO genericcloud variant and only SHA512SUMS), 2 vCPU, 4 GiB, 40 GiB qcow2 at /var/lib/libvirt/images/kecho-svc.qcow2 (HDD), cidata ISO alongside. Autostart on (guest + network). Felix access: SSH felix@172.16.68.10 from kecho (kecho-local mgmt keypair in /home/felix/.ssh on kecho, felix-owned 600; Felix's main pubkey also in guest).
- Guest net: STATIC 172.16.68.10/24 via cidata network-config (instance-id kecho-svc-2), NO default route, no DNS — total isolation. Guest local user felix, key-only.
- Acceptance (all Felix-run): guest SSH OK; from guest: LAN gw / WAN / HA / LAN-22 all BLOCKED (no route + forward policy drop). Host: systemd-networkd, dnsmasq, tailscaled active; WAN ping OK; DNS resolves; **nft inet filter BYTE-IDENTICAL to pre-change snapshot** (backup /home/felix/router-backup-vm-phase1-20261111-225113 on kecho). Host load 0.15, 13 GiB available.

### Lessons / gotchas (cost ~40 min; do not repeat)
1. **--cpu host-passthrough is REQUIRED.** virt-install's default qemu64 CPU made the Debian 13 kernel reset instantly after GRUB ("Booting `Debian GNU/Linux'" loop, vnet RX=0, ~100% CPU). Host-passthrough booted clean. Guest was re-created with host-passthrough + VNC graphics (127.0.0.1) + virtio video — keep the video device: `virsh screenshot` was the decisive diagnostic.
2. **Pin the guest MAC in the domain XML.** cloud-init/netplan renders a match on the FIRST boot's MAC (52:54:00:72:2c:14); re-creating the domain changed the MAC and silently killed networking. XML now pins 52:54:00:72:2c:14.
3. **Gustavo's inet input chain drops guest->host traffic on virbr-svc** (accepts udp 53/67 only from eno1/enp4s0). Visible in libvirt's LIBVIRT_INP counters (18 DHCP packets accepted by libvirt's chain, then dropped by his). This is the isolation working as designed; DHCP/DNS for the guest needs his Phase 2 rule (below) or static IP (chosen).
4. The Debian 13 "generic" image is FAT (desktop-adjacent AppArmor profiles: Discord, Brave, 1Password...) and boots SLOW from HDD (~5 min to login). A genericcloud image would be leaner but doesn't exist for trixie in the latest/ dir. The SSD will mask this.
5. Felix's sidecar SSH pipe to kecho went flaky mid-build; the durable fast path is direct tailnet: ~/workspace/agent-bridge/ssh-kecho-ts.sh (felix@100.114.116.23, HostKeyAlias trick). systemd-run (not nohup over the pipe) is the reliable way to launch detached work on kecho — an upload+nohup chained in one SSH call silently produced a 0-byte script once.

## Phase 2 — proposed exact nftables additions (awaiting Gustavo's go)
To table inet filter (same file his ruleset loads from; backup + `nft -c` check before load):
- input chain (mirrors his eno1/enp4s0 service rules):
  - `iifname "virbr-svc" udp dport { 53, 67 } accept`
  - `iifname "virbr-svc" tcp dport 53 accept`
- forward chain (mirrors his interface-pair style):
  - `iifname "virbr-svc" oifname "enp3s0" accept`   (guest -> WAN egress)
  - `iifname "virbr-svc" oifname "enp4s0" accept`   (guest -> LAN: Kuma checks)
  - `iifname "enp4s0" oifname "virbr-svc" tcp dport { 22, 2586, 3001 } accept`   (LAN -> guest SSH + ntfy + Kuma dashboard only)
- Guest-side after rules load: netplan gets default route via 172.16.68.1 + DNS 172.16.68.1; switch guest from static-only to full routed (keep static IP .10).
- NOT in Phase 2: no tailscale route ad for 172.16.68.0/24; no WAN-initiated path to the guest.

## AS-BUILT — Phase 2 COMPLETE + Felix-verified 2026-11-12 ~05:47 CST (Gustavo go 05:39 + "the first should be fully in tailscale as well")
- nft: the 5 proposed lines + 2 tailscale lines added LIVE via `nft add rule` and PERSISTED into /etc/nftables.conf at matching anchors (python edit, asserts passed, `nft -c -f` check-only OK — file starts with flush ruleset, NEVER loaded wholesale). Lines: input virbr-svc udp {53,67} + tcp 53; forward virbr-svc->enp3s0, virbr-svc->enp4s0, virbr-svc->tailscale0, enp4s0->virbr-svc tcp {22,2586,3001}, tailscale0->virbr-svc. Backup: /home/felix/router-backup-vm-phase2-20261112-054031 (conf + live ruleset + tailscale prefs).
- MID-BUILD FINDING: first guest battery failed 100% — libvirt's ISOLATED network mode installs standing REJECT rules (LIBVIRT_FWO/FWI, ip filter table) that kill all forwarded guest traffic regardless of the inet table (counters proved it: 7 rejected). FIX: svc-iso redefined with <forward mode='route'/> (destroy+undefine+define+start; new UUID) — route mode adds segment ACCEPTs ahead of the backstop rejects, so policy lives in Gustavo's inet table where it belongs.
- Guest: netplan /etc/netplan/60-routed.yaml adds default via 172.16.68.1 + DNS 172.16.68.1 (static .10 kept).
- Tailscale: `tailscale set --advertise-routes=0.0.0.0/0,::/0,192.168.68.0/24,172.16.68.0/24` (exit-node defaults preserved — verified in prefs; node still offers exit node). 172.16.68.0/24 advertised; CONSOLE APPROVAL BY GUSTAVO STILL PENDING — until then tailnet peers can't route to the segment (guest->tailnet VPS ping: requests leave, no return path; expected).
- Guest battery (Felix-run from inside guest): WAN ping PASS (0% loss), HTTPS egress 200, DNS resolves, HA ping PASS + HA HTTP 200. Router services active throughout.
- NOT VERIFIED (blocked by saopaulo being down, see below): saopaulo/Frigate checks from the guest.
- INCIDENT FOUND BY THE BATTERY: saopaulo (192.168.68.10) is DOWN — ARP FAILED on kecho, PVE :8006/:22 closed, Frigate CT .20 + Jellyfin CT .23 dark. Plug sensor.saopaulo_power last read 59 W at 21:02 CST Nov 11 = the documented hung-at-MSI-logo signature; switch on. Sanctioned recovery = Tuya plug power-cycle (Gustavo set it up for exactly this); NOT yet cycled — reported to Gustavo 05:47 for his word since he was awake in the thread.

## CORRECTION + recovery verified 2026-11-12 ~06:20 CST (supersedes the incident framing above)
- Gustavo: saopaulo's smart plug was DISCONNECTED BY ACCIDENT — this was NOT a firmware hang and must not be counted as hang evidence. Plug's last report 21:02 CST Nov 11 (59 W was simply its final reading before losing power, not a hang signature here); power restored ~06:14 CST Nov 12; saopaulo auto-booted (BIOS Restore-after-AC = Power On) and Felix verified the full stack: PVE up, CT 101 frigate running + HTTP 200, CT 103 jellyfin, CT 104 dropbox, CT 105 jobsearch running, CT 102 eufy stopped (as staged), VM 200 aiservices running, embeddings POST returns real vectors. No plug power-cycle was ever executed.
- Phase 2 verification matrix now COMPLETE: from the guest, saopaulo ping PASS, Frigate HTTP 200, Jellyfin 302. Remaining open Phase-2 item is only Gustavo's Tailscale console approval of 172.16.68.0/24.

## Tailscale route approval VERIFIED 2026-11-12 ~06:36 CST
- Gustavo approved 172.16.68.0/24 in the console. Proof on kecho: Self AllowedIPs now include 172.16.68.0/24; PrimaryRoutes = [172.16.68.0/24, 192.168.68.0/24].
- End-to-end proof: from the VPS's route-accepting sidecar netns (felix-ts-exit, RouteAll=true), a TCP connect to 172.16.68.10:22 returned the guest's SSH banner (OpenSSH_10.0p2 Debian) — tailnet -> kecho -> guest works for any route-accepting peer.
- Known non-gaps: bruno-vps HOST tailscale has RouteAll=false (host itself won't use subnet routes; its agents use the sidecar, as before) — flipping it is Gustavo's call, not required. Felix's own VM proxy path doesn't banner-connect to routed IPs; Felix reaches the guest via the kecho jump host as designed.

## Phase 3 as-built (COMPLETE + Felix-verified 2026-11-12 ~06:58 CST; Gustavo GO 06:50)
- In guest kecho-svc: Docker 29.9.3 + Compose v5.7.1 (get.docker.com), stack at /opt/stack/docker-compose.yml (build script /home/felix/phase3.sh in guest, log kecho-phase3.log; upload md5-verified).
- ntfy (binwiederhier/ntfy:latest): port 2586->80, base-url http://172.16.68.10:2586, cache+config volumes, restart unless-stopped. No auth (default read-write) — acceptable on this firewalled segment; lock-down is a later option. FUNCTIONAL TEST PASSED: publish to topic kecho-test returned id 3z0i66kEQbxG and poll read it back.
- Uptime Kuma (louislam/uptime-kuma:1): port 3001, kuma-data volume, restart unless-stopped. Sits at the first-run setup screen (302) — ADMIN CREATION IS GUSTAVO'S STEP (his credential, not Felix's to invent). After he creates it, Felix loads the monitor list (WAN ping, DNS, HA :8123, saopaulo ping + PVE :8006, Frigate :5000, Jellyfin :8096, embeddings :7997, cameras .76/.78/.88 ping, printer .81) — needs an API key or login from Gustavo.
- Reachability verified from FOUR vantages: guest-local (200/302), kecho host, LAN via saopaulo (302/200 — proves the enp4s0->virbr rule), tailnet via VPS sidecar (200/200 — proves the approved route serves the dashboard remotely).
- Guest reboot persistence PROVEN: virsh reboot -> both containers back automatically, healthy in ~45 s (warm HDD boot is fast; the ~5 min was cold cloud-init).
- Router host untouched by Phase 3 (guest-internal only, as designed).
