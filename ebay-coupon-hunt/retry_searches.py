#!/usr/bin/env python3
"""Retry runner for the eBay sweep using curl (urllib chokes on chunked
responses through the egress proxy: IncompleteRead). The submit response
usually already carries result_json when state=COMPLETED; otherwise poll
the request record. Skips slugs already fresh from the first run."""
import json, os, subprocess, sys, time

TOKEN = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()
BASE = "https://ssh.aylons.com"
OUTDIR = os.path.expanduser("~/workspace/ebay-coupon-hunt/raw")

QUERIES = [
    ("plug_thirdreality", "ThirdReality Zigbee smart plug", 60),
    ("plug_sonoff", "SONOFF Zigbee smart plug S31", 60),
    ("plug_ikea", "IKEA TRETAKT Zigbee plug", 60),
    ("plug_generic", "Zigbee smart plug energy monitoring Home Assistant", 40),
    ("mmwave_sonoff", "SONOFF SNZB-06P Zigbee presence sensor", 60),
    ("mmwave_tuya", "Zigbee mmWave human presence sensor", 60),
    ("lux_zigbee", "Zigbee illuminance light sensor lux", 60),
    ("lux_ts0222", "TS0222 Zigbee light sensor", 60),
    ("leak_zigbee", "Zigbee water leak sensor", 60),
    ("leak_sonoff", "SONOFF SNZB-05P water leak sensor", 60),
    ("bulb_zl1", "THIRDREALITY Zigbee smart bulb ZL1", 80),
    ("bulb_zigbee_e26", "Zigbee E26 smart bulb", 60),
    ("smoke_zcombo", "First Alert ZCOMBO Z-Wave smoke carbon monoxide", 80),
    ("smoke_zwave", "Z-Wave smoke CO detector First Alert", 80),
    ("keen_vent", "Keen Home Smart Vent 4x10", 120),
    ("nic_i350t2", "Intel I350-T2 low profile", 60),
    ("nic_i350t4", "Intel I350-T4 low profile", 80),
    ("nic_i226", "Intel I226-V network card low profile", 80),
    ("esp32c3", "ESP32-C3 SuperMini development board", 60),
    ("esp32c6", "ESP32-C6 development board", 60),
    ("microswitch", "Omron SS-5 microswitch pin plunger", 60),
    ("microswitch_gl", "SS-5GL hinge lever microswitch", 60),
    ("reed", "reed switch magnetic contact sensor", 40),
    ("secolarm", "Seco-Larm SM-4103 recessed magnetic contact", 60),
    ("magnets", "neodymium disc magnets 10x3mm", 40),
    ("badge_reel", "KEY-BAK retractable badge reel heavy duty", 60),
    ("badge_reel2", "heavy duty retractable badge holder reel metal", 60),
    ("monsieur", "Monsieur Madame livres francais lot Hachette", 150),
    ("monsieur2", "Mr Men Little Miss French books lot", 150),
    ("catgenie", "CatGenie 120", 300),
    ("dji_micmini", "DJI Mic Mini", 120),
]

SKIP = {"lux_zigbee", "lux_ts0222", "secolarm", "monsieur", "monsieur2"}

def curl(args, outfile=None, timeout=90):
    cmd = ["curl", "-sS", "-m", "60"] + args
    if outfile:
        cmd += ["-o", outfile, "-w", "%{http_code}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r

def submit(slug, query, max_price):
    body = {"caller": "felix", "target": "scout",
            "procedure": "scout.ebay.search_listings",
            "params": {"query": query, "max_price": max_price, "limit": 20,
                       "caller": "felix"},
            "priority": "normal", "ttl_sec": 172800}
    bfile = f"/tmp/sub_body_{slug}.json"
    with open(bfile, "w") as f:
        json.dump(body, f)
    for attempt in range(1, 4):
        r = curl(["-X", "POST", BASE + "/v2/axi/submit",
                  "-H", "Authorization: Bearer " + TOKEN,
                  "-H", "Content-Type: application/json",
                  "-H", "Connection: close", "-d", "@" + bfile],
                 outfile=f"/tmp/sub_{slug}.json")
        if r.stdout.strip() == "200":
            try:
                d = json.load(open(f"/tmp/sub_{slug}.json"))
            except Exception as e:
                print(f"{slug}: submit parse fail attempt {attempt}: {e}")
                time.sleep(3)
                continue
            if d.get("ok") and d.get("req_id"):
                return d
            print(f"{slug}: submit ok=false attempt {attempt}: {str(d)[:300]}")
        else:
            print(f"{slug}: HTTP {r.stdout.strip()} attempt {attempt} err={r.stderr[:200]}")
        time.sleep(3)
    return None

def poll(req_id, slug):
    for attempt in range(12):
        r = curl([BASE + f"/v2/axi/requests/{req_id}",
                  "-H", "Authorization: Bearer " + TOKEN,
                  "-H", "Connection: close"],
                 outfile=f"/tmp/full_{slug}.json")
        if r.stdout.strip() == "200":
            try:
                d = json.load(open(f"/tmp/full_{slug}.json"))
            except Exception:
                time.sleep(5)
                continue
            req = d.get("request", d)
            if req.get("state") == "COMPLETED":
                rj = req.get("result_json")
                return json.loads(rj) if isinstance(rj, str) else rj
            if req.get("state") in ("FAILED", "ERROR", "CANCELLED"):
                print(f"{slug}: state {req.get('state')} reason={req.get('state_reason')}")
                return None
        time.sleep(5)
    print(f"{slug}: poll timed out")
    return None

def run_one(slug, query, max_price):
    d = submit(slug, query, max_price)
    if not d:
        print(f"{slug}: SUBMIT FAILED")
        return None
    rj = d.get("result_json")
    if d.get("state") == "COMPLETED" and rj:
        result = json.loads(rj) if isinstance(rj, str) else rj
    else:
        result = poll(d["req_id"], slug)
    if result is None:
        print(f"{slug}: NO RESULT")
        return None
    with open(os.path.join(OUTDIR, slug + ".json"), "w") as f:
        json.dump(result, f, indent=1)
    items = result.get("items", [])
    print(f"== {slug} ({query}) count={result.get('count')} ==")
    for it in items[:14]:
        print(f"  ${it['price']:.2f}+${it['shipping']:.2f}=${it['total']:.2f} [{it['seller']}] {it['title'][:95]} | {it['item_id']}")
    return result

only = sys.argv[1:] if len(sys.argv) > 1 else None
for slug, q, mx in QUERIES:
    if slug in SKIP and not only:
        print(f"{slug}: SKIPPED (already fresh this run)")
        continue
    if only and slug not in only:
        continue
    try:
        run_one(slug, q, mx)
    except Exception as e:
        print(f"{slug}: ERROR {e}")
    time.sleep(1)
print("DONE")
