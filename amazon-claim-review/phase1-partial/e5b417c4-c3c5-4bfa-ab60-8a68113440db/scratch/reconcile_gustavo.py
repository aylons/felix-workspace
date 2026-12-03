import csv
from collections import defaultdict
from decimal import Decimal
from datetime import datetime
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

def dump_account(person):
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")

    oh_by_oid = defaultdict(list)
    for r in oh: oh_by_oid[r["Order ID"]].append(r)
    rd_by_oid = defaultdict(list)
    for r in rd: rd_by_oid[r["Order ID"]].append(r)
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    # Also check if any OH rows have Order Status == Cancelled vs Closed, or Shipment Status != Shipped when in RS
    all_oids = sorted(set(rs_by_oid.keys()) | set(rd_by_oid.keys()))
    print(f"=== {person.upper()}: Examining all {len(all_oids)} orders in RS | RD ===")

    clean_full_refund = 0
    for oid in all_oids:
        oh_rows = oh_by_oid.get(oid, [])
        rs_rows = rs_by_oid.get(oid, [])
        rd_rows = rd_by_oid.get(oid, [])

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
        has_non_closed_rec = any(x[3] != "Closed" for x in t3)
        has_no_refund_t1 = any(x[2] == "No Refund" for x in t1)
        has_non_refund_res = any(x[5] != "Refund" for x in t1)
        has_2025_adj = any(a[0].startswith("2025-05-") and a[3] == "Account adjustment" for a in rda)

        # Is this a completely clean, un-retrocharged, closed-receivable return where t1_sum == rdb_sum and no 'No Refund'?
        # Wait: ALSO check if t1_sum < item price in OH (partial refund disguised in T1 Return Amount!)
        # Check if every t1 Return Amount matches an exact combination or unit price in OH!
        oh_item_totals = [parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None and parse_dec(r["Total Amount"]) > 0]
        unmatched_t1_amt = False
        for x in t1:
            amt = parse_dec(x[2])
            if amt is not None:
                # check if amt matches any single OH item total or unit proportion
                matched = False
                for r in oh_rows:
                    tot = parse_dec(r["Total Amount"])
                    qty = int(r["Original Quantity"]) if r["Original Quantity"].isdigit() else 1
                    if tot is not None:
                        if abs(amt - tot) <= Decimal("0.02"):
                            matched = True
                        elif qty > 1 and abs(amt * qty - tot) <= Decimal("0.05"):
                            matched = True
                        elif qty > 1:
                            for k in range(1, qty + 1):
                                if abs(amt - (tot * k / qty)) <= Decimal("0.05"):
                                    matched = True
                if not matched:
                    unmatched_t1_amt = True

        # Check RD-only orders (no RS rows) where rdb_sum < oh_sum or partial refund? Wait: let's inspect RD-only orders separately too!
        if not rs_rows:
            continue

        if (not has_charge and not has_non_closed_rec and not has_no_refund_t1
            and not has_non_refund_res and not has_2025_adj
            and t1_sum == rdb_sum and not unmatched_t1_amt):
            clean_full_refund += 1
            continue

        print("-" * 100)
        print(f"ORDER {oid} | OH_sum={oh_sum} | T1_sum={t1_sum} | RDB_sum={rdb_sum} | unmatched_t1={unmatched_t1_amt}")
        for r in oh_rows:
            print(f"  [OH] Date={r['Order Date']} | Web={r['Website']} | Status={r['Order Status']}/{r['Shipment Status']} | Ship={r['Ship Date']} | Qty={r['Original Quantity']} | Unit={r['Unit Price']}+{r['Unit Price Tax']} | Disc={r['Total Discounts']} | ShipChg={r['Shipping Charge']} | Total={r['Total Amount']} | Pay={r['Payment Method Type']} | Addr={r['Shipping Address'][:45]} | ASIN={r['ASIN']} | Name={r['Product Name'][:70]}")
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

    print(f"\nClean full-refunded returned orders skipped: {clean_full_refund}")

    # Also print all RD-only orders (orders in RD but NOT in RS)
    rd_only = [oid for oid in all_oids if not rs_by_oid.get(oid)]
    print(f"\n=== {person.upper()}: Orders in RD but NOT in RS ({len(rd_only)}) ===")
    for oid in rd_only:
        oh_rows = oh_by_oid.get(oid, [])
        rd_rows = rd_by_oid.get(oid, [])
        rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_rows}, key=lambda x: x[0])
        rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_rows}, key=lambda x: x[0])
        oh_sum = sum((parse_dec(r["Total Amount"]) for r in oh_rows if parse_dec(r["Total Amount"]) is not None), Decimal("0.00"))
        rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))
        print(f"  RD-ONLY {oid}: Date={oh_rows[0]['Order Date'][:10] if oh_rows else 'N/A'} | Web={oh_rows[0]['Website'] if oh_rows else 'N/A'} | OH_sum={oh_sum} | RDB_sum={rdb_sum} | Reasons={[x[3] for x in rda]} | Amts={[x[1] for x in rdb]}")

dump_account("gustavo")
