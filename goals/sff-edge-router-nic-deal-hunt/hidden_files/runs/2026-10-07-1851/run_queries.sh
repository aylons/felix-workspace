#!/bin/bash
# sff-nic-deal-watch 18:51 CDT run — FB Marketplace sweep, Chicago 60mi, max $110
OUT=~/workspace/goals/sff-edge-router-nic-deal-hunt/hidden_files/runs/2026-10-07-1851
mkdir -p "$OUT/raw"
i=0
for q in "OptiPlex 7060 SFF" "OptiPlex 7070 SFF" "EliteDesk 800 G5 SFF" "ThinkCentre M920s" "HP ProDesk 600 G5 SFF" "i350-T2" "i350-T4" "Intel i226" "low profile NIC" "dual port NIC low profile"; do
  i=$((i+1))
  f=$(printf "%s/raw/q%02d.json" "$OUT" "$i")
  echo "[$i/10] $q"
  facebook-cli marketplace search --query "$q" --latitude 41.8781 --longitude="-87.6298" --radius-in-miles 60 --max-price 110 --limit 20 --out "$f" 2>&1 | tail -1
  echo "$q" > "$f.query"
done
echo "done"
