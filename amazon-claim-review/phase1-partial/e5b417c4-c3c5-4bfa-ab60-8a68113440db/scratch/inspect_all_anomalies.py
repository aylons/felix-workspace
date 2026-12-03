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
    s = s.strip().strip("'")
    try:
        return Decimal(s).quantize(Decimal("0.01"))
    except Exception:
        print("WEIRD DECIMAL:", repr(s))
        return None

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

for person in ["gustavo", "hienanh"]:
    print("#" * 100)
    print(f"FULL ACCOUNT RECONCILIATION OVERVIEW: {person.upper()}")
    print("#" * 100)
    oh = load_csv(person, "order-history")
    rd = load_csv(person, "refund-details")
    rs = load_csv(person, "returns-status")

    oh_by_oid = defaultdict(list)
    for r in oh:
        oh_by_oid[r["Order ID"]].append(r)

    rd_by_oid = defaultdict(list)
    for r in rd:
        rd_by_oid[r["Order ID"]].append(r)

    rs_by_oid = defaultdict(list)
    for r in rs:
        rs_by_oid[r["Order ID"]].append(r)

    all_oids = sorted(set(rs_by_oid.keys()) | set(rd_by_oid.keys()))
    print(f"Total distinct orders in OH={len(oh_by_oid)}, RS={len(rs_by_oid)}, RD={len(rd_by_oid)}, RS|RD={len(all_oids)}")

    # Check orders in RS or RD that are missing from OH!
    missing_oh = [oid for oid in all_oids if oid not in oh_by_oid]
    print(f"Orders in RS or RD missing from Order History: {len(missing_oh)} -> {missing_oh}")

    # Categorize every order in RS | RD
    interesting = []
    late_refunds = []
    remediation_2025 = []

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

        # Flags
        has_charge = any(x[0] != "Not Applicable" for x in t4)
        has_expired_rec = any(x[3] == "Expired" for x in t3)
        has_waiting_rec = any(x[3] == "Waiting" for x in t3)
        has_cancelled_rec = any(x[3] == "Cancelled" for x in t3)
        has_na_rec = any(x[3] == "Not Applicable" for x in t3)
        has_no_refund_t1 = any(x[2] == "No Refund" for x in t1)
        has_exchange = any(x[5] != "Refund" for x in t1)
        has_replacement_rec = any(x[1] not in ("AdvancedRefund", "Not Applicable") for x in t3)

        # Sum T1 expected return amounts (excluding 'No Refund')
        t1_sum = sum((parse_dec(x[2]) for x in t1 if parse_dec(x[2]) is not None), Decimal("0.00"))
        # Sum RDB completed refunds
        rdb_sum = sum((parse_dec(x[1]) for x in rdb if x[5] == "Completed" and parse_dec(x[1]) is not None), Decimal("0.00"))

        # Check 2025 refunds on pre-2025 orders
        order_dates = [parse_dt(r["Order Date"]) for r in oh_rows if parse_dt(r["Order Date"])]
        min_odate = min(order_dates) if order_dates else None
        for b in rdb:
            rdate = parse_dt(b[0])
            if rdate and min_odate:
                lag_days = (rdate - min_odate).days
                # Also check lag from earliest return date
                ret_dates = [parse_dt(x[1]) for x in t1 if parse_dt(x[1])]
                min_rdate = min(ret_dates) if ret_dates else None
                ret_lag = (rdate - min_rdate).days if min_rdate else None
                if rdate.year == 2025 and min_odate.year <= 2024 and (ret_lag is None or ret_lag > 60):
                    remediation_2025.append((oid, min_odate.strftime("%Y-%m-%d"), min_rdate.strftime("%Y-%m-%d") if min_rdate else "None", b[0], b[1], [a[3] for a in rda]))
                elif ret_lag is not None and ret_lag > 30:
                    late_refunds.append((oid, min_odate.strftime("%Y-%m-%d"), min_rdate.strftime("%Y-%m-%d"), b[0][:10], ret_lag, b[1]))

        # Flag any order where:
        # - has_charge or has_expired_rec or has_waiting_rec or has_cancelled_rec
        # - has_no_refund_t1
        # - rs_rows exist and rdb_sum < t1_sum (or rdb_sum == 0)
        # - rs_rows exist and t1_sum != rdb_sum
        if (has_charge or has_expired_rec or has_waiting_rec or has_cancelled_rec
            or has_no_refund_t1 or (rs_rows and rdb_sum != t1_sum) or oid in missing_oh):
            interesting.append({
                "oid": oid, "oh": oh_rows, "t1": t1, "t2": t2, "t3": t3, "t4": t4,
                "rda": rda, "rdb": rdb, "t1_sum": t1_sum, "rdb_sum": rdb_sum,
                "flags": [f for f, cond in [
                    ("RETROCHARGE", has_charge),
                    ("REC_EXPIRED", has_expired_rec),
                    ("REC_WAITING", has_waiting_rec),
                    ("REC_CANCELLED", has_cancelled_rec),
                    ("REC_NA", has_na_rec),
                    ("NO_REFUND_T1", has_no_refund_t1),
                    ("EXCHANGE", has_exchange),
                    ("REPL_REC", has_replacement_rec),
                    ("SUM_DIFF", rs_rows and rdb_sum != t1_sum),
                    ("MISSING_OH", oid in missing_oh),
                ] if cond]
            })

    print(f"2025 long-lag / remediation refunds: {len(remediation_2025)}")
    for x in remediation_2025:
        print("  REM2025:", x)
    print(f"Other >30-day return-to-refund lags: {len(late_refunds)}")
    for x in late_refunds[:25]:
        print("  LATE:", x)
    print(f"Interesting / anomalous orders count: {len(interesting)}")
    flag_counts = defaultdict(int)
    for it in interesting:
        flag_counts[tuple(it["flags"])] += 1
    for k, v in sorted(flag_counts.items(), key=lambda x: -x[1]):
        print(f"  Flag combo {k}: {v}")
