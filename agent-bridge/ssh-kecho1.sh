#!/bin/bash
# Felix -> kecho LAN side (192.168.68.1) via VPS felix-ts-exit sidecar pipe (kecho1-pipe.sh).
# Rebuilt 2026-11-11; the older ssh-kecho.sh targets the dead pre-cutover .67 address. Do not use it.
exec ssh -o ProxyCommand="$HOME/workspace/agent-bridge/ssh-vps.sh /home/felix/kecho1-pipe.sh" \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts_kecho1 \
  -o ConnectTimeout=30 \
  -i /home/hatch/.ssh/id_ed25519 \
  felix@192.168.68.1 "$@"
