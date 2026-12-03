#!/bin/bash
# Felix -> boring-node (public ssh.aylons.com) SSH wrapper.
# Same reason as ssh-vps.sh: this VM's ssh otherwise reads /root/.ssh
# (passwd home) instead of /home/hatch/.ssh and host verification fails,
# and direct egress is blocked (needs the sshproxy CONNECT tunnel).
# Default user felix (oci-test-key); set SSH_BORING_USER=aylons for aylons (id_ed25519).
USER="${SSH_BORING_USER:-felix}"
if [ "$USER" = aylons ]; then KEY=/home/hatch/.ssh/id_ed25519; else KEY=/home/hatch/.ssh/oci-test-key; fi
exec ssh -o ConnectTimeout=15 \
  -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts \
  -o ProxyCommand="python3 /home/hatch/workspace/agent-bridge/sshproxy.py %h %p" \
  -i "$KEY" \
  "$USER@ssh.aylons.com" "$@"
