#!/bin/bash
# Felix -> bruno-vps (tailnet) SSH wrapper.
# Explicit UserKnownHostsFile needed: this VM's ssh otherwise reads /root/.ssh
# (passwd home) instead of /home/hatch/.ssh and host verification fails.
exec ssh -o ConnectTimeout=15 \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts \
  -o ProxyCommand="python3 /home/hatch/workspace/agent-bridge/tsconnect.py %h %p" \
  -i /home/hatch/.ssh/id_ed25519 \
  felix@100.78.234.86 "$@"
