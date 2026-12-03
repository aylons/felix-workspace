#!/bin/bash
# FB Marketplace sweep — 2026-10-15 09:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set A (full 16-query set); ERV rotation: energy recovery ventilator
# Vent size 4x10 confirmed (Gustavo re-measured 2026-10-14)
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261015-0927
mkdir -p "$OUTDIR"
LAT=41.8781; LNG="-87.6298"; R=60
declare -A Q=(
  ["erv"]="energy recovery ventilator"
  ["keen"]="Keen Home Smart Vent"
  ["lux"]="Zigbee light sensor 100000 lux"
  ["snzb06p"]="SNZB-06P"
  ["mmwave"]="human presence 24GHz"
  ["probes"]="Tuya Zigbee waterproof probe"
  ["plugs"]="ThirdReality"
  ["zen17"]="ZEN17"
  ["esp32"]="ESP32-C3"
  ["valve"]="US Solid"
  ["catgenie"]="catgenie 120"
  ["labelprinter"]="58mm bluetooth thermal label printer"
  ["vent4x10"]="4x10 floor register vent"
  ["xfmr"]="24VAC transformer"
  ["puck"]="SNZB-02D"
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
