#!/bin/bash
# FB Marketplace sweep — set B, ERV rotation "energy recovery ventilator" (2026-10-05 03:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/run-20261005-0327/fb"
mkdir -p "$OUTDIR"
queries=(
  "energy recovery ventilator"
  "Flair Smart Vent"
  "Zigbee light sensor 100000 lux"
  "human presence 24GHz"
  "human presence 5.8GHz"
  "Tuya mmWave Zigbee"
  "Tuya Zigbee waterproof probe"
  "S31 Lite zb"
  "MAX485"
  "ThirdReality"
  "U.S. Solid"
  "ZEN17"
)
i=0
for q in "${queries[@]}"; do
  i=$((i+1))
  fname=$(echo "$q" | tr ' /' '__' | tr -cd 'A-Za-z0-9_-')
  echo "[$i/${#queries[@]}] $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/${i}_${fname}.json" 2>"$OUTDIR/${i}_${fname}.err"
  echo "  exit=$?"
done
echo DONE
