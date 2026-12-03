#!/bin/bash
D=~/workspace/goals/home-automation-deal-radar/hidden_files/fb-20261019-0327
LOC="--latitude 41.8781 --longitude -87.6298 --radius-in-miles 60"
run() { q="$1"; maxp="$2"; n="$3"
  facebook-cli marketplace search -q "$q" $LOC --max-price "$maxp" > "$D/$n.json" 2>"$D/$n.err"
}
run "catgenie 120" 200 catgenie
run "zigbee door sensor" 20 door
run "heat recovery ventilator" 300 erv
run "esp32" 15 esp32
run "Keen Home Smart Vent 4x10" 85 keen
run "phomemo" 40 labelprinter
run "zigbee illuminance sensor" 12 lux
run "SNZB-06P" 22 mmwave
run "zigbee power monitoring plug" 10 plugs
run "zigbee temperature probe" 10 probes
run "sonoff SNZB-02D" 7 puck
run "SNZB-06P presence" 22 snzb06p
run "1/2 motorized ball valve stainless" 35 valve
run "floor register 4x10" 15 vent4x10
run "Zooz ZEN17" 80 zen17
echo done
