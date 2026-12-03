#!/bin/bash
# FB Marketplace sweep — set A, ERV rotation "Panasonic ERV" (2026-10-07 12:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-1227"
mkdir -p "$OUTDIR"
queries=(
  "Panasonic ERV"
  "Keen Home Smart Vent"
  "Tuya Zigbee illuminance"
  "SNZB-06P"
  "human presence sensor Zigbee"
  "Zigbee temperature probe DS18B20"
  "Zigbee power monitoring plug 15A US"
  "ThirdReality smart plug power"
  "1/2 motorized ball valve brass NPT"
  "CR02 1/2 ball valve"
  "ESP32-C3"
  "Tuya temp humidity Zigbee"
  "Zooz ZEN17"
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
