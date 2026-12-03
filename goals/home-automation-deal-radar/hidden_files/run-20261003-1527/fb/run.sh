#!/bin/bash
run() {
  local slug="$1"; shift
  local query="$1"; shift
  timeout 120 facebook-cli marketplace search -q "$query" --latitude 41.8781 --longitude -87.6298 --radius-in-miles 60 --limit 20 >"${slug}.json" 2>"${slug}.err"
  echo "$slug exit=$?"
}
run q01 "energy recovery ventilator" 
run q02 "Keen Home Smart Vent"
run q03 "Tuya Zigbee illuminance"
run q04 "SNZB-06P"
run q05 "mmWave Zigbee"
run q06 "Zigbee power monitoring plug 15A US"
run q07 "Zigbee DS18B20 probe"
run q08 "Tuya temp/humidity Zigbee"
run q09 "1/2 inch motorized ball valve NPT"
run q10 "ESP32-C3"
run q11 "Zigbee door window sensor"
run q12 "Zooz ZEN17"
