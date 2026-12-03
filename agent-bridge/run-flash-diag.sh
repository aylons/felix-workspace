#!/bin/bash
# Felix: run Antigravity Flash diagnostic for the Ada/browser_automation
# degraded-consult problem. Read-only (agy plan mode). Output on stdout.
date "+START %F %T %Z"
PROMPT=$(cat /home/felix/ada-diag-prompt-flash.txt)
sudo -n -u aylons env HOME=/home/aylons bash -c \
  'cd /home/aylons && timeout 1500 /home/aylons/.local/bin/agy -p "$1" --model gemini-3.8-flash-high --mode plan' \
  _ "$PROMPT"
echo "AGY_FLASH_EXIT=$?"
date "+END %F %T %Z"
