#!/bin/bash
# Felix: Antigravity Argon writes the Ada/gate-loop fix spec from the Flash
# assessment. Plan mode (design only). Output on stdout.
date "+START %F %T %Z"
cp /home/felix/ada-diag/flash-assessment.txt /tmp/ada-flash-assessment.txt
chmod 644 /tmp/ada-flash-assessment.txt
PROMPT=$(cat /home/felix/ada-spec-prompt-argon.txt)
sudo -n -u aylons env HOME=/home/aylons bash -c \
  'cd /home/aylons/projects/faifo && timeout 1800 /home/aylons/.local/bin/agy -p "$1" --model gemini-4-argon-high --mode plan' \
  _ "$PROMPT"
echo "AGY_ARGON_EXIT=$?"
date "+END %F %T %Z"
