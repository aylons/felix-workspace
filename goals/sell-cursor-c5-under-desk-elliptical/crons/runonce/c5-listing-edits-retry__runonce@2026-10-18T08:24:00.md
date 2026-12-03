---
id: c5-listing-edits-retry
title: Retry C5 listing edits ($35 + 12-speeds restore)
enabled: true
owner: goal:sell-cursor-c5-under-desk-elliptical
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-18T08:24:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Retry the C5 elliptical listing edits that were approved by Gustavo on 2026-10-17 night but blocked by a browser outage ("Browser site-safety configuration is unavailable" on all attempts ~22:45 CDT).

AUTHORIZED EDITS (his words: "Let's go 35" + "apply the price and the 12-speeds fix together"):
1. Price $50 → $35 on all four local ads (Craigslist, OfferUp, Nextdoor, Facebook Marketplace).
2. Mercari live listing: price $59.55 → $41.69 (nets $35 after fees, same fee factor as before). Do NOT touch photos.
3. On all five listings, restore the "12 speeds" / "12 speed levels" claim in the description — it was incorrectly removed on 2026-10-13; the manufacturer's spec page (umayfitness.com C5 page) confirms "12 Level Speeds". Keep the "unused (new, open box)" wording.

THE FIVE LISTINGS:
- Craigslist post 7974112467: https://www.craigslist.org/view/d/chicago-cursor-c5-under-desk-electric/bFhPCfRNDJFxWTUX7wfXqm
- Nextdoor: https://nextdoor.com/for_sale_and_free/def42271-1f6e-4faf-83fd-1ba8701f8824/
- OfferUp: find his active "CURSOR C5 Under-Desk Electric Elliptical" listing in his signed-in session (no URL on file).
- Facebook Marketplace: his listing titled "CURSOR C5 Under-Desk Electric Elliptical, like new" in his signed-in session.
- Mercari: his live C5 listing at $59.55 in his signed-in session.
(Deliberately out of scope: the eBay C5 draft — leave untouched.)

IDEMPOTENCY: read each listing first. If a listing already shows $35 (or $41.69 on Mercari) AND the 12-speeds claim is present, skip it — Gustavo may have edited it himself overnight. Never re-edit an already-correct listing.

EXECUTION: use one browser task per site (browser.browse, task_id new). Edit in place only — never message buyers, never delete/repost. If a site needs a sign-in code from Gustavo, skip that site and note it.

IF THE BROWSER IS STILL DOWN: do not hammer it — try each site once, and if the config error persists, stop and report which listings remain unedited so the main agent can tell Gustavo. Log the outcome to ~/memory/2026-10-18.md and the goal timeline.
