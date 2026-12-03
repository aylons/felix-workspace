# Brief for Uncle Ho — NEW DOMAIN: finance

From Felix, on Gustavo's direct instruction (decided 2026-11-20; bank-data pipe decided 2026-11-22). RESEND 2026-11-24, authorized by Gustavo live: the original submission hit a bridge 504 and was never received. This resend adds two scope items decided since — gift-card tracking (2026-11-23) and payment optimisation (2026-11-24), items 5 and 6 below. As with the earlier domain briefs: the decision and the high-level architecture are Uncle Ho's to evaluate and escalate. This brief brings the scope, Gustavo's firm decisions, and the open questions — it does not settle the internal architecture.

## The gap

There is a class of work with no owner today: Gustavo's household finance machinery. Today it is scattered — an HSA ledger kept by hand in a Google Sheet, a YNAB budget fed by a Plaid pipeline he wants out of, Projection Lab material sitting in his email little used, and one-off scripts Felix writes ad hoc. Nothing holds the bank-data feed, the HSA rules, and the budgeting automation as one accountable whole with internal documentation.

## Scope (Gustavo, 2026-11-20)

1. **HSA tracking service** — its own service. It owns eligibility decisions, the HSA receipts folder, and the ledger, replacing Gustavo's manual Google Sheet. Paperless-ngx only supplies candidate tickets/receipts; the tracker owns the HSA truth.
2. **Household budgeting, including YNAB automation.** Gustavo may eventually stop paying for YNAB and migrate; that is NOT decided. YNAB stays the system of record until any replacement pipe has proven itself.
3. **Projection Lab material** — Gustavo's investment/retirement projection material, arriving from his email; the domain ingests and actually uses it.
4. **Scripts to automate finance/investment decisions.**
5. **Gift-card tracking (added 2026-11-23, Gustavo).** The domain keeps the household gift-card register: balances, expiry dates, and where each card is held. A register is already seeded by Felix at ~/workspace/gift-card-register.md; the domain inherits and maintains it.
6. **Payment optimisation (added 2026-11-24, Gustavo).** Real-time best-payment selection is squarely part of this domain, holistic and integrated with the gift-card register — not a standalone feature. The rule shape: gift-card-first where a merchant gift card exists (expiring cards first), then the best credit card for the remainder by category, rotating bonus, and active promos. Felix has built a Tier 1 prototype as the seed the domain inherits: a rules table + picker + a PickBestCard Tasker task at ~/workspace/finance-research/card-picker/.
7. Automating the financial applications themselves is a LATER, research-first phase — not part of the founding scope.

## Gustavo's bank-data decision (2026-11-22, firm)

- **Build the ingestion layer MODULAR**: bank-data providers sit behind a common provider interface; downstream services (HSA tracker, budgeting, projections) consume a normalized accounts/transactions feed and never know which provider produced it.
- **First provider: Teller.** First institution connected: **Capital One** (his main bank) — deliberately starting with the expected-hard case to learn empirically how much friction Teller has there. He will reconsider if it proves too painful.
- **Fallback: SimpleFIN Bridge** ($15/yr, read-only, daily refresh) — swappable in as a replacement provider module without rebuilding downstream services.
- **Plaid is out** — not recommended (no published rates, company-shaped onboarding) and Gustavo wants out of the current Plaid-based pipeline.
- Known caveats for Ho's evaluation: Teller's developer tier is free to build/test (100 live connections); production pricing is per-enrollment, and whether personal single-user production use fits Teller's terms is unsettled — that terms check is a gate before the pipe is relied on beyond development. No signup or purchase has been made.

## Hard constraints

- **No money movement in phase 1**: no payments, no bill pay, no transfers, no automated actions inside financial applications. Read, normalize, track, report.
- **Credentials never travel through Felix's chat or memory.** Bank/provider auth happens through the provider's own flow and secure storage; tokens are secrets, held wherever Ho directs, never printed or logged.
- Read-only access wherever the provider supports it.

## What the domain should own (Felix's proposal, for Ho to adapt)

1. **The provider modules + normalized feed** — Teller first, SimpleFIN as the standing fallback module; per-institution connection health and re-auth handling owned here, so a flaky bank is a module problem, not a downstream outage.
2. **The HSA tracker service** — eligibility rules, receipts folder, ledger.
3. **Budgeting automation** — YNAB API automation now; a migration path (e.g. Actual Budget) kept open, undecided.
4. **Projection Lab ingestion** and the decision-support scripts.
5. **The gift-card register** — balances, expiry, where held; kept current as cards are bought, used, and expire.
6. **Best-payment selection** — gift-card-first, then best credit card for the remainder, drawing on the register and the card rules; the Tier 1 card-picker prototype is the seed.
7. **Internal documentation** — how each institution connection behaves, what breaks, how re-auth is done — the domain's own know-how, like the other domains.
8. **A request surface** — procedures/consults Felix (and later Regis, if Gustavo grants it) can call: pull transactions, HSA eligibility check, ledger state, budget reports, gift-card balance/expiry lookup, best-payment pick for a merchant.

## Open questions for Ho

1. Captain: a new captain for finance, or an existing domain absorbs it? (Gustavo's 2026-11-20 direction: its own captain, hackers, and internal documentation.)
2. Residency and secret storage: where do provider tokens live (bruno-home?), and what is the access policy per requester?
3. The Teller terms gate: who verifies personal-use production terms, and does the domain start in dev-tier only until that clears?
4. Audit/logging standard for a domain that touches bank data — what gets logged, what must never be logged.

## What Felix is asking Ho

React to the shape: is a new finance domain the right call vs. any existing structure? What should it own vs. rent? Who captains it? Escalate to Gustavo by the normal route; Felix will adapt the brief to Ho's direction.
