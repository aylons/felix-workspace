#!/bin/bash
# eBay sweep via Scout V2 — 2026-10-16 12:27 CDT run
# scout.ebay.search_listings; ERV rotation: RenewAire (cap 300)
# NOTE: scout quirk — pass max_price+limit or the action 500s.
# Landscape snapshots (no price gate) on keen vents + ERV per standing rule.
OUTDIR=~/workspace/goals/home-automation-deal-radar/hidden_files/ebay-v2-20261016-1227
mkdir -p "$OUTDIR"
run_q() {
  local k="$1"; local q="$2"; local cap="$3"
  local out="$OUTDIR/ebay_$k.json"
  python3 ~/workspace/agent-bridge/v2call.py scout.ebay.search_listings "{\"query\":\"$q\",\"limit\":20,\"max_price\":$cap}" >"$out" 2>"$OUTDIR/ebay_$k.err"
  python3 - "$out" "$OUTDIR/ebay_$k.err" <<'EOF' 2>/dev/null || echo "  (parse failed: $(head -c 150 "$OUTDIR/ebay_'$k'.err" 2>/dev/null))"
import json,sys
d=json.load(open(sys.argv[1]))
res=d.get("result",{})
print("  count:",res.get("count"),"cached:",d.get("cached"),"status:",d.get("status"))
for it in res.get("items",[])[:8]:
    print("   ", it.get("item_id"), "|", it.get("title","")[:70], "| $%s/%s"%(it.get("price"),it.get("total")), "|", it.get("seller"))
EOF
}
run_q catgenie "catgenie 120" 200
run_q cg_proc "catgenie 120 processor" 150
run_q keen "Keen Home Smart Vent 4x10" 85
run_q lux "Tuya Zigbee illuminance sensor 100000 lux" 12
run_q snzb06p "Sonoff SNZB-06P" 22
run_q mmwave "Tuya mmWave Zigbee presence 24GHz" 22
run_q plugs "Zigbee power monitoring plug 15A US" 10
run_q probes "Zigbee DS18B20 temperature probe" 10
run_q puck "Tuya TS0201 Zigbee temp humidity" 7
run_q valve "1/2 motorized ball valve NPT 12V" 35
run_q esp32 "ESP32-C3 SuperMini MAX485" 8
run_q phomemo_m110 "Phomemo M110 bluetooth label printer" 40
run_q niimbot_b21 "Niimbot B21 label printer" 40
run_q bt58mm "58mm bluetooth thermal printer" 40
run_q erv "RenewAire" 300
echo "=== LANDSCAPE SNAPSHOTS (no price gate) ==="
run_q keen_ls "Keen Home Smart Vent" 9999
run_q erv_ls "energy recovery ventilator" 9999
