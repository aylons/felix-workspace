# Packard Bell lab satellite outpost computer

Goal ID: goal_67a0379dd72d
Goal slug: packard-bell-lab-satellite-outpost-computer

## Description
A basement Packard Bell EasyNote is being repurposed as a general-purpose headless satellite computer for Gustavo's lab bench network. It will run Debian with Tailscale, SSH and Docker ready, plus XFCE/noVNC on demand, rather than serving as a Home Assistant box on day one. Home Assistant Container can be added later only if a local device needs it.

## Hardware / network facts (verified live 2026-12-01)
- EasyNote ALP-ISIS GB, Core 2 Duo T5300 (x86_64), ~1 GB RAM, 160 GB Seagate ST9160821AS. CMOS battery dead (clock resets when unplugged; fine on mains, NTP fixes it after boot).
- Ethernet: Realtek RTL8100E/8101E (PCI 10ec:8136), **MAC 00:1d:60:48:56:df** — this is the WoL target. PXE ROM: Intel UNDI PXE-2.1 build 082, GUID 3FF90000-2658-0080-BF5A-001D604856DF.
- Boot order (Gustavo, 2026-12-01): Network first, Removable Device (USB stick he left in it) second.

## PXE setup (live since 2026-12-01 23:55, verified to netboot.xyz menu)
- The laptop is cabled directly to saopaulo's USB dock Ethernet. That dock (DisplayLink LAPDOCK 17e9:4307) is USB-passed-through to **butanta (VM 202)**, so the PXE server lives in butanta, not on the saopaulo host.
- Butanta interface `enx803f5d088054` = 192.168.99.1/24 (NM profile "Dock Ethernet manual", autoconnect on). Isolated link only — nothing on the home LAN.
- Service `pxe-dock.service` (enabled) in butanta: dnsmasq DHCP 192.168.99.50–100 + TFTP `/srv/pxe`, config `/etc/pxe-dnsmasq.conf`, leases `/var/lib/pxe-dock/dnsmasq.leases`. Boot files: `netboot.xyz.kpxe` (legacy BIOS, arch 0) / `netboot.xyz.efi` (UEFI x64). NAT: `/etc/pxe-nat.nft` (192.168.99.0/24 masquerade out ens18) + `net.ipv4.ip_forward=1` via `/etc/sysctl.d/99-pxe-forward.conf`, both applied by the service.
- First boot 23:57: laptop took lease 192.168.99.88, TFTP-loaded netboot.xyz.kpxe, fetched the netboot.xyz v3.x menu over NAT (DNS via 1.1.1.1/9.9.9.9) and sat at the menu — end-to-end verified from logs + Gustavo's photos.
- Next step when there's a proper slot: trial/install Debian (64-bit network install, text mode — 1 GB RAM rules out heavy live images), install to the 160 GB disk, then put disk first in boot order and PXE back to setup-only.
