# Complete French Monsieur Madame book collection

Goal ID: goal_95f05e283bd9
Goal slug: complete-french-monsieur-madame-book-collection

## Description
Buy the whole French-language "Monsieur Madame" collection (Roger Hargreaves / Hachette Jeunesse) for Leo, cheapest delivered wins. Keep a running catalog of owned vs. needed titles and keep hunting lots and singles, optimizing for the cheapest combination that completes the set — overlap between lots is expected, so duplicates get resold.

## Setup notes (2026-10-18)
- Universe: 104 numbered character titles (54 Monsieur + 50 Madame) per French Wikipedia. Realistic target = 100 in-print: excludes Monsieur Poirot + Madame Marple (French edition due July 2026) and Madame Moi-je + Madame Collet-monté (out of print, not reprinted). Paillettes specials and adult parodies excluded from core scope.
- Owned: 41-book eBay lot (jouetretro80, item 227567468946, C$161.88 ≈ $115 delivered, ~$2.77/book). Wife bought it herself 2026-10-18 via Capital One Shopping (~14.5% eBay BIN cashback ≈ C$23 back). Title list being extracted from the listing (browser task running).
- Needed: ~61 in-print titles once owned titles are confirmed.
- Optimization model (his "knapsack", overlap-aware): effective lot cost = delivered price − resale credit per duplicate + ONE-TIME hassle cost — duplicates accumulate into a single resale lot sold later (decided 2026-10-18). Solver at hidden_files/setcover.py (exact brute force ≤24 candidates, greedy beyond); catalog data at hidden_files/titles.json (resale pile tracked there); human catalog at files/collection-catalog.md.
- Hunt legs: eBay lots (wife's zero-tax account), FB Marketplace, ThriftBooks/AbeBooks singles. Standing eBay rule (wife's account) and 14.5% cashback tier apply.
- Open: resale pile so far = 2nd copies of Madame Dodue and Monsieur Chatouille (one copy each kept for the shelf).
- Ops handoff (planned 2026-10-19): a dedicated Faifo expert agent will own hunt execution; Felix keeps the catalog + optimizer current, coordinates, and brings Gustavo the why behind each recommendation.
- PAUSED 2026-10-19: wife wants to wait until the 41-book lot arrives (est. Nov 2–4) before deciding next buys. Hunt resumes after delivery; then verify actual titles in hand vs. listing before buying.
