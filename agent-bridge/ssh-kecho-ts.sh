#!/bin/bash
# Felix -> kecho via its OWN tailnet IP (100.114.116.23), bypassing the VPS sidecar pipe.
# Host key verified against the LAN-side entry via HostKeyAlias (same key, ~/.ssh/known_hosts_kecho1).
# Built 2026-11-11 when the sidecar pipe path went flaky; this path answered in ~1.5s.
exec ssh -o ProxyCommand="python3 $HOME/workspace/agent-bridge/tsconnect.py %h %p" \
  -o HostKeyAlias=192.168.68.1 \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts_kecho1 \
  -o ConnectTimeout=30 \
  -i /home/hatch/.ssh/id_ed25519 \
  felix@100.114.116.23 "$@"
