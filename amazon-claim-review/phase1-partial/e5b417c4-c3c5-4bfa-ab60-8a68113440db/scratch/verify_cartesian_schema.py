import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

BASE = Path("/tmp/blind-review")

def load_csv(person, kind):
    p = BASE / f"dsar-{person}-{kind}.csv"
    with p.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

for person in ["gustavo", "hienanh"]:
    print("=" * 90)
    print(f"TESTING NORMALIZED FACTOR DECOMPOSITION: {person.upper()}")
    print("=" * 90)

    # 1. Test Order History price math
    oh = load_csv(person, "order-history")
    math_diffs = []
    for r in oh:
        if r["Original Quantity"] == "0" and r["Total Amount"] == "0":
            continue
        try:
            qty = Decimal(r["Original Quantity"])
            up = Decimal(r["Unit Price"])
            upt = Decimal(r["Unit Price Tax"])
            disc = Decimal(r["Total Discounts"].strip("'"))
            ship = Decimal(r["Shipping Charge"])
            tot = Decimal(r["Total Amount"])
            # Check formula: qty * (up + upt) + disc + ship == tot ? Or up*qty + upt*qty ...
            calc1 = qty * (up + upt) + disc + ship
            calc2 = (up + upt) + disc + ship
            if abs(calc1 - tot) > Decimal("0.02") and abs(calc2 - tot) > Decimal("0.02"):
                math_diffs.append((r["Order ID"], r["ASIN"], qty, up, upt, disc, ship, tot, calc1))
        except Exception as e:
            math_diffs.append((r["Order ID"], "ERR", str(e)))
    print(f"OH price formula check: {len(oh)} rows, {len(math_diffs)} non-trivial diffs")
    for d in math_diffs[:10]:
        print("  OH diff:", d)

    # 2. Test Refund Details Cartesian decomposition:
    # Hypothesis: RD = A x B per Order ID
    # Which columns belong to A (Reversal) vs B (Disbursement)?
    rd = load_csv(person, "refund-details")
    rd_by_oid = defaultdict(list)
    for r in rd:
        rd_by_oid[r["Order ID"]].append(r)

    cols_A = ("Creation Date", "Quantity", "Reversal Amount State", "Reversal Reason", "Reversal Status", "Website")
    cols_B = ("Refund Date", "Refund Amount", "Currency", "Direct Debit Refund Amount", "Disbursement Type", "Payment Status")

    non_cartesian_rd = []
    size_mismatch_rd = []
    for oid, rows in rd_by_oid.items():
        setA = {tuple(r[c] for c in cols_A) for r in rows}
        setB = {tuple(r[c] for c in cols_B) for r in rows}
        full = {(tuple(r[c] for c in cols_A), tuple(r[c] for c in cols_B)) for r in rows}
        if len(full) != len(rows) or len(setA) * len(setB) != len(rows):
            non_cartesian_rd.append((oid, len(rows), len(full), len(setA), len(setB)))
        if len(setA) != len(setB):
            size_mismatch_rd.append((oid, len(rows), len(setA), len(setB), setA, setB))
    print(f"RD Cartesian check: {len(rd_by_oid)} orders, non_cartesian={len(non_cartesian_rd)}, |A|!=|B|={len(size_mismatch_rd)}")
    for x in non_cartesian_rd[:10]:
        print("  Non-cartesian RD:", x)
    for x in size_mismatch_rd[:10]:
        print("  |A|!=|B| RD:", x[:4])
        for a in sorted(x[4]): print("    A:", a)
        for b in sorted(x[5]): print("    B:", b)

    # 3. Test Returns Status Cartesian decomposition:
    rs = load_csv(person, "returns-status")
    rs_by_oid = defaultdict(list)
    for r in rs:
        rs_by_oid[r["Order ID"]].append(r)

    # Let's check candidate subtables in RS:
    # T1 (Return Contract / Unit Return): Contract ID, Date of Return, Return Amount, Return Amount Currency, Return Reason, Return Resolution, Replacement Order
    # T2 (RMA / Shipment): Return Authorization ID, Return Creation Date, Carrier Tracking ID, Carrier Package ID, Return Ship Option
    # T3 (Return Receivable): Contract Unit ID, Return Receivable Creation Reason, Return Receivable Initiation Date, Return Receivable State, Return Receivable Tracking ID
    # T4 (Retrocharge / Charge): Charge Status, Contract Creation Date, Gift Card, Payment Method Service Type, Retrocharge Resolution
    c_T1 = ("Contract ID", "Date of Return", "Return Amount", "Return Amount Currency", "Return Reason", "Return Resolution", "Replacement Order")
    c_T2 = ("Return Authorization ID", "Return Creation Date", "Carrier Tracking ID", "Carrier Package ID", "Return Ship Option")
    c_T3 = ("Contract Unit ID", "Return Receivable Creation Reason", "Return Receivable Initiation Date", "Return Receivable State", "Return Receivable Tracking ID")
    c_T4 = ("Charge Status", "Contract Creation Date", "Gift Card", "Payment Method Service Type", "Retrocharge Resolution")

    non_cart_rs = []
    for oid, rows in rs_by_oid.items():
        s1 = {tuple(r[c] for c in c_T1) for r in rows}
        s2 = {tuple(r[c] for c in c_T2) for r in rows}
        s3 = {tuple(r[c] for c in c_T3) for r in rows}
        s4 = {tuple(r[c] for c in c_T4) for r in rows}
        prod = len(s1) * len(s2) * len(s3) * len(s4)
        if prod != len(rows):
            non_cart_rs.append((oid, len(rows), len(s1), len(s2), len(s3), len(s4), prod))
    print(f"RS 4-way Cartesian check: {len(rs_by_oid)} orders, non_cartesian={len(non_cart_rs)}")
    for x in non_cart_rs[:15]:
        print("  Non-cartesian RS:", x)
        oid = x[0]
        for r in rs_by_oid[oid][:10]:
            print("   ", {k: r[k] for k in ["Contract ID", "Date of Return", "Return Amount", "Return Reason", "Return Authorization ID", "Carrier Tracking ID", "Contract Unit ID", "Return Receivable State", "Charge Status", "Contract Creation Date", "Gift Card"]})
