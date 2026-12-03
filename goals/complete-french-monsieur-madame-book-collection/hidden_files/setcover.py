#!/usr/bin/env python3
"""Set-cover optimizer for the Monsieur Madame collection hunt.

Model (Gustavo's "full blown knapsack problem", refined for his overlap point):
  - Universe N = in-print titles not yet owned.
  - Each candidate lot L has a delivered price P_L and a title set T_L.
  - A selection S covers new titles C(S) = N ∩ (∪ T_L).
  - Duplicates bought: D(S) = Σ|T_L| − |C(S)|  (books already owned or
    repeated across lots in S).
  - Effective cost:  Σ P_L  −  resale_per_book × D(S)  +  HASSLE_ONCE (if D(S) > 0)

Duplicates accumulate into ONE resale lot sold later (Gustavo's call 2026-10-18),
so the hassle is a single fixed cost, not per lot. The resale credit stays
conservative; the optimizer still prefers clean coverage and only leans on
buy-and-resell when the math clearly wins. Tune RESALE_PER_BOOK / HASSLE_ONCE below.

Usage: python3 setcover.py   (reads titles.json, uses its "candidates")
"""
import json, os, itertools, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
RESALE_PER_BOOK = 2.50   # USD expected net per duplicate resold (conservative)
HASSLE_ONCE = 12.0       # USD one-time "effort tax" for listing the accumulated duplicate lot


def norm(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return " ".join(t.lower().replace("-", " ").replace("'", " ").split())


def load():
    with open(os.path.join(BASE, "titles.json")) as f:
        data = json.load(f)
    owned = set(data["owned"])
    needed = {u["norm"] for u in data["universe"]
              if u["status"] == "in_print" and u["norm"] not in owned}
    cands = []
    for c in data["candidates"]:
        cands.append({"name": c["name"], "price": float(c["price_usd"]),
                      "titles": {norm(t) for t in c["titles"]}})
    return needed, cands


def effective_cost(sel, needed):
    new_covered, total_books = set(), 0
    price = 0.0
    for c in sel:
        price += c["price"]
        new_covered |= (c["titles"] & needed)
        total_books += len(c["titles"])
    dupes_total = total_books - len(new_covered)
    hassle = HASSLE_ONCE if dupes_total > 0 else 0.0
    return price - RESALE_PER_BOOK * dupes_total + hassle, new_covered


def solve(needed, cands):
    n = len(cands)
    best, best_sel = float("inf"), None
    if n <= 24:  # exact brute force
        for r in range(1, n + 1):
            for combo in itertools.combinations(cands, r):
                cost, covered = effective_cost(combo, needed)
                if covered >= needed and cost < best:
                    best, best_sel = cost, combo
    else:  # greedy fallback
        uncovered, sel = set(needed), []
        pool = list(cands)
        while uncovered and pool:
            def gain(c):
                new = len((c["titles"] & uncovered))
                return (new / c["price"]) if new else -1
            c = max(pool, key=gain)
            if gain(c) <= 0:
                break
            sel.append(c)
            pool.remove(c)
            uncovered -= c["titles"]
        if not uncovered:
            best, best_sel = effective_cost(sel, needed)
            best_sel = sel
    return best, best_sel


def main():
    needed, cands = load()
    print(f"needed titles: {len(needed)}, candidate lots: {len(cands)}")
    if not cands:
        print("no candidates yet — add lots to titles.json['candidates']")
        return
    cost, sel = solve(needed, cands)
    if sel is None:
        print("no combination covers all needed titles")
        return
    print(f"\nbest effective cost: ${cost:.2f} "
          f"(resale ${RESALE_PER_BOOK}/book, one-time resale hassle ${HASSLE_ONCE})")
    for c in sel:
        fresh = len((c["titles"] & needed))
        print(f"  - {c['name']}: ${c['price']:.2f}, {fresh} new titles")


if __name__ == "__main__":
    main()
