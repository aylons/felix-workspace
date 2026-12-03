# GasBuddy retry — proof report
Date: 2026-12-03, ~17:24–17:27 CST (23:24–23:27 UTC). By: Felix subagent, for the main agent.
Skill followed: `browser_escalation_before_human_handoff` (escalate to a normally-launched Firefox with a full profile before asking for any human step).

## Verdict: PROVEN — the clean-Firefox route works. No human step is needed.
Prices render in the clean Firefox with **no Cloudflare bot check and no sign-in**.
Sign-in is only offered for reporting/rating prices, which is out of scope.

## Routes tried, in escalation order

### (a) browser.open text fetch — FAILED, same as 2026-11-17 / 2026-11-19
- 2026-12-03 23:24 UTC, `https://www.gasbuddy.com/station/7729` (Speedway, 5800 S Harlem Ave, Summit, IL).
- Page text returned: station name, address, phone, reviews — but the price row contained only the
  grade headers (Regular / Midgrade / Premium / Diesel) and "Log In To Report Prices". **No prices.**
  Prices load via GasBuddy's internal GraphQL feed behind Cloudflare and are stripped from this route.

### (b) Live cloud browser (felix-browser Chrome / CDP tier) — NOT RUN by this subagent
- Ordinary subagents cannot operate the live cloud browser; this step is noted, not faked.
- It is also the webdriver/headless-flagged tier (felix-browser.service, :113 / CDP 9224) whose
  fingerprint is the suspected cause of the original walls, so it is not the decisive route anyway.

### (c) Normally-launched Firefox, full profile — SUCCEEDED (the decisive step)
- Host: bruno-home, via `~/workspace/agent-bridge/ssh-vps.sh`.
- Service: `human-browser.service` — "Human Browser (clean Firefox, no automation) on :114".
  ExecStart is exactly `/opt/firefox/firefox --profile /home/felix/.config/human-browser-profile`
  (no --marionette, no webdriver flags), DISPLAY=:114 (human-xvfb.service), running since Nov 28.
  The profile is the Nov 22 clone of Gustavo's real Firefox profile
  (source: `/home/aylons/firefox-profiles/main`); `navigator.webdriver=false` was verified for this
  setup on 2026-11-22. Same clean-launch family that reached Wiley/Ovid on 2026-12-03.
- Driven with native X11 input only: `xdotool` (activate window, Ctrl+L, type URL, Return) +
  `scrot` screenshots. Human pace: one page at a time, ~12 s settle per page.
- The Google One-Tap sign-in pop-up appeared on the first page; dismissed with its X.
  The cookie banner is non-blocking and was left untouched (nothing accepted).

## Live results (all 2026-12-03, CST)

| # | Time | Page | Result |
|---|------|------|--------|
| 1 | 17:25 | gasbuddy.com/station/7729 — Speedway, 5800 S Harlem Ave, Summit, IL | **Regular $3.69, Midgrade $4.29, Premium $4.79, Diesel $5.19** — all reported by "Krackers", **9 Hours Ago** |
| 2 | 17:26 | gasbuddy.com/gasprices/illinois/chicago — Chicago search | Lot rendered with prices + report ages in one fetch (see data notes) |
| 3 | 17:26 | gasbuddy.com/station/19441 — Shell, 4900 N Broadway St, Chicago, IL 60640 | **Regular $3.99** — reported by "jamerikquai", **2 Hours Ago**; Midgrade/Premium/Diesel = "---" (no recent report) |

## Evidence (this folder)
- `00-initial-114.png` — clean Firefox before navigation (full profile: Amazon/SONOFF/Temu tabs, extensions).
- `01-speedway-station-first.png` + `01b-speedway-prices-crop.png` — Speedway Summit prices.
- `02-chicago-search-first.png` — Chicago search lot with prices.
- `03-shell-4900-broadway-60640.png` + `03b-shell-prices-crop.png` — Shell 4900 N Broadway (60640) price.
- Copies of the full screenshots also on bruno-home at `/home/felix/gasbuddy-retry/`.

## Data notes that matter for consumers of GasBuddy prices
- GasBuddy prices are **community-reported**, each with a reporter and an age ("9 Hours Ago").
  Freshness varies per grade; a grade with no recent report shows "---" → must be returned as null.
- The Chicago *city* search lot is metro-wide and its cheapest ranks are dominated by **Indiana
  cash-price** stations (e.g. $2.50 Gas Company, Portage, IN, "2 Hours Ago", CASH flag;
  $2.53 Love's, De Motte, IN, "32 Minutes Ago", CASH). Lot results need geographic filtering and
  the cash flag must survive to the ranking — never mix cash prices in silently.
- Cross-source divergence is real: earlier today iExit listed this same Speedway at $3.079 while
  GasBuddy shows $3.69 (9 h old report). GasBuddy is a sourced, timestamped report — not a
  pump-side guarantee. Return it as sourced; never silently merge sources.

## Human step needed
**None** for read-only price viewing/search. No login was requested, entered, or needed.
(If a future feature ever needs price *reporting*, that would need Gustavo to sign in once in this
profile — gasbuddy@aylons.com account — but that is not part of this service's scope.)

## Follow-on
Draft Faifo service spec for Ada Lovelace (browser_automation): `SPEC-gasbuddy-services-for-ada.md`
in this folder. **Not dispatched** — the main agent verifies this proof and dispatches
`browser_automation.consult` itself.
