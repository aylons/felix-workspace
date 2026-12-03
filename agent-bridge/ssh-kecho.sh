#!/bin/bash
# Felix -> kecho (192.168.68.67, Gustavo's router machine) SSH wrapper.
# Path: this VM -> tailnet proxy -> bruno-vps -> felix-ts-exit sidecar netns
# (exit node homeassistant) -> home LAN -> kecho:22. Auth is end-to-end with
# this VM's ~/.ssh/id_ed25519 (user felix on kecho); no key material on the VPS.
exec ssh -o ProxyCommand="$HOME/workspace/agent-bridge/ssh-vps.sh /home/felix/kecho-pipe.sh" \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts_lan \
  -o ConnectTimeout=30 \
  -i /home/hatch/.ssh/id_ed25519 \
  felix@192.168.68.67 "$@"
