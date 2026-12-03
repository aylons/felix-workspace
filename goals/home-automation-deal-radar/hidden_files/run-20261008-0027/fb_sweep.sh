#!/bin/bash
# FB Marketplace sweep — set B, ERV rotation "Fantech ERV" (2026-10-08 00:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/run-20261008-0027/fb"
mkdir -p "$OUTDIR"
declare -A queries=(
  [erv]="Fantech ERV"
  [keen]="Keen Home Smart Vent"
  [lux]="Tuya Zigbee illuminance"
  [snzb06p]="SNZB-06P"
  [mmwave]="mmWave Zigbee"
  [plugs]="Zigbee power monitoring plug 15A US"
  [probes]="Zigbee DS18B20 probe"
  [puck]="Tuya temp humidity Zigbee"
  [zen17]="Zooz ZEN17"
  [valve]="1/2 inch motorized ball valve NPT"
  [esp32]="ESP32-C3"
  [door]="Zigbee door window sensor"
  [xfmr]="24VAC transformer"
)
for k in erv keen lux snzb06p mmwave plugs probes puck zen17 valve esp32 door xfmr; do
  q="${queries[$k]}"
  echo "== $k: $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/$k.json" 2>"$OUTDIR/$k.err"
  echo "  exit=$?"
done
echo DONE
