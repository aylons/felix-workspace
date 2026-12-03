# CUPS print server on kecho — plan + staged prep (2026-11-14, Felix)

Request (Gustavo, 2026-11-14): kecho should host a CUPS server and whatever makes
printing easy from Mac, Linux, iPhone and Android. Printer is OFFLINE now;
prepare everything for when it comes back.

## Ground truth (verified live 2026-11-14 ~11:20 CST)
- Printer: Canon, MAC b4:8c:9d:fc:d0:0c, reserved 192.168.68.81, name canon-printer
  (dnsmasq reservation staged 2026-11-10). **Exact model is NOT recorded anywhere**
  — it must be identified from the printer itself when it returns (SNMP sysDescr /
  IPP Get-Printer-Attributes), not guessed.
- Printer confirmed offline from both kecho and the guest: no ping, ports
  631/9100/515/80/443 all closed. (ARP neighbour entry exists from earlier today.)
- kecho host: pure router (Gustavo's locked model) — CUPS does NOT go on the host.
- Guest kecho-svc (172.16.68.10, Debian 13, 2 vCPU / 4 GiB, 35 GB free): running
  Docker stack = ntfy (2586) + Uptime Kuma (3001). No CUPS/Avahi present yet.
  Plenty of headroom for CUPS.

## Design
- **CUPS native in the guest** (systemd, apt — not Docker). Rationale: CUPS+Avahi
  in Docker needs host-networking/D-Bus gymnastics for discovery; the guest IS the
  isolation boundary Gustavo chose, so a native service inside it keeps the router
  host pure without Docker fighting mDNS/IPP.
- **Driverless first (IPP Everywhere):** queue created with `-m everywhere`
  against the printer's own IPP endpoint. Most network Canons of the last decade
  expose IPP + AirPrint. Gutenprint is installed as the fallback if the returned
  printer turns out to be pre-driverless (model check happens at queue creation).
- **Sharing:** cupsd listens on 631, `--remote-any --share-printers --remote-admin`,
  `ServerAlias *` so IP/host access works, web admin at http://172.16.68.10:631/admin.
- **Discovery — the one real problem:** the guest is on a ROUTED segment
  (172.16.68.0/24), the clients are on the LAN (192.168.68.0/24). mDNS/Bonjour does
  not cross a router by itself.
  - Mac / Linux / Android can all work with a manually added IPP queue
    (ipp://172.16.68.10:631/printers/canon) even with zero discovery.
  - **iPhone cannot** — AirPrint has no manual-add; it needs mDNS advertisement
    visible on the LAN. That requires ONE of:
    a) **mDNS reflector on the kecho host** (avahi-daemon, reflector only,
       allow-interfaces=enp4s0,virbr-svc, enable-reflector=yes) — reflects the
       guest's AirPrint advertisement onto the LAN. Small host package, no CUPS
       on the host. ← recommended
    b) Unicast DNS-SD records in dnsmasq — helps Mac/Linux, does NOT satisfy iOS
       AirPrint discovery in practice. Not sufficient alone.
  - Note: if the Canon itself turns out to be AirPrint-native, iPhones could also
    print to it directly when it's on — CUPS still remains the single queue /
    driver fix for Mac+Linux+Android, and CUPS re-advertising via the reflector
    gives iPhone one consistent target.

## GATED network changes (NOT applied — network hard rule, Gustavo's go required)
1. nft, table inet filter, forward chain on kecho — extend the existing LAN→guest line:
   `iifname "enp4s0" oifname "virbr-svc" tcp dport { 22, 2586, 3001 } accept`
   → add **631**: `tcp dport { 22, 2586, 3001, 631 }`
   (guest→LAN is already fully allowed, so guest→printer .81:631/9100 needs nothing.
    Tailnet→guest is already fully allowed, so remote printing over Tailscale works
    the moment CUPS is up in the guest.)
2. Host package/service: install avahi-daemon on kecho HOST as reflector only
   (config above; it also reflects other guest/LAN services both ways between
   those two interfaces only — WAN/mgmt interfaces excluded).
   Optional belt-and-suspenders at the same time: DNS-SD records in dnsmasq for
   Mac/Linux discovery without multicast.

## VM RENAMED kecho-svc → thanglong (2026-11-14 ~11:37 CST, Gustavo's pick)
- Guest hostname + libvirt domain both renamed to **thanglong** (Thăng Long —
  Gustavo's name for the VM). Verified post-reboot: hostname thanglong,
  172.16.68.10 + pinned MAC unchanged, cups/avahi/docker/ntfy/Kuma all back.
  Everything below written as "kecho-svc" now lives in the VM named thanglong.

## AS-BUILT — guest prep COMPLETE + Felix-verified 2026-11-14 ~11:35 CST
- Gustavo corrected/confirmed placement mid-task: "Not baremetal. In the VM, or
  make a new one" — done in the EXISTING kecho-svc VM (headroom ample; no new VM).
- install-cups-guest.sh ran in the guest (systemd-run unit cups-install, log
  ~/cups-install.log in guest): cups, cups-filters, cups-ipp-utils,
  printer-driver-gutenprint, avahi-daemon, avahi-utils, snmp installed.
- Verified live after install: cups + avahi-daemon active AND enabled; cupsd
  LISTEN 0.0.0.0:631 + [::]:631; `lpstat -r` = scheduler running; cupsctl shows
  _remote_any=1, _share_printers=1, _remote_admin=1; CUPS web UI HTTP 200 at
  http://172.16.68.10:631/ from inside the guest; pre-existing tenants untouched
  (ntfy up, uptime-kuma healthy). `lpstat -t`: no default destination — correct,
  no queue exists yet.
- Scripts in guest /home/felix/: install-cups-guest.sh, add-printer-when-back.sh.
  Local copies: ~/workspace/kecho-router/cups/.
- NOT done (gated, see below): nft 631 line, any mDNS reflector/bridge, queue.

## Guest-internal prep (this request authorizes; no house-network change)
- [x] install-cups-guest.sh — installs cups, cups-filters, cups-ipp-utils,
      printer-driver-gutenprint, avahi-daemon, avahi-utils, snmp; applies cupsctl
      sharing settings; enables cups + avahi-daemon in the guest.
- [x] add-printer-when-back.sh — staged in guest, NOT run. When the printer is
      back it: probes .81 (ping, ippfind, SNMP sysDescr for the real model),
      asks driverless(1) for the IPP Everywhere URI, creates shared queue
      `canon` (-m everywhere; prints the Gutenprint fallback command if the
      printer has no IPP), enables + accepts + sets default, prints a test page.
- Queue creation is deliberately NOT done now: with the printer offline its IPP
  URI/capabilities can't be verified, and a guessed queue is exactly the kind of
  unverified detail that bites later.

## When the printer comes back (activation checklist, ~5 min)
1. Confirm .81 answers (ping + port 631 or 9100).
2. Run ~/add-printer-when-back.sh in the guest; read its model/capability report.
3. Gustavo go → apply gated changes 1 (+2) above.
4. Test print from the guest, then from one client per OS.

## Client setup (after activation)
- **Mac:** System Settings → Printers → Add; the queue appears via Bonjour as
  "canon @ kecho-svc" (AirPrint/driverless). Manual fallback: IP → IPP →
  172.16.68.10, queue /printers/canon.
- **Linux:** `lpadmin -p canon -E -v ipp://172.16.68.10:631/printers/canon -m everywhere`
  or Settings → Printers (auto-discovered with Avahi once reflector is on).
- **iPhone/iPad:** Share sheet → Print → the CUPS queue shows as an AirPrint
  printer once the reflector is live. No app, no manual add (iOS doesn't allow one).
- **Android:** Settings → Printing → Default Print Service (Mopria-based) finds it
  via mDNS once the reflector is live; manual fallback in Default Print Service:
  Add printer by IP → 172.16.68.10.

## ACTIVATED 2026-11-23 (printer back on Wi-Fi)
- Printer identified live via driverless/IPP: **Canon MF650C Series** (color laser MFP,
  IPP Everywhere + AirPrint), still at 192.168.68.81 on Wi-Fi.
- The staged add-printer-when-back.sh has a BUG: `driverless ipp://...` returns a PPD,
  not a URI, so it created no queue. Queue created manually in thanglong instead:
  `lpadmin -p canon -E -v ipp://192.168.68.81/ipp/print -m everywhere`, set default,
  shared. lpadmin/cupsenable live in /usr/sbin (not on felix's PATH; sudo works).
- First real job 2026-11-23 16:36 CST: Capital One Claim Notice, CUPS job canon-1,
  monochrome/Letter. Printer reported **toner-empty-error**: Canon Cartridge 067
  levels — Black 71%, **Cyan 0%, Magenta 0%, Yellow 0%**. Printer went idle with
  queued-job-count 0 while the CUPS ipp backend stayed in "Waiting for job to
  complete" — completion NOT verified; physical output check pending with Gustavo.
- Gated network changes (nft 631, mDNS reflector) still NOT applied — printing from
  inside thanglong works without them.
- CORRECTION 2026-11-23 16:41 CST (Gustavo, physical check): the Claim Notice printed
  PERFECTLY. The color cartridges have reported 0% for a long time and the printer
  prints color fine — the 0% levels / toner-empty-error are a standing false report
  on this unit, NOT a blocker. Do not treat them as empty.
- CUPS quirk: the ipp backend never saw job completion (printer purges the job),
  so canon-1 sat in "Waiting for job to complete" after printing. Cleared with
  `cancel canon-1` after Gustavo confirmed the physical print; queue idle after.
