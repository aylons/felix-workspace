#!/bin/bash
# Run INSIDE thanglong AFTER the Canon at 192.168.68.81 is back online.
# Identifies the scanner's real capabilities BEFORE wiring anything. No guessing.
PRN=192.168.68.81
echo "== reachability =="
ping -c2 -W2 $PRN || { echo "DEVICE STILL UNREACHABLE - stop"; exit 1; }
echo "== identity (SNMP) =="
snmpget -v2c -c public -O v $PRN 1.3.6.1.2.1.1.1.0 2>/dev/null || echo "(no SNMP)"
echo "== eSCL / AirScan probe =="
curl -s -m 5 -o /tmp/escl.xml -w "eSCL http %{http_code}\n" http://$PRN/eSCL/ScannerCapabilities
head -c 400 /tmp/escl.xml 2>/dev/null; echo
echo "== SANE device list (airscan auto-discovery) =="
scanimage -L 2>&1
echo "== if a device appears above, test a scan =="
echo "   scanimage --device 'airscan:...' --format=pdf > /srv/scans/test-scan.pdf"
echo "== push scanning (from the device panel) =="
echo "   If the model supports Scan-to-SMB/Network folder, register this destination"
echo "   in the printer's web UI (http://$PRN) or panel:"
echo "     Host: 172.16.68.10   Share/folder: scans   User: scanpush"
echo "     Password: read it in the guest at /home/felix/scan-smb-cred.txt (never in chat)"
echo "   Scans then land in /srv/scans on thanglong, browsable at smb://172.16.68.10/scans"
echo "   (LAN access needs Gustavo's nft gate for tcp 445, same pattern as 631.)"
echo "   If it offers only Scan-to-PC (Canon IJ/MF utilities) and no SMB/eSCL, use pull"
echo "   scanning from a client instead and tell Felix the exact model from SNMP above."
