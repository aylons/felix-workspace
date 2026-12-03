#!/bin/bash
# FB Marketplace sweep — set A, ERV rotation "energy recovery ventilator" (2026-10-18 12:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261018-1227"
mkdir -p "$OUTDIR"
declare -A queries=(
  [erv]="energy recovery ventilator"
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
  [catgenie]="catgenie 120"
  [labelprinter]="portable bluetooth label printer"
  [vent4x10]="4x10 floor register"
)
i=0; n=${#queries[@]}
for k in erv keen lux snzb06p mmwave plugs probes puck zen17 valve esp32 door catgenie labelprinter vent4x10; do
  i=$((i+1))
  q="${queries[$k]}"
  echo "[$i/$n] $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude "-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/$k.json" 2>"$OUTDIR/$k.err"
  echo "  exit=$?"
done
echo DONE
