#!/bin/bash
# eBay sweep via Scout V2 — 2026-10-14 15:27 CDT run
# scout.ebay.search_listings, ERV rotation: Panasonic ERV; label-printer queries rotated
# to the Phomemo/Niimbot portable-BT class (spec include_keywords), Brother-class dropped.
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/ebay-v2-20261014-1527
mkdir -p "$OUTDIR"
declare -A Q=(
  ["catgenie"]="catgenie 120"
  ["cg_proc"]="catgenie 120 processor"
  ["keen"]="Keen Home Smart Vent 4x10"
  ["lux"]="Tuya Zigbee illuminance sensor 100000 lux"
  ["snzb06p"]="Sonoff SNZB-06P"
  ["mmwave"]="Tuya mmWave Zigbee presence 24GHz"
  ["plugs"]="Zigbee power monitoring plug 15A US"
  ["probes"]="Zigbee DS18B20 temperature probe"
  ["puck"]="Tuya TS0201 Zigbee temp humidity"
  ["valve"]="1/2 motorized ball valve NPT 12V"
  ["esp32"]="ESP32-C3 SuperMini MAX485"
  ["phomemo_m120"]="Phomemo M120 bluetooth label printer"
  ["niimbot_b21"]="Niimbot B21 label printer"
  ["bt58mm"]="58mm bluetooth thermal printer"
  ["erv"]="Panasonic ERV"
)
for k in $(for k in "${!Q[@]}"; do echo "$k"; done | sort); do
  q="${Q[$k]}"
  out="$OUTDIR/ebay_$k.json"
  python3 ~/workspace/agent-bridge/v2call.py scout.ebay.search_listings "{\"query\":\"$q\",\"limit\":20}" >"$out" 2>"$OUTDIR/ebay_$k.err"
  python3 - "$out" <<'EOF' 2>/dev/null || echo "  (parse failed: $(head -c 150 "$OUTDIR/ebay_'$k'.err" 2>/dev/null))"
import json,sys
d=json.load(open(sys.argv[1]))
res=d.get("result",{})
print("  count:",res.get("count"),"cached:",d.get("cached"))
for it in res.get("items",[])[:8]:
    print("   ", it.get("item_id"), "|", it.get("title","")[:70], "| $%s/%s"%(it.get("price"),it.get("total")), "|", it.get("seller"))
EOF
done
