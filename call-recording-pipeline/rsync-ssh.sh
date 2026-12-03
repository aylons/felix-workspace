#!/bin/bash
# rsync transport for bruno-home over the tailnet proxy (same path as ssh-vps.sh).
exec ssh -o ConnectTimeout=15 \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts \
  -o ProxyCommand="python3 /home/hatch/workspace/agent-bridge/tsconnect.py %h %p" \
  -i /home/hatch/.ssh/id_ed25519 "$@"
