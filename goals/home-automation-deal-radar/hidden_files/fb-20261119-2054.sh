#!/bin/bash
RUNID="20261119-2054"
HF="$HOME/workspace/goals/home-automation-deal-radar/hidden_files"
OUT="$HF/fb-$RUNID"
mkdir -p "$OUT/details"
LAT=41.8781; LON=-87.6298; RADIUS=60
declare -A Q
Q[catgenie]="catgenie 120"
Q[erv]="energy recovery ventilator"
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
  echo "done $k $(wc -c < "$OUT/$k.json" 2>/dev/null || echo 0) err:$(head -c 120 "$OUT/$k.err" | tr '\n' ' ')"
done
echo "SWEEP COMPLETE $RUNID"
curl -s -L -o "$HF/ebay-probe-20261119-2054.html" -w "ebay %{http_code} %{size_download}\n" "https://www.ebay.com/sch/i.html?_nkw=Keen+Home+Smart+Vent" --max-time 30 || echo "ebay curl failed"
curl -s -L -o "$HF/ali-probe-20261119-2054.html" -w "ali %{http_code} %{size_download}\n" "https://www.aliexpress.com/wholesale?SearchText=zigbee+illuminance+sensor" --max-time 30 || echo "ali curl failed"
grep -o "punish\|_____tmd_____" "$HF/ali-probe-20261119-2054.html" | head -1 || echo "ali no punish marker"
head -c 400 "$HF/ebay-probe-20261119-2054.html"; echo
