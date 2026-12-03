#!/usr/bin/env python3
# Analyze a radar run: list new (unseen) IDs per query with title/price for manual triage.
import json, os, sys

RUN = sys.argv[1] if len(sys.argv) > 1 else "20261014-2127"
HF = os.path.expanduser("~/workspace/goals/home-automation-deal-radar/hidden_files")
SEEN_PATH = os.path.join(HF, "ha-radar-seen.json")
seen = set(json.load(open(SEEN_PATH))["seen"])

print("=== FB leg (fb-%s) ===" % RUN)
fbdir = os.path.join(HF, "fb-" + RUN)
new_fb = []
for fn in sorted(os.listdir(fbdir)):
    if not fn.endswith(".json"):
        continue
    q = fn[:-5]
    try:
        d = json.load(open(os.path.join(fbdir, fn)))
    except Exception as e:
        print("  %-14s parse error: %s" % (q, e)); continue
    items = d if isinstance(d, list) else d.get("data", [])
    if not items:
        print("  %-14s no results" % q); continue
    qnew = []
    for it in items:
        lid = str(it.get("listing_id") or it.get("id") or "")
        key = "fb:" + lid
        mark = "NEW " if key not in seen else "    "
        if key not in seen:
            qnew.append(key)
            new_fb.append(key)
        print("  %s%-14s %s | %s | %s | %s" % (mark, q, lid,
              str(it.get("title", ""))[:60],
              it.get("price") or it.get("formatted_price") or "?",
              str(it.get("location") or it.get("marketplace_listing_location") or "?")[:30]))
    if qnew:
        print("      -> %d new" % len(qnew))

print("\n=== eBay leg (ebay-v2-%s) ===" % RUN)
ebdir = os.path.join(HF, "ebay-v2-" + RUN)
new_eb = []
for fn in sorted(os.listdir(ebdir)):
    if not (fn.startswith("ebay_") and fn.endswith(".json")) or fn.endswith(".retry.json"):
        continue
    q = fn[5:-5]
    try:
        d = json.load(open(os.path.join(ebdir, fn)))
    except Exception as e:
        print("  %-14s parse error: %s" % (q, e)); continue
    res = d.get("result", {})
    items = res.get("items", [])
    if not items:
        print("  %-14s no results (status=%s cached=%s)" % (q, d.get("status"), d.get("cached"))); continue
    qnew = []
    for it in items:
        iid = str(it.get("item_id") or "")
        key = "eb:" + iid
        mark = "NEW " if key not in seen else "    "
        if key not in seen:
            qnew.append(key)
            new_eb.append(key)
        print("  %s%-14s %s | %s | $%s/$%s | %s" % (mark, q, iid,
              str(it.get("title", ""))[:60], it.get("price"), it.get("total"), it.get("seller")))
    if qnew:
        print("      -> %d new" % len(qnew))

print("\nNEW FB ids: %d | NEW eBay ids: %d" % (len(new_fb), len(new_eb)))
