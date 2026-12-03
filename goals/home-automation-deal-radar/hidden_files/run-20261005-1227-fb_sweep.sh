#!/bin/bash
# FB Marketplace sweep — set A, ERV rotation "heat recovery ventilator" (2026-10-05 12:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/run-20261005-1227/fb"
mkdir -p "$OUTDIR"
queries=(
  "heat recovery ventilator"
  "Keen Home Smart Vent"
  "Tuya Zigbee illuminance"
  "SNZB-06P"
  "mmWave Zigbee"
  "Zigbee power monitoring plug 15A US"
  "Zigbee DS18B20 probe"
  "Tuya temp humidity Zigbee"
  "Zooz ZEN17"
  "1/2 inch motorized ball valve NPT"
  "ESP32-C3"
  "Zigbee door window sensor"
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
