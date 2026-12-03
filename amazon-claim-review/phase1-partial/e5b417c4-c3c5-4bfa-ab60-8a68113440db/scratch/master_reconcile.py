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

def parse_dt(s):
    if not s or s in ("Not Applicable", "Not Available"):
        return None
    s = s.split(" and ")[0].strip()
    if s.endswith("Z"):
        s = s[:-1]
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S"):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    return None

c_T1 = ("Contract ID", "Date of Return", "Return Amount", "Return Amount Currency", "Return Reason", "Return Resolution", "Replacement Order")
c_T2 = ("Return Authorization ID", "Return Creation Date", "Carrier Tracking ID", "Carrier Package ID", "Return Ship Option")
c_T3 = ("Contract Unit ID", "Return Receivable Creation Reason", "Return Receivable Initiation Date", "Return Receivable State", "Return Receivable Tracking ID")
c_T4 = ("Charge Status", "Contract Creation Date", "Gift Card", "Payment Method Service Type", "Retrocharge Resolution")
cols_RDA = ("Creation Date", "Quantity", "Reversal Amount State", "Reversal Reason", "Reversal Status", "Website")
cols_RDB = ("Refund Date", "Refund Amount", "Currency", "Direct Debit Refund Amount", "Disbursement Type", "Payment Status")

# 1. Check address & card timeline across both accounts
print("=== HOUSEHOLD TIMELINE CHECK ===")
for person in ["gustavo", "hienanh"]:
    oh = load_csv(person, "order-history")
    addr_span = defaultdict(lambda: ["9999", "0000", 0])
    for r in oh:
        d = r["Order Date"][:10]
        a = r["Shipping Address"][:42]
        addr_span[a][0] = min(addr_span[a][0], d)
        addr_span[a][1] = max(addr_span[a][1], d)
        addr_span[a][2] += 1
    print(f"\n{person.upper()} top shipping addresses by first date:")
    for a, (mn, mx, cnt) in sorted(addr_span.items(), key=lambda x: x[1][0]):
        if cnt >= 3 or "HALSTED" in a.upper() or "KENMORE" in a.upper() or "NAPERVILLE" in a.upper() or "LYTLE" in a.upper():
            print(f"  {mn} .. {mx} ({cnt:4d}x): {a}")

# 2. Full forensic dump of:
#    (A) ALL Retrocharges (ChargeSuccess) in both accounts (in-period and out-of-period noted)
#    (B) ALL Multi-order shared Contract IDs in both accounts
#    (C) ALL $0 replacement orders in Order History in both accounts
for person in ["gustavo", "hienanh"]:
    print("\n" + "=" * 105)
    print(f"DEEP FORENSIC AUDIT: {person.upper()}")
    print("=" * 105)
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")

    oh_by_oid = defaultdict(list)
    for r in oh: oh_by_oid[r["Order ID"]].append(r)
    rd_by_oid = defaultdict(list)
    for r in rd: rd_by_oid[r["Order ID"]].append(r)
    rs_by_oid = defaultdict(list)
    for r in rs: rs_by_oid[r["Order ID"]].append(r)

    # Shared Contract IDs across multiple Order IDs
    cid_to_oids = defaultdict(set)
    for r in rs:
        if r["Contract ID"] not in ("Not Applicable", "Not Available"):
            cid_to_oids[r["Contract ID"]].add(r["Order ID"])
    shared_cids = {cid: sorted(oids) for cid, oids in cid_to_oids.items() if len(oids) > 1}
    print(f"\n--- Shared Contract IDs across >1 Order ID ({len(shared_cids)}) ---")
    for cid, oids in sorted(shared_cids.items()):
        print(f"  CID {cid}: Orders={oids}")
        for oid in oids:
            t1 = sorted({tuple(r[c] for c in c_T1) for r in rs_by_oid[oid] if r["Contract ID"] == cid})
            t2 = sorted({tuple(r[c] for c in c_T2) for r in rs_by_oid[oid]})
            rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_by_oid.get(oid, [])})
            d0 = min(r["Order Date"] for r in oh_by_oid[oid])[:10] if oh_by_oid[oid] else "N/A"
            print(f"    Order {oid} ({d0}): T1={[(x[1], x[2], x[4]) for x in t1]} | T2={[(x[0], x[2], x[4]) for x in t2]} | RDB={[(x[0][:10], x[1]) for x in rdb]}")

    # $0 orders in Order History (potential replacements)
    print(f"\n--- $0.00 Shipped Orders in Order History (Replacements) ---")
    for oid, rows in sorted(oh_by_oid.items()):
        for r in rows:
            if r["Total Amount"] == "0" and r["Original Quantity"] != "0" and r["Order Status"] == "Closed":
                # Find matching ASIN in earlier paid orders
                asin = r["ASIN"]
                earlier = [x["Order ID"] + "(" + x["Order Date"][:10] + ",$" + x["Total Amount"] + ")" for x in oh if x["ASIN"] == asin and x["Order ID"] != oid and x["Order Date"] <= r["Order Date"]]
                print(f"  ReplOrder {oid} ({r['Order Date'][:19]}) ASIN={asin} Name={r['Product Name'][:45]} | InRS={oid in rs_by_oid} | EarlierSameASIN={earlier}")

    # ALL Retrocharges (ChargeSuccess)
    print(f"\n--- ALLChargeSuccess (Retrocharge) Orders ---")
    retro_idx = 0
    for oid in sorted(rs_by_oid.keys()):
        rs_rows = rs_by_oid[oid]
        t4 = sorted({tuple(r[c] for c in c_T4) for r in rs_rows if r["Charge Status"] != "Not Applicable"})
        if not t4:
            continue
        retro_idx += 1
        oh_rows = oh_by_oid.get(oid, [])
        d0 = min(r["Order Date"] for r in oh_rows)[:10] if oh_rows else "N/A"
        in_period = ("2017-09-05" <= d0 <= "2026-02-12")
        t1 = sorted({tuple(r[c] for c in c_T1) for r in rs_rows}, key=lambda x: x[1])
        t2 = sorted({tuple(r[c] for c in c_T2) for r in rs_rows}, key=lambda x: x[1])
        t3 = sorted({tuple(r[c] for c in c_T3) for r in rs_rows}, key=lambda x: x[2])
        rda = sorted({tuple(r[c] for c in cols_RDA) for r in rd_by_oid.get(oid, [])}, key=lambda x: x[0])
        rdb = sorted({tuple(r[c] for c in cols_RDB) for r in rd_by_oid.get(oid, [])}, key=lambda x: x[0])
        print(f"  [RETRO #{retro_idx}] Order={oid} | OrderDate={d0} | InPeriod={in_period}")
        for r in oh_rows:
            print(f"    OH: Qty={r['Original Quantity']} Total=${r['Total Amount']} ({r['Unit Price']}+{r['Unit Price Tax']} disc {r['Total Discounts']}) Pay={r['Payment Method Type']} Bill={r['Billing Address'][:25]} Addr={r['Shipping Address'][:28]} ASIN={r['ASIN']} {r['Product Name'][:45]}")
        for x in t1:
            print(f"    T1: CID={x[0]} DateRet={x[1]} RetAmt={x[2]} Reason={x[4]} Res={x[5]}")
        for x in t2:
            print(f"    T2: RMA={x[0]} Created={x[1]} Track={x[2]} Pkg={x[3]} Opt={x[4]}")
        for x in t3:
            print(f"    T3: CUID={x[0]} Reason={x[1]} Init={x[2]} State={x[3]} RecTrack={x[4]}")
        for x in t4:
            print(f"    T4: Charge={x[0]} ContractCreated={x[1]} GC={x[2]} Svc={x[3]} RetroRes={x[4]}")
        for x in rda:
            print(f"    RDA: Created={x[0]} Qty={x[1]} Reason={x[3]}")
        for x in rdb:
            print(f"    RDB: RefundDate={x[0]} Amt=${x[1]} Status={x[5]}")
