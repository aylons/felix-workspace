import csv
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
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

def can_match_oh_subset(amt, oh_rows):
    # Expand multi-quantity OH rows into unit prices (Total Amount / qty) as well as full row Total Amount
    units = []
    for r in oh_rows:
        tot = parse_dec(r["Total Amount"])
        if tot is None or tot == 0:
            continue
        qty = int(r["Original Quantity"]) if r["Original Quantity"].isdigit() and int(r["Original Quantity"]) > 0 else 1
        if qty == 1:
            units.append(tot)
        else:
            # Add qty copies of unit share
            base = (tot / qty).quantize(Decimal("0.01"))
            for i in range(qty - 1):
                units.append(base)
            units.append(tot - base * (qty - 1))
    if len(units) > 18:
        # check single or pair or full sum
        if abs(amt - sum(units)) <= Decimal("0.03"):
            return True
        for u in units:
            if abs(amt - u) <= Decimal("0.02"):
                return True
        for a, b in combinations(units, 2):
            if abs(amt - (a + b)) <= Decimal("0.03"):
                return True
        return False
    for r_len in range(1, len(units) + 1):
        for comb in combinations(units, r_len):
            if abs(amt - sum(comb)) <= Decimal("0.03"):
                return True
    return False

def inspect_candidates(person):
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")

    oh_by_oid = defaultdict(list)
    for r in oh: oh_by_oid[r["Order ID"]].append(r)
    rd_by_oid = defaultdict(list)
    for r in rd: rd_by_oid[r["Order ID"]].append(r)
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    all_oids = sorted(set(rs_by_oid.keys()) | set(rd_by_oid.keys()))
    clean = 0
    shown = 0
    print("#" * 105)
    print(f"CANDIDATE & ANOMALOUS ORDERS FOR: {person.upper()}")
    print("#" * 105)

    for oid in all_oids:
        oh_rows = oh_by_oid.get(oid, [])
        rs_rows = rs_by_oid.get(oid, [])
        rd_rows = rd_by_oid.get(oid, [])
        if not rs_rows:
            continue

        t1 = sorted({tuple(r[c] for c in c_T1) for r in rs_rows}, key=lambda x: x[1])
        t2 = sorted({tuple(r[c] for c in c_T2) for r in rs_rows}, key=lambda x: x[1])
        t3 = sorted({tuple(r[c] for c in c_T3) for r in rs_rows}, key=lambda x: x[2])
        t4 = sorted({tuple(r[c] for c in c_T4) for r in rs_rows})

        rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_rows}, key=lambda x: x[0])
        rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_rows}, key=lambda x: x[0])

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

        # Check if fully clean:
        # No retrocharge, no Expired/Waiting/Cancelled receivable, no 'No Refund' in T1,
        # Res == 'Refund', no 2025 remediation, no non-final RD, t1_sum == rdb_sum > 0, and every T1 Return Amount matches exact OH item(s) without restocking deduction!
        if (not has_charge and not has_bad_rec and not has_no_refund_t1
            and not has_non_refund_res and not has_2025_adj and not has_non_final_rd
            and t1_sum == rdb_sum and t1_sum > 0 and not unmatched_amt and oh_rows):
            clean += 1
            continue

        shown += 1
        print("-" * 105)
        print(f"[{shown}] ORDER {oid} | OH_sum={oh_sum} | T1_sum={t1_sum} | RDB_sum={rdb_sum} | unmatched_amt={unmatched_amt}")
        for r in oh_rows:
            print(f"  [OH] Date={r['Order Date']} | Web={r['Website']} | Status={r['Order Status']}/{r['Shipment Status']} | Ship={r['Ship Date']} | Qty={r['Original Quantity']} | Unit={r['Unit Price']}+{r['Unit Price Tax']} | Disc={r['Total Discounts']} | ShipChg={r['Shipping Charge']} | Total={r['Total Amount']} | Pay={r['Payment Method Type']} | Addr={r['Shipping Address'][:45]} | ASIN={r['ASIN']} | Name={r['Product Name'][:68]}")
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

    print(f"\nSUMMARY {person.upper()}: Clean exact-full-refund orders={clean}, Candidate/Anomalous orders={shown}")

inspect_candidates("gustavo")
