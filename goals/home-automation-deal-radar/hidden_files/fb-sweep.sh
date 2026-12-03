#!/bin/bash
# FB marketplace sweep for the ha-deal-radar. Usage: fb-sweep.sh <runid> e.g. 20261020-0027
RUNID="$1"
HF="$HOME/workspace/goals/home-automation-deal-radar/hidden_files"
OUT="$HF/fb-$RUNID"
mkdir -p "$OUT"
cd "$OUT" || exit 1
LAT=41.8781; LON=-87.6298; RADIUS=60
declare -A Q
Q[catgenie]="catgenie 120"
Q[door]="door window sensor"
Q[erv]="Broan ERV"
Q[esp32]="ESP32"
Q[keen]="Keen Home Smart Vent"
Q[labelprinter]="label printer"
Q[lux]="Zigbee illuminance sensor"
Q[mmwave]="mmWave presence sensor"
Q[plugs]="Zigbee power monitoring plug"
Q[probes]="Zigbee temperature probe DS18B20"
Q[puck]="Zigbee temperature humidity sensor"
Q[snzb06p]="SNZB-06P"
Q[valve]="motorized ball valve"
Q[vent4x10]="4x10 vent"
Q[zen17]="Zooz ZEN17"
for k in catgenie door erv esp32 keen labelprinter lux mmwave plugs probes puck snzb06p valve vent4x10 zen17; do
  /opt/hatch/bin/facebook-cli marketplace search --query "${Q[$k]}" \
    --latitude $LAT --longitude=$LON --radius-in-miles $RADIUS \
    --out "$OUT/$k.json" > "$OUT/$k.err" 2>&1
  echo "done $k"
done
echo "SWEEP COMPLETE $RUNID"
