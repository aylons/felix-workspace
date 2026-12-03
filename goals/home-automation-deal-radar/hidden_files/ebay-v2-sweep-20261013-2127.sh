#!/bin/bash
# eBay sweep via Scout V2 — 2026-10-13 21:27 CDT run
# scout.ebay.search_listings, query-only (500 bug fixed 2026-10-13, ~1-3s/call)
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/ebay-v2-20261013-2127
mkdir -p "$OUTDIR"
declare -A Q=(
  ["catgenie"]="catgenie 120"
  ["cg_proc"]="catgenie 120 processor"
  ["keen"]="Keen Home Smart Vent 4x12"
  ["lux"]="Tuya Zigbee illuminance sensor 100000 lux"
  ["snzb06p"]="Sonoff SNZB-06P"
  ["mmwave"]="Tuya mmWave Zigbee presence 24GHz"
  ["plugs"]="Zigbee power monitoring plug 15A US"
  ["probes"]="Zigbee DS18B20 temperature probe"
  ["puck"]="Tuya TS0201 Zigbee temp humidity"
  ["valve"]="1/2 motorized ball valve NPT 12V"
  ["esp32"]="ESP32-C3 SuperMini MAX485"
  ["ql810w"]="Brother QL-810W label printer"
  ["ql820"]="Brother QL-820NWB label printer"
  ["phomemo"]="Phomemo M220 label printer"
  ["erv"]="heat recovery ventilator"
)
for k in $(for k in "${!Q[@]}"; do echo "$k"; done | sort); do
  q="${Q[$k]}"
  out="$OUTDIR/ebay_$k.json"
  python3 ~/workspace/agent-bridge/v2call.py scout.ebay.search_listings "{\"query\":\"$q\"}" >"$out" 2>"$OUTDIR/ebay_$k.err"
  python3 - "$out" <<'EOF' 2>/dev/null || echo "  (parse failed)"
import json,sys
d=json.load(open(sys.argv[1]))
res=d.get("result",{})
print("  count:",res.get("count"),"cached:",d.get("cached"))
for it in res.get("items",[])[:8]:
    print("   ", it.get("item_id"), "|", it.get("title","")[:70], "| $%s/%s"%(it.get("price"),it.get("total")), "|", it.get("seller"))
EOF
done
