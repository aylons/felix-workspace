#!/bin/bash
# REFERENCE ONLY — deployment fragment, not executed by the prototype.
# Runs INSIDE saopaulo CT 101 (Frigate host), where the API is localhost.
# The live wrapper (to be built at activation time, see README) calls this
# over ssh, then scores the frames with poop_check.py on this VM.
#
#   pct exec 101 -- curl -s http://127.0.0.1:5000/api/living_room/latest.jpg \
#       -o /tmp/poopwatch/latest.jpg
#   pct exec 101 -- curl -s \
#       "http://127.0.0.1:5000/api/events?after=$AFTER&before=$NOW&camera=living_room&limit=100" \
#       -o /tmp/poopwatch/events.json
#
# AFTER = now minus 20 min (EVENT_HOLD_MIN), NOW = current epoch.
# Then on this VM:
#   python3 poop_check.py --baseline baseline/living_room_clean.jpg \
#       --current /tmp/poopwatch/latest.jpg --roi-set full_frame \
#       --events /tmp/poopwatch/events.json --state state.json
# Exit 1 (ALERT) -> report to the main agent, which messages Gustavo.
# Exit 2 (ABSTAIN) -> do not alert; log, keep old baseline.
echo "reference only - see README.md deployment section"
