#!/bin/bash
# FB Marketplace sweep — 2026-10-17 03:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set B (15 queries);
# ERV rotation: "energy recovery ventilator"
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261017-0327
mkdir -p "$OUTDIR"
LAT=41.8781; LNG="-87.6298"; R=60
declare -A Q=(
  ["erv"]="energy recovery ventilator"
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
for k in $(for k in "${!Q[@]}"; do echo "$k"; done | sort); do
  q="${Q[$k]}"
  out="$OUTDIR/$k.json"
  /opt/hatch/bin/facebook-cli marketplace search --query "$q" --latitude "$LAT" --longitude "$LNG" --radius-in-miles "$R" --limit 20 --out "$out" >/dev/null 2>"$OUTDIR/$k.err"
  if [ -s "$out" ]; then
    echo "=== $k : ${Q[$k]} ==="
    jq -r '(if type=="array" then . else .data end) | .[] | "\(.listing_id // .id) | \(.title) | \(.price // .formatted_price // "?") | \(.location // .marketplace_listing_location // "?")"' "$out" 2>/dev/null
  else
    echo "=== $k : ${Q[$k]} === (no output: $(head -c 200 "$OUTDIR/$k.err"))"
  fi
done
