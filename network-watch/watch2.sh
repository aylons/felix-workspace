#!/bin/bash
LOG=~/workspace/network-watch/changes2.log
SSH="$HOME/workspace/agent-bridge/ssh-kecho-ts.sh"
leases() { timeout 30 "$SSH" "cat /var/lib/misc/dnsmasq.leases | awk '{print \$2, \$3, \$4}'" 2>/dev/null | sort -u; }
leases > ~/workspace/network-watch/leases-base.txt
echo "$(date -Is) lease watcher baseline: $(wc -l < ~/workspace/network-watch/leases-base.txt) leases" >> "$LOG"
while true; do
  sleep 25
  leases > /tmp/leases-cur.txt
  [ ! -s /tmp/leases-cur.txt ] && continue
  ADDED=$(comm -13 ~/workspace/network-watch/leases-base.txt /tmp/leases-cur.txt)
  if [ -n "$ADDED" ]; then
    echo "$(date -Is) NEW LEASE(S):" >> "$LOG"; echo "$ADDED" >> "$LOG"
    cp /tmp/leases-cur.txt ~/workspace/network-watch/leases-base.txt
  fi
done
