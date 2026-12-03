#!/bin/bash
# ha-deal-radar FB sweep 2026-10-23 00:27 CDT. ERV rotation this run: "Fantech ERV".
OUTDIR="$HOME/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261023-0027"
mkdir -p "$OUTDIR"
LAT=41.8781; LON=-87.6298; RAD=60
run() {
  local name="$1"; local q="$2"; local mp="$3"
  local args=(marketplace search -q "$q" --latitude "$LAT" --longitude "$LON" --radius-in-miles "$RAD")
  [ -n "$mp" ] && args+=(--max-price "$mp")
  /opt/hatch/bin/facebook-cli "${args[@]}" > "$OUTDIR/$name.json" 2>"$OUTDIR/$name.err"
  echo "$name exit=$? size=$(stat -c%s "$OUTDIR/$name.json" 2>/dev/null)"
}
run keen   "Keen Home Smart Vent" 85
run erv    "Fantech ERV" ""
run catgenie "CatGenie 120" 200
run lux    "Tuya Zigbee illuminance" 12
run mmwave "Tuya mmWave Zigbee" 22
run snzb06p "SNZB-06P" 22
run probes "Zigbee temperature probe DS18B20" 10
run plugs  "Zigbee power monitoring plug" 10
run puck   "Tuya TS0201" 7
run valve  "1/2 motorized ball valve stainless NPT" 35
run esp32  "ESP32-C3 SuperMini" 8
run zen17  "Zooz ZEN17" ""
run vent410 "4x10 floor register" 15
run rs485  "MAX485 module" 8
echo DONE
