# DRAFT — Capital One offer-watcher spec amendment (for main agent to post)

Status: drafted 2026-10-14 ~15:35 CDT by research stage. NOT yet posted —
research-stage POST to the bridge outbox is policy-blocked
(`proactivity_read_only_preparation`, HTTP 403 on POST /v1/outbox).
Main agent: post via the bridge outbox when convenient.

## Posting instructions

- Route: `to: "system_developer"` (tooling/API builds per the bridge routing guide)
- Endpoint: `POST https://ssh.aylons.com/v1/outbox`
- Body fields: `{to, subject, body, priority}` — see payload below
- Auth: `Authorization: Bearer $TOKEN`, token ONLY at `~/.config/felix-bridge/token` (mode 600); never paste it into chat/logs
- Pattern: `TOKEN=$(cat ~/.config/felix-bridge/token); curl -sS -X POST https://ssh.aylons.com/v1/outbox -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' --data @payload.json; unset TOKEN`

## Payload

subject: `C1 offer-watcher spec amendment: payout-confirmation + account-correlation (from today's $25 failure)`

body:

```
Spec amendment for the queued Capital One Shopping offer-watcher build, grounded in a real failure today (2026-10-14).

What happened: the $25 Capital One Shopping reward for Gustavo's 2026-10-13 eBay purchase (SFF ProDesk, item 880013498952) never materialized. He suspects an account mismatch between the Capital One Shopping login that activated the offer and the eBay account used at checkout. Separately corrected today: the $25 pays out as a GIFT CARD, not a statement credit. Standing user rule adopted: never count a Capital One Shopping payout in deal math until it is confirmed in hand.

Add these three requirements to the offer-watcher spec:

1. Payout ledger with confirmation states. Every reward is tracked as PENDING until confirmed in hand (gift card received / credit posted). Any UI, nudge, or deal-math surface must present expected payouts as unconfirmed, never as earned. A reward that never confirms after the expected window gets flagged, not silently dropped.

2. Account correlation. When an offer is ingested, record (a) which Capital One Shopping account/login activated it and (b) which eBay account is expected at checkout (Gustavo checkouts run on his wife's zero-sales-tax eBay account; only his own login is in the vault). If (a) and (b) don't line up, flag payout-risk BEFORE purchase, not after.

3. Reward-form parsing. Parse from the offer terms whether the reward pays as gift card, statement credit, or cashback percentage — never assume from the headline. (Prior art: the "up to 45%" eBay cashback headline was eBay Live only; regular ebay.com earns 14.5%. Headlines lie; tier tables don't.)

This slots into the light no-logins version: it's all parseable from offer emails + Gustavo's known account mapping, no new credentials needed.
```
