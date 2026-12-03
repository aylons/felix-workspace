#!/bin/bash
# Torque drive watch — 2026-11-17 afternoon drive only.
# Read-only poll of HA every 2 min until 17:45 America/Chicago, then exits.
# Logs: HTTP code of /api/torque + state/last_changed of the 3 main car sensors.
LOG="$HOME/workspace/car-improvements/torque-drive-watch-2026-11-17.log"
TOKEN=$(cat "$HOME/.config/felix-ha/token")
BASE="https://home.aylons.com"
END_EPOCH=$(TZ=America/Chicago date -d "2026-11-17 17:45:00" +%s)
while [ "$(date +%s)" -lt "$END_EPOCH" ]; do
  TS=$(TZ=America/Chicago date "+%Y-%m-%d %H:%M:%S %Z")
  CODE=$(curl -sS -o /dev/null -w "%{http_code}" -m 12 -H "Authorization: Bearer $TOKEN" "$BASE/api/torque" 2>/dev/null)
  LINE="$TS torque_http=$CODE"
  for E in sensor.car_vehicle_speed sensor.car_engine_rpm sensor.car_engine_coolant_temperature; do
    S=$(curl -sS -m 12 -H "Authorization: Bearer $TOKEN" "$BASE/api/states/$E" 2>/dev/null | python3 -c "import sys,json; s=json.load(sys.stdin); print(s['state']+'@'+s['last_changed'])" 2>/dev/null || echo "ERR")
    LINE="$LINE $E=$S"
  done
  echo "$LINE" >> "$LOG"
  sleep 120
done
echo "$(TZ=America/Chicago date '+%Y-%m-%d %H:%M:%S %Z') watch ended (window closed)" >> "$LOG"
