#!/bin/bash
# FB Marketplace sweep — 2026-10-13 18:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set B; ERV rotation: Fantech ERV
# Plus new spec targets: catgenie_120 (URGENT), label_printer, 4x12 plain vents (1b)
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261013-1827
mkdir -p "$OUTDIR"
LAT=41.8781; LNG="-87.6298"; R=60
declare -A Q=(
  ["keen"]="Keen Smart Vent Zigbee"
  ["lux"]="Zigbee illuminance sensor 0-100k"
  ["snzb06p"]="Sonoff presence sensor Zigbee"
  ["mmwave"]="Tuya presence sensor mmWave Zigbee"
  ["plugs"]="Zigbee smart plug energy monitoring 15A"
  ["probes"]="Zigbee temperature probe external sensor"
  ["puck"]="Sonoff SNZB-02D"
  ["zen17"]="Zooz ZEN17 multi relay"
  ["valve"]="motorized ball valve 1/2 NPT 12V"
  ["esp32"]="ESP32-C3 SuperMini MAX485"
  ["door"]="Zigbee contact sensor window door"
  ["erv"]="Fantech ERV"
  ["xfmr"]="24V transformer HVAC 40VA"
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
