#!/usr/bin/env python3
"""Diff raw/ vs raw_prev/ by item_id per slug; judge NEW listings against
the standing caps. Keen vents ignored entirely (need filled Nov 23)."""
import json, os, re

RAW = os.path.expanduser("~/workspace/ebay-coupon-hunt/raw")
PREV = os.path.expanduser("~/workspace/ebay-coupon-hunt/raw_prev")

def load(d, slug):
    p = os.path.join(d, slug + ".json")
    if not os.path.exists(p):
        return {}
    try:
        data = json.load(open(p))
    except Exception:
        return {}
    return {it["item_id"]: it for it in data.get("items", [])}

def qty_from_title(title):
    m = re.search(r"(\d+)\s*(?:pack|pcs|pc\b|count|bulbs?)", title, re.I)
    if m:
        return int(m.group(1))
    m = re.search(r"^(\d+)\s*x\b", title, re.I)
    if m:
        return int(m.group(1))
    return 1

def is_dji_mic_mini(title):
    t = title.lower()
    if any(k in t for k in ("cable", "cord", "adapter", "pop filter", "cover",
                            "case", "bag", "otg", "charging")):
        return False
    return "mic mini" in t and ("dji" in t or "microphone" in t)

def is_catgenie_unit(title):
    t = title.lower()
    if any(k in t for k in ("part", "cartridge", "refill", "scooper", "roller",
                            "scraper", "bearing", "scrubber", "shield", "guard",
                            "sani", "soap", "tilter", "bridge", "post", "sani")):
        return False
    return "catgenie" in t and ("120" in t or "unit" in t or "self-cleaning" in t
                                or "litter box" in t or "head" in t)

def is_zcombo(title):
    t = title.lower()
    return "zcombo" in t or ("first alert" in t and "z-wave" in t)

slugs = sorted(fn[:-5] for fn in os.listdir(RAW) if fn.endswith(".json"))
for slug in slugs:
    if slug == "keen_vent":
        continue
    new = load(RAW, slug)
    old = load(PREV, slug)
    fresh = [it for iid, it in new.items() if iid not in old]
    if not fresh:
        continue
    print(f"--- {slug}: {len(fresh)} NEW ---")
    for it in sorted(fresh, key=lambda x: x["total"]):
        title = it["title"]
        total = it["total"]
        flag = None
        if slug in ("plug_thirdreality", "plug_sonoff", "plug_ikea"):
            if total <= 10:
                flag = "PLUG <=$10"
        elif slug == "plug_generic":
            t = title.lower()
            if total <= 10 and ("thirdreality" in t or "sonoff" in t or "trekt" in t
                                or "tretakt" in t) and "monitor" in t:
                flag = "PLUG <=$10"
        elif slug in ("mmwave_sonoff", "mmwave_tuya"):
            if total <= 22:
                flag = "MMWAVE <=$22"
        elif slug == "bulb_zl1":
            per = total / max(1, qty_from_title(title))
            if per < 7.50:
                flag = f"ZL1 ${per:.2f}/bulb"
        elif slug in ("smoke_zcombo", "smoke_zwave"):
            if is_zcombo(title):
                flag = "ZCOMBO (price shown)"
        elif slug in ("nic_i350t2", "nic_i350t4", "nic_i226"):
            if total < 60:
                flag = "NIC <$60"
        elif slug in ("catgenie", "catgenie_unit"):
            if is_catgenie_unit(title):
                flag = "CATGENIE unit/head"
        elif slug.startswith("monsieur"):
            m = re.search(r"lot\s*(?:of\s*)?(\d+)", title, re.I)
            n = int(m.group(1)) if m else None
            if n and total / n < 2:
                flag = f"MONSIEUR ${total/n:.2f}/book x{n}"
            elif not n:
                print(f"  [unjudged, no lot count] ${total:.2f} {title[:90]}")
                continue
        elif slug == "dji_micmini":
            if total < 79 and is_dji_mic_mini(title):
                flag = "DJI MIC MINI <$79"
        if flag:
            print(f"  FLAG {flag}: ${it['price']:.2f}+${it['shipping']:.2f}=${total:.2f} "
                  f"[{it['seller']}] {title[:100]} | {it.get('url','')}")
        else:
            print(f"  no: ${total:.2f} [{it['seller']}] {title[:90]}")
print("DONE")
