#!/bin/bash
# FB Marketplace sweep — 2026-10-13 21:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set A; ERV rotation: heat recovery ventilator
# Plus new spec targets: catgenie_120 (URGENT), label_printer, 4x12 plain vents (1b)
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261013-2127
mkdir -p "$OUTDIR"
LAT=41.8781; LNG="-87.6298"; R=60
declare -A Q=(
  ["keen"]="Keen Home Smart Vent"
  ["lux"]="Tuya Zigbee illuminance sensor"
  ["snzb06p"]="SNZB-06P"
  ["mmwave"]="Tuya mmWave Zigbee presence 24GHz"
  ["plugs"]="Zigbee power monitoring plug 15A US"
  ["probes"]="Zigbee DS18B20 temperature probe"
  ["puck"]="Tuya temp humidity Zigbee"
  ["zen17"]="Zooz ZEN17"
  ["valve"]="1/2 motorized ball valve NPT"
  ["esp32"]="ESP32-C3 SuperMini"
  ["door"]="Zigbee door window sensor"
  ["erv"]="heat recovery ventilator"
  ["xfmr"]="24VAC transformer HVAC"
  ["catgenie"]="catgenie 120"
  ["labelprinter"]="thermal label printer bluetooth"
  ["vent4x12"]="4x12 floor register vent"
)
for k in $(for k in "${!Q[@]}"; do echo "$k"; done | sort); do
  q="${Q[$k]}"
  out="$OUTDIR/$k.json"
  facebook-cli marketplace search --query "$q" --latitude "$LAT" --longitude "$LNG" --radius-in-miles "$R" --limit 20 --out "$out" >/dev/null 2>"$OUTDIR/$k.err"
  if [ -s "$out" ]; then
    echo "=== $k : ${Q[$k]} ==="
    jq -r '(if type=="array" then . else .data end) | .[] | "\(.listing_id // .id) | \(.title) | \(.price // .formatted_price // "?") | \(.location // .marketplace_listing_location // "?")"' "$out" 2>/dev/null
  else
    echo "=== $k : ${Q[$k]} === (no output: $(head -c 200 "$OUTDIR/$k.err"))"
  fi
done
