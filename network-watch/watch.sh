#!/bin/bash
# Watch kecho leases/neigh for a NEW MAC (uptown onboard coming up on Run B)
LOG=~/workspace/network-watch/changes.log
BASE=~/workspace/network-watch/baseline.txt
SSH="$HOME/workspace/agent-bridge/ssh-kecho-ts.sh"
snap() { timeout 30 "$SSH" "cat /var/lib/misc/dnsmasq.leases | awk '{print \$2, \$3, \$4}'; ip neigh show dev enp4s0 | grep -v FAILED" 2>/dev/null | sort -u; }
snap > "$BASE.tmp" && mv "$BASE.tmp" "$BASE"
echo "$(date -Is) baseline captured: $(wc -l < $BASE) entries" >> "$LOG"
while true; do
  sleep 20
  NEW=$(snap)
  [ -z "$NEW" ] && continue
  echo "$NEW" > /tmp/cur-snap.txt
  ADDED=$(comm -13 "$BASE" /tmp/cur-snap.txt)
  if [ -n "$ADDED" ]; then
    echo "$(date -Is) CHANGE detected:" >> "$LOG"
    echo "$ADDED" >> "$LOG"
    cp /tmp/cur-snap.txt "$BASE"
  fi
done
