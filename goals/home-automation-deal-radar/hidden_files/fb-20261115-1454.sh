#!/bin/bash
RUNID="20261115-1454"
HF="$HOME/workspace/goals/home-automation-deal-radar/hidden_files"
OUT="$HF/fb-$RUNID"
mkdir -p "$OUT"
LAT=41.8781; LON=-87.6298; RADIUS=60
declare -A Q
Q[catgenie]="catgenie 120"
Q[erv]="heat recovery ventilator"
Q[esp32]="ESP32"
Q[flairvent]="Flair Smart Vent"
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
Q[zoneboard]="zone control board"
Q[smoke]="First Alert smoke carbon monoxide"
Q[smoke2]="smoke CO detector"
for k in catgenie erv esp32 flairvent keen labelprinter lux mmwave plugs probes puck snzb06p valve vent4x10 zen17 zoneboard smoke smoke2; do
  /opt/hatch/bin/facebook-cli marketplace search --query "${Q[$k]}" --latitude $LAT --longitude=$LON --radius-in-miles $RADIUS --out "$OUT/$k.json" > "$OUT/$k.err" 2>&1
  echo "done $k $(wc -c < "$OUT/$k.json" 2>/dev/null || echo 0)"
done
echo "SWEEP COMPLETE $RUNID"
