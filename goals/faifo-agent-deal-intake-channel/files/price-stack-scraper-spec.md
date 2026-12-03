# SPEC: Price-stack scraper output contract (Temu coupon-deception defense)

Author: Felix, for Gustavo's engineering team. 2026-10-14.
Status: Spec for implementation. Scraper never decides; it only observes.

## 1. Problem

Temu renders prices with coupons silently applied. A bare scraped number is unreliable:

- **Case A (2026-10-14):** scout reported a 58mm Bluetooth printer at $1.02 delivered; direct verification showed $21.02 live. $21.02 − $20.00 = $1.02 exactly — the $1.02 was almost certainly the price with a $20-off coupon applied in the observing session, recorded as if it were the price.
- **Case B (2026-10-14):** a search card showed $8.45 "after $6.55 off applied" → $8.45 + $6.55 = $15.00 actual. The item page chain ($17.55 list → $15.00 after promos → Est. $8.45) was fully consistent.

## 2. Definitions

- **List price:** strikethrough reference. Never used for decisions.
- **Actual price:** unit price with zero coupons applied. The only number comparable across listings and across time. This is the scraper's anchor.
- **Displayed price:** whatever the page renders. May include silently-applied coupons. Never stored, sent, or compared without its adjustments attached.

## 3. Price-stack schema (one observation per listing)

Required fields, compact numeric IDs where the platform uses them:

- `listing_id`, `seller_id`, `variant_sku`
- `observed_at` (UTC), `observing_account`, `currency`
- `list_price`, `actual_price`, `displayed_price`
- `adjustments[]`: each `{kind: coupon|lightning|promo, label, amount, min_spend, scope: site|category|seller, expiry, applied_to_display: true|false}`
- `attribution_confidence`: `confirmed` | `inferred` | `unknown`
- `shipping`: `{fee, free_threshold, warehouse: local|cross_border}`
- `source`: `search_card` | `item_page`

## 4. Search-card shortcut (preferred path)

Temu search cards expose attribution directly ("after $X off applied").
Rule: `actual_price = displayed_price + applied_discount`, `attribution_confidence = confirmed`.
This decomposes the stack at search-page cost — no per-item page opens needed for pricing.

## 5. Attribution rules

- Card states the applied amount explicitly → `confirmed`.
- Displayed price far below the listing's recent baseline AND a matching-denomination coupon is visible in the coupon panel → `inferred` (record the inference basis in the observation).
- Otherwise → `unknown`. If the deviation also trips the wire below, quarantine instead of sending.

## 6. Tripwire (quarantine, not silent drop)

Quarantine any observation where `displayed_price` is more than 30% below the listing's trailing baseline (or below 50% of `actual_price` when actual is known) AND attribution is not `confirmed`.
Quarantined observations go to a review queue for a verification pass. They never enter the decision pipeline and never go to Faifo intake as price facts.

## 7. Save-and-send contract

- **Save:** full stack to the price DB / lake. Deterministic code only — no LLM judgment inside the scraper.
- **Send:** full stack through Faifo intake (existing tier classification unchanged). Never collapse to a single number in transit.
- **Consume (cart engineering side):** the MILP loop maintains the coupon ledger, simulates checkout totals per candidate cart from stacks, and optimizes. It works on simulated totals, never on scraped display prices.

## 8. Worked example (Case B, verified 2026-10-14)

Search card: `displayed_price=$8.45`, applied `$6.55` → `actual_price=$15.00`, `attribution_confidence=confirmed`, `source=search_card`.
Item-page cross-check: list `$17.55` → promos → `$15.00` → Est. `$8.45`. Consistent.
The comparable number — the only one the optimizer may use — is **$15.00**.
