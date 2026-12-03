#!/bin/bash
# Felix (VM) -> felix-notify service on bruno-home, via the tailnet SSH wrapper.
# Usage:
#   felix-notify.sh alert --tier 2|3 --title T --body B --key UNIQUE-KEY [--reason R] [--deadline-min N]
#   felix-notify.sh ack (--id ALERT_ID | --key UNIQUE-KEY)
#   felix-notify.sh snooze --id ALERT_ID
#   felix-notify.sh status
# Arguments are passed through to the on-VPS CLI; keep them shell-simple (no embedded quotes).
exec ~/workspace/agent-bridge/ssh-vps.sh "python3 /home/felix/felix-notify/felix_notify.py $*"
