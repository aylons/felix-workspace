#!/bin/bash
# Run INSIDE kecho-svc guest AFTER the Canon at 192.168.68.81 is back online.
# Identifies the real model/capabilities BEFORE creating any queue. No guessing.
PRN=192.168.68.81
echo "== reachability =="
ping -c2 -W2 $PRN || { echo "PRINTER STILL UNREACHABLE - stop"; exit 1; }
echo "== identity (SNMP sysDescr) =="
snmpget -v2c -c public -O v $PRN 1.3.6.1.2.1.1.1.0 2>/dev/null || echo "(no SNMP answer)"
echo "== IPP discovery =="
ippfind 2>/dev/null | grep -i "$PRN" || echo "(ippfind found nothing for $PRN)"
echo "== driverless probe =="
URI=$(driverless ipp://$PRN/ipp/print 2>/dev/null)
echo "driverless URI: ${URI:-none}"
if [ -n "$URI" ]; then
  echo "== creating shared driverless queue 'canon' =="
  lpadmin -p canon -E -v "$URI" -m everywhere -D "Canon (via kecho-svc CUPS)" -L "Home" -o printer-is-shared=true
  cupsenable canon; cupsaccept canon; lpadmin -d canon
  lpstat -t
  echo "== test page =="
  lp -d canon /usr/share/cups/data/testprint 2>/dev/null || echo "testprint file missing - print any file: lp -d canon <file>"
else
  echo "NO IPP EVERYWHERE - printer is pre-driverless or IPP is off."
  echo "Fallbacks to try manually once model is known from SNMP above:"
  echo "  1) Enable IPP/AirPrint in the printer's own web UI (http://$PRN), then re-run this script."
  echo "  2) Raw queue: lpadmin -p canon -E -v socket://$PRN:9100 -m <gutenprint-model-ppd> -o printer-is-shared=true"
  echo "  List gutenprint PPDs: lpinfo -m | grep -i gutenprint | grep -i canon"
fi
