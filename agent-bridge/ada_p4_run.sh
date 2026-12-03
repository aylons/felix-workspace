#!/bin/bash
# Ada Phase 2 fix — Priority 4 implementation run (agy, Hydrogen, accept-edits)
cd /home/aylons/projects/faifo/.worktrees/fix-ada-phase2-grounding || exit 1
sudo -n -u aylons env HOME=/home/aylons /home/aylons/.local/bin/agy -p "$(cat /tmp/ada_p4_prompt.txt)" --mode accept-edits --dangerously-skip-permissions --model gemini-4-hydrogen-medium > /tmp/ada_p4_agy.log 2>&1
echo "AGY_EXIT=$?" >> /tmp/ada_p4_agy.log
