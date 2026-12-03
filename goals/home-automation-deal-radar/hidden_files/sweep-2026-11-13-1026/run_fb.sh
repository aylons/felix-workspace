#!/bin/bash
queries=("Ring Alarm outdoor contact sensor" "Z-Wave sensor" "First Alert ZCOMBO" "Zigbee sensor" "Sonoff" "ThirdReality" "Keen Home smart vent" "CatGenie 120" "Aqara sensor" "presence sensor mmWave" "Fluke" "Magna-Tiles")
centers=("41.73 -88.33 mont" "41.67 -87.99 lemont")
i=0
for c in "${centers[@]}"; do
  set -- $c; lat=$1; lon=$2; tag=$3
  for q in "${queries[@]}"; do
    i=$((i+1))
    /opt/hatch/bin/facebook-cli marketplace search --query "$q" --latitude $lat --longitude $lon --radius-in-miles 25 --max-listing-age-in-days 3 --limit 20 --out "fb_${tag}_${i}.json" >/dev/null 2>"fb_${tag}_${i}.err" || echo "FAIL $tag $q"
  done
done
echo DONE $i
