#!/bin/bash
# FB Marketplace sweep — set B, ERV rotation "energy recovery ventilator" (2026-10-17 21:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261017-2127"
mkdir -p "$OUTDIR"
declare -A queries=(
  [erv]="energy recovery ventilator"
  [keen]="Keen Home Smart Vent"
  [lux]="Zigbee light sensor 100000 lux"
  [snzb06p]="SNZB-06P"
  [mmwave]="human presence 24GHz"
  [probes]="Tuya Zigbee waterproof probe"
  [plugs]="S31 Lite zb"
  [valve]="U.S. Solid 1/2 brass valve 12V"
  [esp32]="ESP32 RS485"
  [puck]="Sonoff SNZB-02D"
  [zen17]="Zooz ZEN17"
  [catgenie]="catgenie 120"
  [labelprinter]="58mm bluetooth label printer"
  [vent4x10]="4x10 floor register"
  [door]="microswitch door window"
)
i=0
for key in erv keen lux snzb06p mmwave probes plugs valve esp32 puck zen17 catgenie labelprinter vent4x10 door; do
  q="${queries[$key]}"
  i=$((i+1))
  echo "[$i/15] $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/${key}.json" 2>"$OUTDIR/${key}.err"
  echo "  exit=$?"
done
echo DONE
