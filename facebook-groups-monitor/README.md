# Facebook Group Monitor — Gustavo (Chicago)

READ-ONLY monitor. It never posts, comments, joins groups, or messages
anyone on Facebook. A separate browser task handled join requests.

## What it does

- **Fast tier (every 30 min):** fresh posts that are clear very-good deals
  in Gustavo's confirmed categories, or free items in those categories.
  Delivered to main chat promptly. Fresh-only: a post is flagged once.
- **Daily digest (~09:00 America/Chicago):** one list of candidates —
  very good deals, popular items (high engagement), uncertain matches,
  and a few exploratory items just outside the buckets. Each item shows
  WHY it was flagged, plus group, price, age, and post link. The digest
  invites Gustavo to reply yes/no + a short reason per item.

## Confirmed categories (fuzzy, broad — not narrow keywords)

1. Smart home / home automation gear
2. Consumer electronics (phones, laptops, tablets, audio)
3. Tools and test gear
4. Kids' stuff (3-year-old)
5. Furniture and household

## Files

- `groups.json` — group list. ONLY `active` groups are read. Pending
  groups move to `active` after join confirmation; never add
  `excluded`/`blocked` groups.
- `weights.json` — term lists per category, deal bands, thresholds,
  feedback parameters. Inspectable; edit terms here, not in code.
- `sweep.py` — the sweep. `--mode fast` scores fresh posts, prints fast
  alerts, and appends candidates to `digest-pool.json`. `--mode digest`
  prints the ranked digest, archives it to `digest-history.jsonl`, and
  clears the pool.
- `seen.json` — post IDs already evaluated (pruned after 30 days).
- `state.json` — last-run watermark; sweeps only fetch posts newer
  than it (`--min-timestamp`, max 20 per group per run).
- `digest-pool.json` — candidates accumulated since the last digest.
- `feedback-log.json` — Gustavo's yes/no + reason replies (see below).

## Scoring (see weights.json for numbers)

- Category score = sum of matched term weights (cap 6), times a
  category multiplier from feedback.
- Fast alert = category score ≥ 2 AND (free OR price ≤ $50), OR score
  ≥ 4 AND price ≤ $150. Urgent wording ("must go", "moving") is noted
  but never qualifies an item alone.
- Popular = reacts + comments ≥ 10. Uncertain = exactly one weak term
  match. Exploratory = near-bucket terms (bikes, garden, instruments,
  gym gear) with no main-category match.
- Asks (ISO/WTB/"looking for"/"I need…") and service ads (movers, etc.)
  are skipped, not alerted. A nonzero price overrides incidental "free"
  wording (free shipping/play) in buy/sell groups; posts in free groups
  are treated as free offers.
- Post text is stored only as a ≤120-char snippet plus link, age,
  price, and scores — never full content.

## Feedback loop ("Monte Carlo Bayesian" refinement)

When Gustavo replies yes/no + reason to a digest item, the main agent
appends one entry to `feedback-log.json`:

```json
{"date": "2026-10-27", "post_id": "…", "title": "…",
 "category": "kids", "flagged_reason": "uncertain match",
 "verdict": "no", "reason": "collector Lego, not Leo toys"}
```

The next sweep reads the log and adjusts automatically:
- Terms in rejected titles lose weight (−0.6 each); approved terms gain
  (+0.4). A term at ≤ −1.2 net is blocklisted.
- Categories gain/lose a multiplier (+0.1 per yes, −0.15 per no,
  floor 0.4).
- An entry with `"scope": "specific"` is a veto of one item only (e.g. a toy
  below Leo's level): recorded in the log but moves NO term weights and
  NO category multiplier — Gustavo 2026-10-26: "don't demote on the
  generics".
- A jumped entry with `"vetoed": true` must be skipped in pickup-proposal
  checks: never accept a pickup on a vetoed post.
- Audio rule (Gustavo 2026-10-27, HARD PASS): vintage/high-end stereo
  receivers, amplifiers, guitar distortion/modulation gear are always a
  pass. Exception: whole-house distributed audio (in-wall/in-ceiling
  speakers, multi-room music/announcements/conversation) is a potential
  interest.
- The run header prints the active adjustments so the loop stays
  inspectable. No manual weight edits needed, but `weights.json`
  remains the override point.

## Adding a group

Move its entry into `groups.json` → `active` with `id`, `name`, and
`kind` (`free`, `buy_sell`, or `mixed`). No code change needed. The
next sweep picks it up. Groups pending admin approval stay in
`pending` until confirmed joined.

## Crons

- `fb-groups-fast-sweep` — interval 30 min, delivery main chat.
- `fb-groups-daily-digest` — daily ~09:00 America/Chicago, delivery
  main chat.
- Cadence note: 30 min (not 5/15) balances freshness against agent-run
  cost — each sweep is an agent turn. Tighten by editing the interval
  if Gustavo wants faster alerts.

## Group status (2026-10-26)

- Active (9): BUY NOTHING Uptown/Buena Park, Uptown Chicago
  Neighborhood Marketplace, Uptown (Buena Park) Chicago, Easy
  buy/sell-Lemont/Bolingbrook/Romeoville, CHICAGO & SUBURBS
  CLASSIFIEDS, Uptown Parents (free only), Chicago Buy Nothing, Free
  Stuff Chicago (IL), Free Stuff Lincoln Park & Wicker Park.
- Pending admin approval (NOT active): Pilsen-Loop-Bridgeport Buy
  Nothing, Norwood Park/Edison Park Buy Nothing, Hacienda Buy & Sell
  (Edgewater).
- Excluded: "Edgewater Neighborhood" is Edgewater in Lawrenceville,
  GEORGIA, not Chicago — never monitor it.
- Blocked: Chicago Girls Buy/Sell/Trade is women-only; stays off until
  Gustavo creates a profile for his wife and hands over access.

## Test results (2026-10-26)

- First run (24 h window): 9 groups OK, 67 posts scanned, 65 fresh,
  12 asks + 1 service ad skipped, 2 fast alerts, 13 digest candidates.
- Second run immediately after: 0 fresh, 0 alerts — dedupe verified.
- Digest mode verified on the same pool (output format + archive +
  clear); pool restored afterward for production.
- Two scoring bugs found in the first test and fixed before going
  live: ask posts with "huge ask" wording, and incidental "free"
  wording on priced items.

## Known limits

- 20 posts per group per sweep (CLI limit); a flood between sweeps can
  push older fresh posts out of the window.
- Price = first `$` amount in the post; "retails for $X" in a free
  post is ignored because free groups are treated as free offers.
- Engagement is read at sweep time only; a post that blows up later
  is not re-scored (it is already in `seen.json`).
- Private groups are only readable once Gustavo is a member.

## Standing watches
- Wet food dispensers (2026-10-27, Gustavo's request): household terms "wet food dispenser", "wet food feeder", "automatic wet food". Very good deals get fast alerts; the rest land in the daily digest.
