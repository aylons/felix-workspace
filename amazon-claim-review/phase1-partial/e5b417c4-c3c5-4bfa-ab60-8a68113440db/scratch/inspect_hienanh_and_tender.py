import csv
from collections import Counter, defaultdict
from pathlib import Path
import sys
sys.path.append("/home/aylons/.gemini/antigravity-cli/brain/e5b417c4-c3c5-4bfa-ab60-8a68113440db/scratch")
from inspect_gustavo_candidates import inspect_candidates, load_csv, c_T1, c_T2, c_T3, c_T4, cols_RDA, cols_RDB, parse_dec

# 1. Check Carrier Tracking ID & Carrier Package ID patterns by Return Ship Option across both accounts
print("=== TRACKING & PACKAGE ID FORENSICS ACROSS BOTH ACCOUNTS ===")
for person in ["gustavo", "hienanh"]:
    rs = load_csv(person, "returns-status")
    rd = load_csv(person, "refund-details")
    rd_oids = {r["Order ID"] for r in rd}
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    stats = Counter()
    for oid, rows in rs_by_oid.items():
        t2 = {tuple(r[c] for c in c_T2) for r in rows}
        has_rd = oid in rd_oids
        for rma, created, trk, pkg, opt in t2:
            if trk == "Not Applicable":
                trk_type = "NA"
            elif trk == rma:
                trk_type = "SAME_AS_RMA"
            elif trk.startswith("1Z"):
                trk_type = "UPS_1Z"
            elif trk.startswith("KOH"):
                trk_type = "KOHLS"
            elif trk.startswith("HR"):
                trk_type = "HR_CONSOL"
            else:
                trk_type = f"OTHER({trk[:4]})"
            pkg_type = "HAS_PKG" if pkg not in ("Not Available", "Not Applicable") else pkg
            stats[(person, opt, trk_type, pkg_type, has_rd)] += 1

    print(f"\n--- {person.upper()} T2 ShipOption x TrackType x PkgType x OrderHasRefund ---")
    for k, v in sorted(stats.items()):
        print(f"  {k}: {v}")

print("\n")
inspect_candidates("hienanh")
