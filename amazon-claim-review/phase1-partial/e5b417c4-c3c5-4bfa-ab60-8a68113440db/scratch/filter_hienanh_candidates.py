import csv
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path
import sys
sys.path.append("/home/aylons/.gemini/antigravity-cli/brain/e5b417c4-c3c5-4bfa-ab60-8a68113440db/scratch")
from inspect_gustavo_candidates import load_csv, parse_dec, can_match_oh_subset, c_T1, c_T2, c_T3, c_T4, cols_RDA, cols_RDB

oh = load_csv("hienanh", "order-history")
rd = load_csv("hienanh", "refund-details")
rs = load_csv("hienanh", "returns-status")
oh_by_oid = defaultdict(list)
for r in oh: oh_by_oid[r["Order ID"]].append(r)
rd_by_oid = defaultdict(list)
for r in rd: rd_by_oid[r["Order ID"]].append(r)
rs_by_oid = defaultdict(list)
for r in rs: rs_by_oid[r["Order ID"]].append(r)

clean_subset = 0
candidates = []

for oid in sorted(rs_by_oid.keys()):
    oh_rows = oh_by_oid.get(oid, [])
    if not oh_rows:
        continue
    d0 = min(r["Order Date"] for r in oh_rows)[:10]
    if not ("2017-09-05" <= d0 <= "2026-02-12"):
        continue

    rs_rows = rs_by_oid[oid]
    rd_rows = rd_by_oid.get(oid, [])
    t1 = sorted({tuple(r[c] for c in c_T1) for r in rs_rows}, key=lambda x: x[1])
    t2 = sorted({tuple(r[c] for c in c_T2) for r in rs_rows}, key=lambda x: x[1])
    t3 = sorted({tuple(r[c] for c in c_T3) for r in rs_rows}, key=lambda x: x[2])
    t4 = sorted({tuple(r[c] for c in c_T4) for r in rs_rows})
    rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_rows}, key=lambda x: x[0])
    rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_rows}, key=lambda x: x[0])

    # Contract-deduped T1: group by (Contract ID, Return Amount) so same Contract ID with multiple reasons doesn't double count
    t1_cid_amt = {(x[0], parse_dec(x[2])) for x in t1 if parse_dec(x[2]) is not None}
    dedup_t1_sum = sum((a for _, a in t1_cid_amt), Decimal("0.00"))
    rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))
    oh_sum = sum((parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None), Decimal("0.00"))

    has_charge = any(x[0] != "Not Applicable" for x in t4)
    has_bad_rec = any(x[3] not in ("Closed", "Not Applicable") for x in t3)
    has_no_refund_t1 = any(x[2] == "No Refund" for x in t1)
    has_non_refund_res = any(x[5] != "Refund" for x in t1)
    has_2025_adj = any(a[0].startswith("2025-05-") and a[3] == "Account adjustment" for a in rda)
    has_non_final_rd = any(b[5] != "Completed" for b in rdb) or any(a[2] != "Final" or a[4] != "Completed" for a in rda)

    #1) Entire order refunded 100%, no charge, no 2025 adj
    if not has_charge and not has_2025_adj and oh_sum > 0 and rdb_sum == oh_sum:
        clean_subset += 1
        continue

    #2) Subset of order returned & refunded 100%, no 'No Refund' contract, no charge, no bad rec, no non-refund res, no 2025 adj, each contract amount matches exact subset of OH items, and dedup_t1_sum == rdb_sum
    all_cid_match = all(can_match_oh_subset(a, oh_rows) for _, a in t1_cid_amt) and can_match_oh_subset(rdb_sum, oh_rows)
    if (not has_charge and not has_bad_rec and not has_no_refund_t1 and not has_non_refund_res
        and not has_2025_adj and not has_non_final_rd and dedup_t1_sum == rdb_sum and rdb_sum > 0 and all_cid_match):
        clean_subset += 1
        continue

    candidates.append((oid, oh_rows, t1, t2, t3, t4, rda, rdb, oh_sum, dedup_t1_sum, rdb_sum))

print(f"HIEN ANH IN-PERIOD: Clean full-refunded (full or exact item subset)={clean_subset}, Remaining candidates={len(candidates)}")
for idx, (oid, oh_rows, t1, t2, t3, t4, rda, rdb, oh_sum, dedup_t1_sum, rdb_sum) in enumerate(candidates, 1):
    print("-" * 105)
    print(f"[{idx}] ORDER {oid} | OH_sum={oh_sum} | dedup_T1_sum={dedup_t1_sum} | RDB_sum={rdb_sum}")
    for r in oh_rows:
        print(f"  [OH] Date={r['Order Date']} | Web={r['Website']} | Status={r['Order Status']}/{r['Shipment Status']} | Ship={r['Ship Date']} | Qty={r['Original Quantity']} | Unit={r['Unit Price']}+{r['Unit Price Tax']} | Disc={r['Total Discounts']} | ShipChg={r['Shipping Charge']} | Total={r['Total Amount']} | Pay={r['Payment Method Type']} | Bill={r['Billing Address'][:26]} | Addr={r['Shipping Address'][:32]} | ASIN={r['ASIN']} | Name={r['Product Name'][:50]}")
    for x in t1:
        print(f"  [T1-Contract] CID={x[0]} | DateRet={x[1]} | RetAmt={x[2]} {x[3]} | Reason={x[4]} | Res={x[5]} | Repl={x[6]}")
    for x in t2:
        print(f"  [T2-RMA]      RMA={x[0]} | Created={x[1]} | Track={x[2]} | Pkg={x[3]} | ShipOpt={x[4]}")
    for x in t3:
        print(f"  [T3-Receiv]   CUID={x[0]} | Reason={x[1]} | Init={x[2]} | State={x[3]} | RecTrack={x[4]}")
    for x in t4:
        if x != ("Not Applicable", "Not Applicable", "Not Applicable", "Not Applicable", "Not Applicable"):
            print(f"  [T4-Charge]   ChargeStatus={x[0]} | ContractCreated={x[1]} | GC={x[2]} | Svc={x[3]} | RetroRes={x[4]}")
    for x in rda:
        print(f"  [RD-A-Rev]    Created={x[0]} | Qty={x[1]} | State={x[2]} | Reason={x[3]} | Status={x[4]} | Web={x[5]}")
    for x in rdb:
        print(f"  [RD-B-Pay]    RefundDate={x[0]} | Amt={x[1]} {x[2]} | DD={x[3]} | Type={x[4]} | PayStatus={x[5]}")
