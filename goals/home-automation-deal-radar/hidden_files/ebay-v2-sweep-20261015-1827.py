#!/usr/bin/env python3
"""eBay Scout V2 sweep — 2026-10-15 18:27 CDT run. ERV rotation: RenewAire ERV."""
import json, subprocess, os

OUTDIR = os.path.expanduser("~/workspace/goals/home-automation-deal-radar/hidden_files/ebay-v2-20261015-1827")
os.makedirs(OUTDIR, exist_ok=True)

# (key, query, max_price) — max_price required to avoid the scout 500 quirk
QUERIES = [
    ("bt58mm",      "58mm bluetooth thermal printer", 40),
    ("catgenie",    "catgenie 120", 200),
    ("cg_proc",     "catgenie 120 processor", 150),
    ("erv",         "RenewAire ERV", 400),
    ("esp32",       "ESP32-C3 SuperMini MAX485", 15),
    ("keen",        "Keen Home Smart Vent 4x10", 85),
    ("lux",         "Tuya Zigbee illuminance sensor 100000 lux", 12),
    ("mmwave",      "Tuya mmWave Zigbee presence 24GHz", 22),
    ("niimbot_b21", "Niimbot B21 label printer", 40),
    ("phomemo_m110","Phomemo M110 bluetooth label printer", 40),
    ("plugs",       "Zigbee power monitoring plug 15A US", 10),
    ("probes",      "Zigbee DS18B20 temperature probe", 10),
    ("puck",        "Tuya TS0201 Zigbee temp humidity", 7),
    ("snzb06p",     "Sonoff SNZB-06P", 22),
    ("valve",       "1/2 motorized ball valve NPT 12V", 35),
]

for key, query, maxp in QUERIES:
    out = os.path.join(OUTDIR, f"ebay_{key}.json")
    err = os.path.join(OUTDIR, f"ebay_{key}.err")
    params = json.dumps({"query": query, "max_price": maxp, "limit": 20})
    p = subprocess.run(
        ["python3", os.path.expanduser("~/workspace/agent-bridge/v2call.py"),
         "scout.ebay.search_listings", params],
        capture_output=True, text=True, timeout=120)
    if p.returncode == 0 and p.stdout.strip():
        with open(out, "w") as f:
            f.write(p.stdout)
        with open(err, "w") as f:
            f.write(p.stderr)
        try:
            r = json.loads(p.stdout).get("result", {})
            print(f"{key}: count={r.get('count')} cached={json.loads(p.stdout).get('cached')}")
        except Exception:
            print(f"{key}: UNPARSEABLE")
    else:
        with open(err, "w") as f:
            f.write(p.stderr or p.stdout)
        print(f"{key}: FAILED rc={p.returncode} err={(p.stderr or p.stdout)[:150]}")
print("DONE")
