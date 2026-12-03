# Faifo service spec (DRAFT) — GasBuddy services for the browser_automation domain

From: Felix (spec / ground truth). Owner-builder: Ada Lovelace, browser_automation captain.
Status: **DRAFT — not dispatched.** The main agent dispatches `browser_automation.consult` with this
spec after verifying the proof in `REPORT.md` (same folder). Ada owns build + live testing;
Felix verifies acceptance live, never simulated.

## What this is
A new set of Faifo services in Ada's domain, with GasBuddy as the use case: posted gas prices for
Gustavo's real drives (above all Argonne → Uptown on I-55, and near-home 60640). GasBuddy has no
official API and walls automated browsers; the proven route (2026-12-03, see REPORT.md) is a
normally-launched Firefox with a full profile on bruno-home, driven at human pace.

## Design principle #1 — WORK BY THE LOT (Gustavo, 2026-12-03)
Single-station lookup as the primary shape is **inefficient and is not the design**.
One browser session / one search fetch harvests a whole result set at once, so every procedure
returns **a lot**: many stations with prices, in one result.
- A single station's price is answered by **filtering a lot client-side**, never by fetching one
  page per station.
- A station detail page may be fetched only as a documented fallback (station/grade missing from
  the lot, or lot data too stale for the caller's stated need), and the result must then carry
  `detail_fetch_used: true` so the cost is visible.
- Lots may be cached briefly (suggested TTL 30–60 min) and re-filtered for follow-up questions;
  every answer carries the lot's `fetched_at`, so a cached answer can never pose as fresh.

## Procedures

### 1. `browser_automation.gasbuddy_search` — the primary procedure
Input:
- `area` — one of: ZIP (e.g. "60640"), city/neighbourhood, or a corridor/route description
  (e.g. {mode:"corridor", from:"Argonne, Lemont IL", to:"4935 N Kenmore Ave, Chicago IL",
  route_hint:"I-55 NB"}); corridor mode filters the lot to stations within the stated distance
  of the route / named exits.
- `radius_mi` (optional; sensible default per area type), `fuel` (default "regular";
  also midgrade / premium / diesel / e85 where reported),
- `max_results` (default 25), `exit_point` (configurable, see hard rules).

Output:
- `fetched_at` (absolute, with timezone), `exit_point_used`, `blocked: false`,
- `stations[]`, ranked by the requested fuel's price, each:
  {station_id (GasBuddy id), brand, name, address, city, state, zip,
   distance_mi / corridor position where known,
   prices: { regular|midgrade|premium|diesel|e85: {price, cash_only: bool,
             reported_by, reported_age, reported_at_estimate} | null },
   rating (optional)}
- `warnings[]` — e.g. geo-bleed filtered out, stale reports included, cash prices present.

### 2. `browser_automation.gasbuddy_station_price` — derived, NOT a page fetch
Input: a station identifier (GasBuddy id, or brand + address) + optional `max_age_min`.
Behaviour: obtain a lot covering that station (fresh fetch or within-TTL cache), filter it
client-side, return that station's entry in the same per-station shape as above, plus
`source_lot_fetched_at` and `detail_fetch_used: false`. Only if the station/grade is absent or
older than `max_age_min` may it fall back to the station detail page, returning
`detail_fetch_used: true`.

## Ground truth from the live proof (2026-12-03, ~17:25 CST — values will drift; shape won't)
- Speedway, 5800 S Harlem Ave, Summit, IL (GasBuddy station 7729): Regular $3.69, Midgrade $4.29,
  Premium $4.79, Diesel $5.19 — reporter "Krackers", 9 h old at fetch time.
- Shell, 4900 N Broadway St, Chicago, IL 60640 (station 19441): Regular $3.99 — reporter
  "jamerikquai", 2 h old; other grades "---" (no report → null).
- Chicago city search lot: cheapest ranks were Indiana CASH prices (Portage / De Motte, IN,
  $2.50–$2.53, flagged CASH) — proof that geo-filtering and the cash flag are load-bearing.
- Clean Firefox (human-browser.service, :114, full profile, no webdriver/marionette) rendered all
  of the above with **no Cloudflare check and no sign-in**. The text-fetch route returned the same
  station page with prices stripped — do not build on it.

## Hard rules
1. **Posted pump prices only.** No Pay with GasBuddy card/deal discount is ever assumed or applied
   (Gustavo's card was deactivated Jan 2025; he is not currently a user). Prices flagged CASH on
   the page are returned with `cash_only: true` and never silently mixed into a credit-price ranking.
2. **Human pace, by the lot.** One search/fetch at a time, per request; no bulk crawl, no
   systematic harvesting beyond the lots actually requested, no parallel station-page sweeps.
3. **Clean browser only.** Normally-launched Firefox, full profile, no webdriver flag, no
   marionette — the escalation-proven route. A webdriver/headless failure is a fingerprint
   artifact, not evidence the site is down.
4. **Configurable exit point** on every call (domain rule; start with kecho), reported back as
   `exit_point_used`.
5. **Blocked means blocked.** If a re-wall / bot check / empty price feed is hit, return
   `blocked: true` with what was seen — never fabricate, interpolate, or silently substitute
   another source's price as if it were GasBuddy's.
6. **No account actions.** Read-only. No sign-in is needed for viewing prices (proven); do not
   enrol in Pay with GasBuddy, do not enter card/bank details, do not report prices, do not rate
   stations. No password is stored for GasBuddy and none may be requested by the service.
7. **Session/profile maintenance is Ada's ongoing responsibility** — cookie persistence, profile
   health, Cloudflare re-walls and GasBuddy layout/feed changes go to her maintenance queue,
   not to Gustavo. A genuinely human-only step (e.g. a login that ever becomes necessary) is
   escalated to Felix with evidence, parked on the gate page — never bounced to Gustavo raw.
8. **Freshness is part of the data.** Every price carries its reporter and report age; prices
   older than 24 h are flagged `stale: true`. Missing grade = null, never 0, never borrowed
   from another grade or station.

## Acceptance tests (live, Felix-verified, never simulated)
1. `gasbuddy_search` for the I-55 Harlem corridor (or Summit, IL) returns a lot that includes
   Speedway, 5800 S Harlem Ave, with a regular price and report age matching the live GasBuddy
   page at test time (screenshot cross-check).
2. `gasbuddy_search` for ZIP 60640 returns a lot including Shell, 4900 N Broadway St and
   BP, 5156 N Broadway St, with prices/report ages matching the live pages at test time, and no
   out-of-area (e.g. Indiana) stations in the ranked results.
3. `gasbuddy_station_price` for the Speedway above is answered from a lot with
   `detail_fetch_used: false`.
4. Cash-flag test: a lot containing a CASH price returns it flagged, and the default ranking
   does not present a cash price as a like-for-like credit price.
5. Blocked-flag test: with the browser route deliberately broken (e.g. wrong profile), the
   service returns `blocked: true` and no prices — not stale or invented data.
6. Exit-point test: two calls with different `exit_point` values report the respective
   `exit_point_used`.

## Out of scope (v1)
Price reporting / community contributions, Pay with GasBuddy anything, price alerts/watchers,
historical price series, any station-by-station crawl of an area larger than one requested lot.
