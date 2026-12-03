#!/bin/bash
# CUPS print server install INSIDE kecho-svc guest (Debian 13). Guest-internal only.
# Does NOT create a printer queue (printer offline; model/capabilities unverified).
# Run as root (sudo) in the guest. Log: /home/felix/cups-install.log via caller nohup.
set -x
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y cups cups-filters cups-ipp-utils printer-driver-gutenprint avahi-daemon avahi-utils snmp
# Sharing: accept jobs/admin from other hosts, share printers, allow by IP/host header
cupsctl --remote-any --share-printers --remote-admin
grep -q '^ServerAlias \*' /etc/cups/cupsd.conf || echo 'ServerAlias *' >> /etc/cups/cupsd.conf
grep -q '^# Felix: allow LAN + guest segment' /etc/cups/cupsd.conf || cat >> /etc/cups/cupsd.conf <<'EOF'
# Felix: allow LAN + guest segment (2026-11-14) - appended marker; Location blocks in cupsd.conf govern access, remote-any already opens them
EOF
systemctl enable --now avahi-daemon
systemctl enable --now cups
systemctl restart cups
sleep 2
echo "=== VERIFY ==="
systemctl is-active cups avahi-daemon
ss -ltn | grep 631 || ss -ltnp | grep 631
lpstat -r
cupsctl | grep -E 'share_printers|remote_admin|remote_any'
echo "INSTALL-CUPS-DONE"
