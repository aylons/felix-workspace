#!/bin/bash
# usage: run_remote.sh <remote_cmd_file> [attempts]
CMD_FILE="$1"
ATTEMPTS="${2:-8}"
for i in $(seq 1 "$ATTEMPTS"); do
  echo "=== attempt $i $(date +%T) ===" >&2
  timeout 45 ssh -o ProxyCommand="python3 $HOME/workspace/agent-bridge/sshproxy.py %h %p" -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts -o BatchMode=yes -o ConnectTimeout=20 -i ~/.ssh/id_ed25519 felix@ssh.aylons.com 'bash -s' < "$CMD_FILE" 2>&1
  rc=$?
  echo "=== rc=$rc ===" >&2
  if [ $rc -eq 0 ]; then exit 0; fi
  sleep 2
done
exit 1
