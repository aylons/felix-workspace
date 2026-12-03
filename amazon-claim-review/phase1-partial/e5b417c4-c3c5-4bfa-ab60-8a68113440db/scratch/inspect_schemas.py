import csv
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path("/tmp/blind-review")

for person in ["gustavo", "hienanh"]:
    print("=" * 80)
    print(f"PERSON: {person.upper()}")
    print("=" * 80)
    for kind in ["order-history", "refund-details", "returns-status"]:
        p = BASE / f"dsar-{person}-{kind}.csv"
        with p.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            print(f"\n--- {p.name}: {len(rows)} rows ---")
            print("Columns:", reader.fieldnames)
            if rows:
                print("Sample row 0:", dict(rows[0]))
            # Print distinct values for categorical-looking columns
            for col in reader.fieldnames:
                vals = Counter(r[col] for r in rows)
                if len(vals) <= 25:
                    print(f"  Col [{col}] ({len(vals)} distinct): {dict(vals.most_common(25))}")
                else:
                    top5 = dict(vals.most_common(5))
                    print(f"  Col [{col}] ({len(vals)} distinct), top 5: {top5}")
