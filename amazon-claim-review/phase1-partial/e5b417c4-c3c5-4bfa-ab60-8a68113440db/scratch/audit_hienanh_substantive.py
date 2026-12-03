import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

BASE = Path("/tmp/blind-review")

def load_csv(person, kind):
    p = BASE / f"dsar-{person}-{kind}.csv"
    with p.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def parse_dec(s):
    if not s or s in ("No Refund", "Not Applicable", "Not Available"):
        return None
    s = s.strip().strip("'").replace(",", "")
    return Decimal(s).quantize(Decimal("0.01"))

c_T1 = ("Contract ID", "Date of Return", "Return Amount", "Return Amount Currency", "Return Reason", "Return Resolution", "Replacement Order")
c_T2 = ("Return Authorization ID", "Return Creation Date", "Carrier Tracking ID", "Carrier Package ID", "Return Ship Option")
c_T3 = ("Contract Unit ID", "Return Receivable Creation Reason", "Return Receivable Initiation Date", "Return Receivable State", "Return Receivable Tracking ID")
c_T4 = ("Charge Status", "Contract Creation Date", "Gift Card", "Payment Method Service Type", "Retrocharge Resolution")

cols_RDA = ("Creation Date", "Quantity", "Reversal Amount State", "Reversal Reason", "Reversal Status", "Website")
cols_RDB = ("Refund Date", "Refund Amount", "Currency", "Direct Debit Refund Amount", "Disbursement Type", "Payment Status")

# Let's check for HIEN ANH (and GUSTAVO):
# Among the 143 in-period candidate orders of Hien Anh, separate out:
# Bucket 0: Multi-RMA on single-item order where OH_sum == RDB_sum and no ChargeSuccess (i.e. 1st RMA unused 'No Refund', 2nd RMA refunded 100% of the entire order!)
# Print EVERY order NOT in Bucket 0 in full! And also print a compact 1-line verification of every Bucket 0 order!

def audit_in_period(person):
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")
    oh_by_oid = defaultdict(list)
    for r in oh: oh_by_oid[r["Order ID"]].append(r)
    rd_by_oid = defaultdict(list)
    for r in rd: rd_by_oid[r["Order ID"]].append(r)
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    bucket0 = []
    substantive = []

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

        # Contract-level T1 amounts (since a single Contract ID with multiple reasons repeats the contract Return Amount)
        cid_amts = {}
        for x in t1:
            amt = parse_dec(x[2])
            if amt is not None:
                cid_amts.setdefault(x[0], set()).add(amt)
        # Note: if a single Contract ID has MULTIPLE DIFFERENT positive Return Amounts (like 3 items in one contract with different prices), sum them!
        # Wait: if a single Contract ID has 2 items with the SAME price, we shouldn't collapse unless we check RDB!
        raw_t1_sum = sum((parse_dec(x[2]) for x in t1 if parse_dec(x[2]) is not None), Decimal("0.00"))
        rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))
        oh_sum = sum((parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None), Decimal("0.00"))

        has_charge = any(x[0] != "Not Applicable" for x in t4)
        has_2025_adj = any(a[0].startswith("2025-05-") and a[3] == "Account adjustment" for a in rda)

        # Is the ENTIRE order 100% refunded (rdb_sum == oh_sum > 0) with NO retrocharge and NO 2025 remediation?
        if not has_charge and not has_2025_adj and oh_sum > 0 and rdb_sum == oh_sum:
            bucket0.append((oid, d0, oh_sum, rdb_sum))
            continue

        # Also skip already-verified clean_in_period orders where every contract was refunded in full without 'No Refund', no charge, no expired rec, no 2025 adj, raw_t1_sum == rdb_sum, and matches exact OH item subset
        has_bad_rec = any(x[3] not in ("Closed", "Not Applicable") for x in t3)
        has_no_refund_t1 = any(x[2] == "No Refund" for x in t1)
        has_non_refund_res = any(x[5] != "Refund" for x in t1)
        if not has_charge and not has_bad_rec and not has_no_refund_t1 and not has_non_refund_res and not has_2025_adj and raw_t1_sum == rdb_sum and rdb_sum > 0:
            # Check if each t1 amount matches an exact OH item Total Amount
            oh_tots = [parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"])]
            temp = list(oh_tots)
            all_exact = True
            for x in t1:
                a = parse_dec(x[2])
                if a in temp:
                    temp.remove(a)
                else:
                    all_exact = False
            if all_exact:
                continue

        substantive.append((oid, oh_rows, t1, t2, t3, t4, rda, rdb, oh_sum, raw_t1_sum, rdb_sum))

    print(f"=== {person.upper()}: Bucket0 (100% of entire order refunded, no retrocharge, no 2025 adj)={len(bucket0)}, Substantive to inspect={len(substantive)} ===")
    for idx, (oid, oh_rows, t1, t2, t3, t4, rda, rdb, oh_sum, raw_t1_sum, rdb_sum) in enumerate(substantive, 1):
        print("-" * 105)
        print(f"[{idx}] ORDER {oid} | OH_sum={oh_sum} | raw_T1_sum={raw_t1_sum} | RDB_sum={rdb_sum}")
        for r in oh_rows:
            print(f"  [OH] Date={r['Order Date']} | Web={r['Website']} | Status={r['Order Status']}/{r['Shipment Status']} | Ship={r['Ship Date']} | Qty={r['Original Quantity']} | Unit={r['Unit Price']}+{r['Unit Price Tax']} | Disc={r['Total Discounts']} | ShipChg={r['Shipping Charge']} | Total={r['Total Amount']} | Pay={r['Payment Method Type']} | Bill={r['Billing Address'][:28]} | Addr={r['Shipping Address'][:35]} | ASIN={r['ASIN']} | Name={r['Product Name'][:52]}")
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

audit_in_period("hienanh")
