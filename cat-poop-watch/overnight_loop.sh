#!/bin/bash
# Silent overnight dry-run logging, Sun 2026-11-29 23:30 -> Mon 06:30 CST.
# Dry-run only: never sends an alert. Morning live arm supersedes.
END=$(TZ=America/Chicago date -d '2026-11-30 06:30' +%s)
cd /home/hatch/workspace/cat-poop-watch
while [ "$(date +%s)" -lt "$END" ]; do
  python3 poller.py --dry-run >> overnight.log 2>&1
  sleep 120
done
echo "$(date -Is) overnight loop ended" >> overnight.log
