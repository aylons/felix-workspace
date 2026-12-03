#!/bin/bash
# FB Marketplace sweep — set C, ERV rotation "Broan ERV" (2026-10-07 09:27 CDT run)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261007-0927"
mkdir -p "$OUTDIR"
declare -A queries=(
  [erv]="Broan ERV"
  [keen]="Keen Home Smart Vent"
  [keen-recheck]="Keen smart vent"
  [lux]="Tuya Zigbee illuminance"
  [mmwave]="Tuya mmWave Zigbee"
  [snzb06p]="SNZB-06P"
  [plugs]="Zigbee power monitoring plug 15A US"
  [probes]="Zigbee temperature probe DS18B20"
  [puck]="Tuya TS0201 Zigbee"
  [esp32]="ESP32-C3 SuperMini"
  [valve]="1/2 motorized ball valve brass NPT"
  [xfmr]="24VAC transformer"
  [zen17]="Zooz ZEN17"
  [zen17-recheck]="ZEN17 relay"
  [door]="Zigbee door window sensor"
)
for k in erv keen keen-recheck lux mmwave snzb06p plugs probes puck esp32 valve xfmr zen17 zen17-recheck door; do
  q="${queries[$k]}"
  echo "== $k: $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/$k.json" 2>"$OUTDIR/$k.err"
  echo "  exit=$?"
done
echo DONE
