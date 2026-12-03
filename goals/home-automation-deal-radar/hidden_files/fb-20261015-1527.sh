#!/bin/bash
# FB Marketplace sweep — 2026-10-15 15:27 CDT run
# 41.8781, -87.6298, 60-mile radius; set A; ERV rotation: Fantech ERV
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261015-1527
mkdir -p "$OUTDIR"
LAT=41.8781; LNG="-87.6298"; R=60
declare -A Q=(
  ["erv"]="Fantech ERV"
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
  ["xfmr"]="24V transformer HVAC 40VA"
  ["catgenie"]="catgenie 120"
  ["labelprinter"]="mini bluetooth thermal printer"
  ["vent4x10"]="4x10 floor register vent"
)
for k in $(for k in "${!Q[@]}"; do echo "$k"; done | sort); do
  q="${Q[$k]}"
  out="$OUTDIR/$k.json"
  facebook-cli marketplace search --query "$q" --latitude "$LAT" --longitude="$LNG" --radius-in-miles "$R" --limit 20 --out "$out" >/dev/null 2>"$OUTDIR/$k.err"
  if [ -s "$out" ]; then
    echo "=== $k : ${Q[$k]} === OK"
  else
    echo "=== $k : ${Q[$k]} === (no output: $(head -c 120 "$OUTDIR/$k.err"))"
  fi
done
echo DONE
