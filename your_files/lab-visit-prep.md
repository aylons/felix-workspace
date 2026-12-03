# Lab Visit Prep — Argonne Bench (192.168.8.0/24)

Prepared 2026-11-27 by Félix. Goal of the visit: make the bench network reachable from the tailnet and name its devices.

## Current state (verified live 2026-11-27)
- WireGuard tunnel travel-router → bruno-home (wg0, UDP 443) is UP: handshake seconds ago, ~9.5 MB in / 9 MB out.
- Tailnet routes for the bench are APPROVED: 192.168.8.0/24 and 10.0.1.0/24 via bruno-vps.
- But nothing on the bench LAN answers from the VPS side: ping sweep of the whole /24 found nothing, no TCP ports open, the router itself doesn't answer ping/HTTP from the tunnel. Most likely cause: the GL.iNet "Remote Access LAN" toggle is OFF (Gustavo's office slot, see below).
- `.bruno` DNS is working again: both bruno-home (100.78.234.86) and boring-node (100.80.94.13) serve the zone. Split DNS in the Tailscale admin console still needs flipping to 100.80.94.13 (Gustavo's step, can be done from anywhere).
- Devices on the bench net: 1× Alexa device, 1× WiFi Tuya temperature sensor (in home HA via the Tuya integration). No computer on the bench net yet.

## Two separate jobs — don't mix them
1. **Packard Bell triage — AT HOME, first.** In the blue room, same suite as saopaulo, on the home LAN (192.168.68.0/24). Félix reaches it directly from here — no WireGuard tunnel, no GL.iNet toggle involved. See the home section below.
2. **Lab visit — Argonne.** The two devices + verifying the bridge. See the lab section below.
3. **GL.iNet admin — Gustavo's office slot.** Separate from both. See below.

## Packard Bell — at home, blue room (do this first)
- [ ] Packard Bell EasyNote (ALP-ISIS GB, ~2007, AZERTY, Windows Vista / Centrino Duo) + its 19 V / 3.42 A / 65 W charger (PA-1650-01AS type). It stays home — it is NOT a lab-visit item.
- [ ] Set it up next to saopaulo, on the home LAN — wired to the home network if possible (wired PXE is far more reliable than Wi-Fi, and PXE doesn't work over Wi-Fi at all).
- [ ] USB stick with a lightweight Linux live image (e.g. Lubuntu / Debian XFCE) — FALLBACK ONLY, if network boot isn't an option.
- [ ] Power on, enter BIOS/setup (F2 or Del on this model family — try F2 first).
- [ ] **Enable network boot / PXE** in the BIOS and put it first in the boot order — **for the initial setup only**. PXE is just how the live/installer images get booted; it is not the permanent boot method.
- [ ] The PXE server should offer a MENU of OS images, not a single image (netboot.xyz style, or several live images side by side). Trial phase: boot as many candidate OSs over the network as needed — live, no install — and let Félix check each one remotely (hardware detection, Wi-Fi/Ethernet, graphics, RAM, disk health) until he's convinced which one fits. Only then run the installer for the definitive OS onto the laptop's own storage, and put the disk first in the boot order afterwards.
- [ ] Record from the BIOS what the machine actually is (do not boot any OS yet):
  - CPU ____  RAM ____  Disk present? ____  Ethernet NIC listed? ____  PXE / network boot option present? ____
- [ ] **Do NOT boot Vista.** No checking it, no logging in — it's end-of-life and not the lab OS.
- [ ] Tell Félix the BIOS findings + whether PXE is enabled. Decision on the spot: lab HA host, plain jump host with Tailscale, or not worth it (dead battery / dead NIC / too slow) — any answer is fine, don't force it.
- [ ] PXE server note: the server lives on the home LAN — Félix can drive it from here (home infra, no tunnel needed). A 2007 laptop is legacy BIOS, so the boot file is the classic pxelinux.0 shape.

## Lab visit — at Argonne

### Bring
- [ ] Phone (Tailscale on) — for the Split DNS flip and for messaging Félix
- [ ] Ethernet cable (for a wired test to the travel router)

### 1. The two devices
- [ ] Alexa: confirm it's on the bench Wi-Fi (Alexa app → device → network). Say "Alexa" once and confirm it responds — a powered, connected Echo is the proof device for the bridge.
- [ ] Tuya sensor: confirm it reports temperature in home HA (Tuya integration). In HA, open the device → copy its IP/MAC if shown. If it shows as unavailable, note the last-seen time — battery Wi-Fi sensors sleep, so "unavailable" right now may just mean asleep.
- [ ] Send Félix the two IPs (or just the Alexa one if the Tuya IP isn't visible) — I add `alexa-lab.bruno` / `tuya-temp.bruno` to both DNS servers and the DNS-SD entries on the spot.

### 2. Verify with Félix (live, while you're there)
Tell me when step 1 is done and I'll check from my side, in order:
1. `dig @100.80.94.13 alexa-lab.bruno` — the new names resolving from boring-node.
2. Ping 192.168.8.1 and the two device IPs from bruno-home — this is the test that failed today, and it only passes after your office GL.iNet slot (below).

## Gustavo's office slot — GL.iNet admin (separate, not a lab task)
- [ ] Open GL.iNet admin at http://192.168.8.1 (from a device on the bench Wi-Fi, or via the office route you have in mind)
- [ ] VPN → VPN Dashboard → WireGuard Client → gear icon → enable **"Allow Remote Access the LAN Subnet"** (on firmware ≥4.8; on ≤4.7 it's called **"Remote Access LAN"**). Apply. This is the one toggle that lets the tailnet reach bench devices.
- [ ] Clients page: write down for each device — name, IP, MAC (Alexa, Tuya sensor), and pin both to static DHCP reservations (your standing rule: static address + meaningful name, even for devices that don't broadcast).
- [ ] Note the router model + firmware version: ____

## Félix does while you're at the lab (no hands needed)
- [ ] Add the two device records to `.bruno` on bruno-home + boring-node, verify with dig.
- [ ] Add DNS-SD entries: printer/HA entries as they appear.
- [ ] Watch the tailscale0↔wg0 forward counters on bruno-home — today they're 0/0; first real use should move them.

## After the visit
- [ ] Gustavo: flip Split DNS `bruno.` → 100.80.94.13 in the Tailscale admin console (if not done before the visit).
- [ ] Félix: kecho `.bruno` replica + forwarder; AdGuard per site + sync; private CA; DNS-SD for CUPS/HA.

## If something goes wrong
- Tunnel down: check VPN → VPN Dashboard on the GL.iNet — is the WireGuard client connected? Guest Wi-Fi captive portal expired is the usual cause at Argonne; re-auth on the guest network and the tunnel should come back by itself.
- "Allow Remote Access" toggle missing: note firmware version and stop — do not hand-edit firewall rules on the spot; tell Félix and we'll do it via LuCI with the exact zone names.
- Packard Bell won't boot: leave it — the lab visit still succeeds on its own steps; the laptop is a separate home job, not the goal of the visit.
