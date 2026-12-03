#!/bin/bash
# Felix: Flash agents implement the Argon gate-fix spec. accept-edits mode.
date "+START %F %T %Z"
cp /home/felix/Argon-Spec-Captain-Consult-Gate-Fix-2026-11-08.md /tmp/argon-spec-gate-fix.md
chmod 644 /tmp/argon-spec-gate-fix.md
PROMPT=$(cat /home/felix/ada-impl-prompt-flash.txt)
sudo -n -u aylons env HOME=/home/aylons bash -c \
  'cd /home/aylons/projects/faifo && timeout 3000 /home/aylons/.local/bin/agy -p "$1" --model gemini-3.8-flash-high --mode accept-edits --dangerously-skip-permissions' \
  _ "$PROMPT"
echo "AGY_IMPL_EXIT=$?"
date "+END %F %T %Z"
