#!/bin/bash
# FB Marketplace sweep — 2026-10-18 21:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set B (15 queries);
# ERV rotation: "heat recovery ventilator"
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261018-2127"
mkdir -p "$OUTDIR"
declare -A queries=(
  ["erv"]="heat recovery ventilator"
  ["keen"]="Flair Smart Vent"
  ["lux"]="Tuya Zigbee illuminance"
  ["snzb06p"]="Tuya mmWave Zigbee"
  ["mmwave"]="human presence 5.8GHz"
  ["probes"]="Zigbee temperature probe DS18B20"
  ["plugs"]="S31 Lite zb"
  ["zen17"]="Zigbee relay module"
  ["esp32"]="MAX485"
  ["valve"]="CR02 1/2 ball valve"
  ["catgenie"]="catgenie 120 processor"
  ["labelprinter"]="portable bluetooth label printer"
  ["vent4x10"]="4x10 floor vent"
  ["puck"]="Tuya temperature humidity Zigbee"
  ["door"]="door sensor"
)
i=0; n=${#queries[@]}
for k in erv keen lux snzb06p mmwave probes plugs zen17 esp32 valve catgenie labelprinter vent4x10 puck door; do
  i=$((i+1))
  q="${queries[$k]}"
  echo "[$i/$n] $q"
  /opt/hatch/bin/facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude "-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/$k.json" 2>"$OUTDIR/$k.err"
  echo "  exit=$?"
done
echo DONE
