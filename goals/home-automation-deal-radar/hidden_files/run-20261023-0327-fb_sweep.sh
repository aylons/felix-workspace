#!/bin/bash
# FB Marketplace sweep — 2026-10-23 03:27 CDT run; ERV rotation "Broan ERV" (cycle wraps)
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261023-0327"
mkdir -p "$OUTDIR"
run() {
  local k="$1"; local q="$2"
  echo "[$k] $q"
  /opt/hatch/bin/facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude "-87.6298" --radius-in-miles 60 --limit 20 > "$OUTDIR/$k.json" 2>"$OUTDIR/$k.err"
  echo "  exit=$?"
}
run erv "Broan ERV"
run keen "Keen Home"
run lux "zigbee illuminance sensor"
run snzb06p "SNZB-06P"
run mmwave "mmwave sensor"
run plugs "zigbee plug energy"
run probes "zigbee temperature probe"
run puck "SNZB-02D"
run zen17 "Zooz relay"
run valve "motorized ball valve"
run esp32 "ESP32 SuperMini"
run catgenie "catgenie 120"
run vent410 "4x10 floor register"
run flairvent "Flair vent"
echo DONE
