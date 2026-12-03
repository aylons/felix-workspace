# St. John, IN — fuel + GasBuddy lot for Fri 2026-12-04 early drive
Checked: 2026-12-03 ~17:38–17:47 CST. By: Felix subagent, for the main agent. No external messages sent.

## CHECK 1 — Fuel level (Home Assistant, Torque chain)
Method: HA API at https://home.aylons.com with the Felix HA token (~/.config/felix-ha/token),
GET /api/states + GET /api/history/period for 2026-12-03 (same path as the Nov 24 live check).

- **Newest fuel reading HA holds: sensor.car_fuel_level = 43.53%, timestamped
  2026-12-03T13:09:10Z = 07:09:10 CST** — from the morning replug burst
  (38 fuel points, all within 13:08:59–13:09:10 UTC, values oscillating 18–46% as the
  dongle burst-uploaded; final/repeated value 43.53%. GPS at 07:09:16 CST: 41.8332, −87.6923,
  speed 91 km/h, engine runtime 1385 s — mid-drive to Argonne).
- **The Dec 3 return leg (Argonne → Uptown) uploaded NOTHING.** Every sensor.car_* entity's
  last_changed is still 07:09 CST; the Dec 3 history contains zero car points after
  13:09:16 UTC. Same failure pattern as Nov 24's evening leg. Nothing after 07:09 was
  measured at all — not even the rest of the morning drive.
- Math (tank 40.0 L, measured economy 38.5 mpg):
  - At the 07:09 reading: 43.53% × 40.0 L = **17.4 L = 4.60 gal → 177 mi range** from that point.
  - Driven since that reading (unmeasured): ~25 mi remaining to Argonne + ~45 mi Argonne →
    Uptown ≈ **70 mi** → burned ≈ 1.82 gal.
  - **Estimated now: ≈ 10.5 L ≈ 2.78 gal ≈ 26% → ≈ 107 mi range** (±5 mi of post-reading
    distance moves this only to ~102–112 mi; even a pessimistic read of the noisy burst
    — true level 40% — leaves ~93 mi).
- Reach verdict:
  - Uptown → St. John (~53 mi): **reaches with ~50 mi spare.** No fill needed before the meet.
  - St. John → Uptown round trip (total ~106 mi): **borderline — essentially the whole
    estimated range, zero margin. Do not attempt it unfilled.**
  - Extended day (53 + St. John → Argonne ~42 + Argonne → Uptown ~45 = ~140 mi): **exceeds
    range. He MUST fill in Indiana** (and should: it's ~$0.50/gal cheaper — see Check 2).
  - Fill AFTER the 06:50 meet, not before — the tank covers the outbound leg comfortably
    and the schedule is tight.

## CHECK 2 — GasBuddy lot, St. John / Schererville (clean-Firefox route, REPORT.md method)
human-browser.service on bruno-home (:114, full profile, no webdriver), xdotool + scrot,
one search fetch per town, human pace. Fetched 2026-12-03 ~17:38–17:45 CST.
All prices below are GasBuddy **community reports** with reporter + age as shown;
none are tracker/pump-verified. Cash prices flagged and excluded from the card ranking.

### St. John lot — gasbuddy.com/gasprices/indiana/st-john (Top 4; screenshot 10-stjohn-search-first.png)
| Station | Address | Regular | Reporter / age | Cash? |
|---|---|---|---|---|
| Speedway | 8575 Wicker Ave, St. John | **$2.79** | Buddy_9re1ctf8, 30 min ago | no |
| CITGO | 9285 Wicker Ave, St. John | $2.89 | Buddy_1bktbner, 1 day ago | no |
| Family Express | 10928 Wicker Ave, St. John (as listed; cf. 10902 Parrish Ave in the brief) | $2.98 | Owner, 1 min ago | no |
| Shell | 10861 Wicker Ave, St. John | $2.99 | Eyeoncheapgas, 4 h ago | **CASH** |

### Schererville lot — gasbuddy.com/gasprices/indiana/schererville (Top 10; screenshots 11-, 11b-, 11c-)
| Station | Address | Regular | Reporter / age | Cash? |
|---|---|---|---|---|
| Amoco | 1130 W US-30, Schererville | $2.69 | golf33, 8 h ago | **CASH** |
| Luke | 2121 US-41, Schererville | $2.71 | BADDBOY1, 3 h ago | no |
| Speedway | 2333 US-41, Schererville | $2.74 | Buddy_nhbbrr6c, 2 h ago | no |
| BP | 1715 US Highway 41, Schererville | $2.74 | Buddy_nhbbrr6c, 2 h ago | no |
| Speedway | 1950 US-41, Schererville | $2.74 | DataFeed, 6 h ago | no |
| BP | 5601 W Lincoln Hwy, Schererville | $2.88 | BADDBOY1, 3 h ago | no |
| Speedway | 219 E US-30, Schererville | $2.88 | BADDBOY1, 3 h ago | no |
| Circle K | 200 E US-30, Schererville | $2.88 | BADDBOY1, 3 h ago | no |
| Luke | 7889 W Lincoln Hwy, Schererville | $2.89 | BADDBOY1, 3 h ago | no |
| Luke | 2299 US-30, Schererville | $2.89 | BADDBOY1, 3 h ago | no |

Casey's (Dyer/Cedar Lake) did not appear in either lot's ranked list.

### Route fit (meet: St. John police station, ~9200–9400 Wicker Ave)
- **CITGO 9285 Wicker Ave is literally in the police-station block** — zero detour, but
  $2.89 and its report is 1 day old.
- **Speedway 8575 Wicker Ave is ~0.7 mi north on Wicker Ave (US-41)** — directly on the
  approach/departure road, no detour in practice; cheapest non-cash St. John price and
  the freshest report in the lot (30 min).
- Family Express / Shell are ~1.5–2 mi south on Wicker — a real (small) detour past the
  station, and pricier.
- The Schererville US-41 cluster ($2.71–$2.74) is ~7 mi north — only useful if his route
  home runs north up US-41 anyway; it saves just 5–8¢/gal over the St. John Speedway.
  The US-30 Schererville cluster is $2.88 — no advantage.
- **Costco Merrillville (1310 E 79th Ave, ~$2.46–2.50 per Dec 3 TRACKERS — a different
  source, not GasBuddy) is ~11 mi EAST** — wrong direction if he heads west/northwest
  after the meet, plus membership/queue at dawn. Not the pick despite the headline price.
- Savings at the pick: filling ~7.8 gal (from ~26% to full) at $2.79 vs Costco North
  Riverside $3.24–$3.36 (IL trackers) saves ~$3.50–$4.45; vs Uptown ~$3.99 saves ~$9.40.

## Recommendation
**Fill after the meet at Speedway, 8575 Wicker Ave, St. John — $2.79 (GasBuddy, 30 min old),
on Wicker Ave ~0.7 mi from the police station; he MUST fill in Indiana (range ~107 mi vs a
~140 mi day) and reaches St. John with ~50 mi to spare, so no pre-meet stop.**

Evidence: screenshots 10-stjohn-search-first.png, 11-schererville-search-first.png,
11b-schererville-scroll.png, 11c-schererville-mid.png in this folder (copies on bruno-home
at /home/felix/gasbuddy-retry/).
