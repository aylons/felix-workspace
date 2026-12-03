#!/bin/bash
# Live Monday morning poop-watch, Mon 2026-11-30 from arming -> 14:30 CST (Symba vet visit).
# Live mode: poller.py itself sends ONE Tier 2 alert per spot on 2 consecutive SUSPECT cycles.
END=$(TZ=America/Chicago date -d '2026-11-30 14:30' +%s)
cd /home/hatch/workspace/cat-poop-watch
while [ "$(date +%s)" -lt "$END" ]; do
  python3 poller.py >> morning.log 2>&1
  sleep 120
done
echo "$(date -Is) morning loop ended" >> morning.log
