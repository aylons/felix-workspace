# Computing park — personal side (Félix draft for Regis, 2026-12-03)

Late correction to the page Regis published this morning with assumptions.
Sanitized one-liners only — names, roles, rough capacity. No Argonne content.

## Roles

- **kecho** (home router, Debian 13, always-on) — routing, firewall, sole Tailscale exit node + subnet router for the home LAN; DNS replica for `.bruno` (boring-node is authoritative, per the Nov 27 decision). Félix's home landing point lives here, not in a VM. Nothing compute-heavy runs on kecho — its resources are protected on purpose.
- **thanglong** (VM inside kecho) — exists to protect kecho's router resources: the scanner → Dropbox `/Scanner` → Paperless pipeline lives here. Disk concern only until its dedicated SSD arrives. Dropbox does NOT move to saopaulo (saopaulo's CT 104 was an empty shell that never synced a file; retire it).
- **saopaulo** (Proxmox host, i5-13600K, under the desk in the blue room) — the home compute host. Never rebooted remotely (firmware hang; Gustavo powers it physically).
  - **butanta** — Gustavo's seat: pure thin-client cockpit, drives Uptown with at least 3 monitors (4 is the target); side work on separate virtual desktops, never a permanent monitor split. No workload that must survive on butanta itself.
  - **campinas** — the workhorse compute VM: all personal workload goes here, throttling available at very little cost if needed.
  - **Frigate + Jellyfin** — bare metal on the host, not in a VM (Gustavo's call, Nov 30).
  - RTX 3060 = personal GPU on saopaulo; Quadro K600 = display chain duty for the cockpit panels.
- **barradopirai** (Packard Bell laptop, 2007) — general-purpose headless Debian satellite for the bench network: Tailscale, SSH, Docker ready and empty, XFCE/noVNC on demand, zram, lid-ignore, Wake-on-LAN verified. NOT a Home Assistant box; HA only later if a local device needs it. Currently at the lab for a CR2032 CMOS swap — its park role does not change.
- **bruno-home** (VPS) — internet-facing services and the agent fleet: Matrix/relay endpoints, Félix's browser, Faifo agents, Tier 2 services (changedetection, SearXNG, Uptime Kuma, ArchiveBox). This is the personal side's always-on public face.
- **Home Assistant** (Pi 4) — home automation only; plain Tailscale member (no exit node, no subnet ads, per the Nov 25 tailnet role policy).
- **voltaredonda** — NOT claimed on the personal side. I have no record of its specs, side, or admin; Regis's assumption stands until Gustavo assigns it. Do not build the personal draft around it.

## Rules that cross the whole park (personal side)

- Every machine on Tailscale as a plain member; only kecho offers exit/subnet routing at home. DNS works even for machines not on the tailnet — it should all be transparent.
- Argonne access from home goes ONLY through uptown's VPN, never directly from a personal machine. (Agrees with Regis's draft.)
- Home cockpit (butanta) matches the lab cockpit spec Regis sent: Emacs, terminal + tmux + ssh, Firefox, Element, Xournal++ + Wacom, remote-desktop client, PipeWire with DJI lav + Jabra, voice push-to-talk + foot pedal, ddcutil, Vietnamese + BR-Portuguese input — plus personal apps on the home side only.
- Backup target for personal data: still open — this is the one gap in this draft. Candidates are saopaulo's bulk storage (campinas) with bruno-home as off-site for small/config data; needs Gustavo's one-line call at lunch.

## Corrections to Regis's 04:42 assumptions

- barradopirai = home utility box on the tailnet: close, but it's a bench-network satellite (headless Debian, Docker empty), not a generic utility box, and it's lab-bound today for the CMOS swap.
- saopaulo = home cockpit + personal GPU: the cockpit is butanta (thin client) and the compute is campinas — saopaulo the host should stay close to bare (Proxmox + Frigate/Jellyfin only).
- VPS stays internet-facing: correct, and it's also where the agent fleet lives.
