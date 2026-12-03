#!/bin/bash
# FB Marketplace sweep — set B, ERV rotation "energy recovery ventilator" (2026-10-07 15:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-1527"
mkdir -p "$OUTDIR"
declare -A queries=(
  [erv]="energy recovery ventilator"
  [keen]="Keen Home Smart Vent"
  [lux]="Tuya Zigbee illuminance"
  [snzb06p]="SNZB-06P"
  [mmwave]="Tuya mmWave Zigbee 24GHz"
  [probes]="Zigbee temperature probe DS18B20"
  [plugs]="Zigbee power monitoring plug 15A US"
  [valve]="1/2 motorized ball valve brass NPT"
  [esp32]="ESP32-C3 SuperMini"
  [puck]="Tuya temp humidity Zigbee"
  [zen17]="Zooz ZEN17"
  [door]="Zigbee door window sensor"
  [xfmr]="24VAC transformer"
)
i=0
for key in erv keen lux snzb06p mmwave probes plugs valve esp32 puck zen17 door xfmr; do
  q="${queries[$key]}"
  i=$((i+1))
  echo "[$i/13] $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/${key}.json" 2>"$OUTDIR/${key}.err"
  echo "  exit=$?"
done
echo DONE
