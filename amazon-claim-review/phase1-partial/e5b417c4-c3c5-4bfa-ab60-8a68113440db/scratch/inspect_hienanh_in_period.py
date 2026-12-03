import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path
import sys
sys.path.append("/home/aylons/.gemini/antigravity-cli/brain/e5b417c4-c3c5-4bfa-ab60-8a68113440db/scratch")
from inspect_gustavo_candidates import load_csv, parse_dec, can_match_oh_subset, c_T1, c_T2, c_T3, c_T4, cols_RDA, cols_RDB

# Check boundary & website exclusions for BOTH accounts, then dump ALL in-period anomalous orders for Hien Anh
for person in ["gustavo", "hienanh"]:
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")
    oh_by_oid = defaultdict(list)
    for r in oh: oh_by_oid[r["Order ID"]].append(r)
    rd_by_oid = defaultdict(list)
    for r in rd: rd_by_oid[r["Order ID"]].append(r)
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    print(f"=== {person.upper()} BOUNDARY & WEBSITE CHECK ON RETURNED/REFUNDED ORDERS ===")
    for oid in sorted(set(rs_by_oid.keys()) | set(rd_by_oid.keys())):
        oh_rows = oh_by_oid.get(oid, [])
        if not oh_rows:
            print(f"  MISSING OH: {oid} | RS_dates={[r['Date of Return'] for r in rs_by_oid[oid][:2]]}")
            continue
        odates = sorted({r["Order Date"] for r in oh_rows})
        webs = sorted({r["Website"] for r in oh_rows})
        addrs = sorted({r["Shipping Address"][-20:] for r in oh_rows})
        d0 = odates[0][:10]
        # Check boundary proximity: 2017-08-01..2017-10-01 or 2026-01-25..2026-03-15 or non-Amazon.com or non-US
        if ("2017-08-01" <= d0 <= "2017-10-01") or ("2026-01-25" <= d0 <= "2026-03-15") or webs != ["Amazon.com"] or any("United States" not in r["Shipping Address"] and "Not Available" not in r["Shipping Address"] for r in oh_rows):
            print(f"  BOUNDARY/WEB/COUNTRY {oid}: OrderDate={odates[0]} | Web={webs} | AddrEnd={addrs} | InRS={oid in rs_by_oid} | InRD={oid in rd_by_oid}")

print("\n" + "#" * 105)
print("HIEN ANH: ALL IN-PERIOD (2017-09-05 to 2026-02-12) CANDIDATE & ANOMALOUS RETURN ORDERS")
print("#" * 105)

oh = load_csv("hienanh", "order-history")
rd = load_csv("hienanh", "refund-details")
rs = load_csv("hienanh", "returns-status")
oh_by_oid = defaultdict(list)
for r in oh: oh_by_oid[r["Order ID"]].append(r)
rd_by_oid = defaultdict(list)
for r in rd: rd_by_oid[r["Order ID"]].append(r)
rs_by_oid = defaultdict(list)
for r in rs: rs_by_oid[r["Order ID"]].append(r)

pre_period = 0
post_period = 0
clean_in_period = 0
shown = 0

for oid in sorted(rs_by_oid.keys()):
    oh_rows = oh_by_oid.get(oid, [])
    rs_rows = rs_by_oid[oid]
    rd_rows = rd_by_oid.get(oid, [])

    if oh_rows:
        d0 = min(r["Order Date"] for r in oh_rows)[:10]
        if d0 < "2017-09-05":
            pre_period += 1
            continue
        if d0 > "2026-02-12":
            post_period += 1
            continue
    else:
        # 105-1674075-5912214 had return date 2016-10-06
        pre_period += 1
        continue

    t1 = sorted({tuple(r[c] for c in c_T1) for r in rs_rows}, key=lambda x: x[1])
    t2 = sorted({tuple(r[c] for c in c_T2) for r in rs_rows}, key=lambda x: x[1])
    t3 = sorted({tuple(r[c] for c in c_T3) for r in rs_rows}, key=lambda x: x[2])
    t4 = sorted({tuple(r[c] for c in c_T4) for r in rs_rows})
    rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_rows}, key=lambda x: x[0])
    rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_rows}, key=lambda x: x[0])

    # Deduplicate T1 sum by Contract ID if same Contract ID has same Return Amount repeated across reasons!
    # Wait: let's check BOTH raw t1_sum and contract-deduped sum!
    t1_sum = sum((parse_dec(x[2]) for x in t1 if parse_dec(x[2]) is not None), Decimal("0.00"))
    rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))
    oh_sum = sum((parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None), Decimal("0.00"))

    has_charge = any(x[0] != "Not Applicable" for x in t4)
    has_bad_rec = any(x[3] not in ("Closed", "Not Applicable") for x in t3)
    has_no_refund_t1 = any(x[2] == "No Refund" for x in t1)
    has_non_refund_res = any(x[5] != "Refund" for x in t1)
    has_2025_adj = any(a[0].startswith("2025-05-") and a[3] == "Account adjustment" for a in rda)
    has_non_final_rd = any(b[5] != "Completed" for b in rdb) or any(a[2] != "Final" or a[4] != "Completed" for a in rda)

    unmatched_amt = False
    for x in t1:
        amt = parse_dec(x[2])
        if amt is not None and not can_match_oh_subset(amt, oh_rows):
            unmatched_amt = True

    if (not has_charge and not has_bad_rec and not has_no_refund_t1
        and not has_non_refund_res and not has_2025_adj and not has_non_final_rd
        and t1_sum == rdb_sum and t1_sum > 0 and not unmatched_amt):
        clean_in_period += 1
        continue

    shown += 1
    print("-" * 105)
    print(f"[{shown}] ORDER {oid} | OH_sum={oh_sum} | T1_sum={t1_sum} | RDB_sum={rdb_sum} | unmatched_amt={unmatched_amt}")
    for r in oh_rows:
        print(f"  [OH] Date={r['Order Date']} | Web={r['Website']} | Status={r['Order Status']}/{r['Shipment Status']} | Ship={r['Ship Date']} | Qty={r['Original Quantity']} | Unit={r['Unit Price']}+{r['Unit Price Tax']} | Disc={r['Total Discounts']} | ShipChg={r['Shipping Charge']} | Total={r['Total Amount']} | Pay={r['Payment Method Type']} | Bill={r['Billing Address'][:30]} | Addr={r['Shipping Address'][:38]} | ASIN={r['ASIN']} | Name={r['Product Name'][:55]}")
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

print(f"\nHIEN ANH RS SUMMARY: pre_period={pre_period}, post_period={post_period}, clean_in_period={clean_in_period}, candidate_in_period={shown}")

# Also check RD-only orders in Hien Anh inside class period!
print("\n=== HIEN ANH: IN-PERIOD RD-ONLY ORDERS (IN RD BUT NOT IN RS) ===")
for oid in sorted(rd_by_oid.keys()):
    if oid in rs_by_oid:
        continue
    oh_rows = oh_by_oid.get(oid, [])
    if not oh_rows:
        continue
    d0 = min(r["Order Date"] for r in oh_rows)[:10]
    if not ("2017-09-05" <= d0 <= "2026-02-12"):
        continue
    rd_rows = rd_by_oid[oid]
    rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_rows}, key=lambda x: x[0])
    rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_rows}, key=lambda x: x[0])
    oh_sum = sum((parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None), Decimal("0.00"))
    rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))
    print(f"  RD-ONLY {oid}: Date={d0} | Web={oh_rows[0]['Website']} | OH_sum={oh_sum} | RDB_sum={rdb_sum} | Reasons={[x[3] for x in rda]} | Amts={[x[1] for x in rdb]}")
