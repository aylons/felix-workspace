#!/bin/bash
# Launch Neon (agy) in plan mode to write the Ada phase-2 fix spec.
# Runs detached with nohup; output to /tmp/ada_spec_neon.log.
# Spec file target (written by the agent): /home/aylons/tmp/ada-phase2-fix-spec-2026-11-27.md
nohup sudo -n -u aylons env HOME=/home/aylons bash -c 'cd /home/aylons/projects/faifo && /home/aylons/.local/bin/agy -p "$(cat /tmp/ada-spec-neon-prompt.txt)" --mode plan --model gemini-4-neon-high' > /tmp/ada_spec_neon.log 2>&1 &
echo "launched pid $!"
