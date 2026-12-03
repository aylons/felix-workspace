import csv
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/tmp/blind-review")

def load_csv(person, kind):
    p = BASE / f"dsar-{person}-{kind}.csv"
    with p.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

for person in ["gustavo", "hienanh"]:
    print("=" * 90)
    print(f"DUPLICATION & STRUCTURE ANALYSIS: {person.upper()}")
    print("=" * 90)
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")

    # 1. Check exact duplicate rows vs Order ID multiplicity in Order History
    oh_tuples = [tuple(sorted(r.items())) for r in oh]
    print(f"Order History: {len(oh)} rows, {len(set(oh_tuples))} unique full rows")
    if len(oh) != len(set(oh_tuples)):
        for t, c in Counter(oh_tuples).items():
            if c > 1:
                d = dict(t)
                print(f"  Exact dup OH ({c}x): Order={d['Order ID']} ASIN={d['ASIN']} Qty={d['Original Quantity']} Amt={d['Total Amount']} Ship={d['Ship Date']}")
    # Check same (Order ID, ASIN) with multiple rows in OH
    by_oa = defaultdict(list)
    for r in oh:
        by_oa[(r["Order ID"], r["ASIN"])].append(r)
    multi_oa = {k: v for k, v in by_oa.items() if len(v) > 1}
    print(f"Order History (Order ID, ASIN) with >1 row: {len(multi_oa)}")
    for k, v in list(multi_oa.items())[:8]:
        print(f"  {k}: {len(v)} rows -> Statuses={[x['Order Status'] for x in v]}, Qtys={[x['Original Quantity'] for x in v]}, Totals={[x['Total Amount'] for x in v]}, ShipDates={[x['Ship Date'] for x in v]}")

    # 2. Refund Details duplication structure
    rd_tuples = [tuple(sorted(r.items())) for r in rd]
    print(f"\nRefund Details: {len(rd)} rows, {len(set(rd_tuples))} unique full rows")
    rd_by_oid = defaultdict(list)
    for r in rd:
        rd_by_oid[r["Order ID"]].append(r)
    for oid, rows in sorted(rd_by_oid.items(), key=lambda x: -len(x[1]))[:6]:
        print(f"  RD Order {oid}: {len(rows)} rows")
        for r in rows[:12]:
            print(f"    Create={r['Creation Date']} | RefundDate={r['Refund Date']} | Amt={r['Refund Amount']} | Qty={r['Quantity']} | Reason={r['Reversal Reason']} | PayStat={r['Payment Status']} | RevStat={r['Reversal Status']} | State={r['Reversal Amount State']} | Type={r['Disbursement Type']}")

    # Print all non-standard RD rows
    print("\n  Non-standard RD rows (Payment Status != Completed OR Reversal Status != Completed OR Reversal Amount State != Final OR Disbursement Type != Refund):")
    for r in rd:
        if (r["Payment Status"] != "Completed" or r["Reversal Status"] != "Completed"
            or r["Reversal Amount State"] != "Final" or r["Disbursement Type"] != "Refund"):
            print(f"    {r}")

    # 3. Returns Status duplication structure
    rs_tuples = [tuple(sorted(r.items())) for r in rs]
    print(f"\nReturns Status: {len(rs)} rows, {len(set(rs_tuples))} unique full rows")
    rs_by_oid = defaultdict(list)
    for r in rs:
        rs_by_oid[r["Order ID"]].append(r)
    for oid, rows in sorted(rs_by_oid.items(), key=lambda x: -len(x[1]))[:5]:
        print(f"  RS Order {oid}: {len(rows)} rows")
        # Check distinct values per column within this order
        varying = {}
        for col in rows[0].keys():
            s = sorted(set(x[col] for x in rows))
            if len(s) > 1:
                varying[col] = s
        print(f"    Varying columns ({len(varying)}): {varying}")
        for r in rows[:8]:
            print(f"    CID={r['Contract ID'][:8]} | CUID={r['Contract Unit ID'][-12:]} | RMA={r['Return Authorization ID']} | DateRet={r['Date of Return']} | RetCreate={r['Return Creation Date']} | Amt={r['Return Amount']} | Reason={r['Return Reason']} | Track={r['Carrier Tracking ID']} | Charge={r['Charge Status']} | RecState={r['Return Receivable State']} | RecID={r['Return Receivable Tracking ID']}")

# Cross-account check
g_oh = {r["Order ID"] for r in load_csv("gustavo", "order-history")}
h_oh = {r["Order ID"] for r in load_csv("hienanh", "order-history")}
g_rs = {r["Order ID"] for r in load_csv("gustavo", "returns-status")}
h_rs = {r["Order ID"] for r in load_csv("hienanh", "returns-status")}
g_rd = {r["Order ID"] for r in load_csv("gustavo", "refund-details")}
h_rd = {r["Order ID"] for r in load_csv("hienanh", "refund-details")}
print("\n" + "=" * 90)
print("CROSS-ACCOUNT OVERLAP CHECK")
print("Shared Order IDs across OH/RS/RD:", (g_oh | g_rs | g_rd) & (h_oh | h_rs | h_rd))
g_trk = {r["Carrier Tracking ID"] for r in load_csv("gustavo", "returns-status") if r["Carrier Tracking ID"] not in ("Not Applicable", "Not Available")}
h_trk = {r["Carrier Tracking ID"] for r in load_csv("hienanh", "returns-status") if r["Carrier Tracking ID"] not in ("Not Applicable", "Not Available")}
print("Shared Return Carrier Tracking IDs:", g_trk & h_trk)
