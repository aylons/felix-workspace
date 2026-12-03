---
id: ticketsatwork-weekly-deal-scan
title: TicketsAtWork weekly deal scan
enabled: true
owner: goal:ticketsatwork-deal-scan
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 09:24:00
  dow: [Mon]
delivery:
  - chat_id: 52194b8b-9d2d-44cc-a012-8030e242b0aa
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"52194b8b-9d2d-44cc-a012-8030e242b0aa","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"392638be-c75d-4afc-aa1c-b2ed856c88d5"}'
  presentation_locale: en-US
---
Weekly TicketsAtWork deal scan for Gustavo Bruno.

Sign in to ticketsatwork.com with Gustavo's saved TicketsAtWork login from the Secure Vault (his Argonne account — the site matched his employer, Argonne National Laboratory, by his work-email domain). If sign-in fails or the saved login is rejected, report that once and stop; do not ask for credentials in the report beyond saying the saved login needs refreshing.

DISCOVERY ONLY: never purchase, never add to cart, never start checkout. Purchases always need Gustavo's explicit approval after a live total is shown.

Scan these areas:
1. Movie tickets (AMC above all; also Regal/Cinemark) — note per-ticket prices and any change from the standing AMC offer.
2. Chicago-area family attractions and events suitable for a 3-year-old (Leo): zoos, aquariums, children's museums, Navy Pier/Centennial Wheel, seasonal/holiday events, family shows. Family = Gustavo + wife Hiển Anh + Leo, so think 3 tickets.
3. Gift cards with a real discount (the family has bought a $25 Papa John's card here before) — restaurants and stores a Chicago family actually uses.
4. Theme parks / weekend-trip material within driving distance (Six Flags Great America, Wisconsin Dells, Brookfield Zoo, Shedd Aquarium, Field Museum, Museum of Science and Industry) when the discount is steep.
5. Any limited-time or extra-discount promotions (sitewide codes, category sales) running that week.

Reporting bar — HIGH, Gustavo hates noise:
- Report only deals that are clearly strong: roughly 30%+ below the normal retail price, or a price notably better than the same thing costs elsewhere, or a limited-time offer on something the family already buys/attends.
- For anything you report, include: what it is, the TicketsAtWork price, the normal retail price for comparison, the saving, restrictions/expiry that matter, and a link.
- If nothing clears the bar, send NO message at all that week — silence is the correct result. Still record a one-line run note (date + "nothing cleared the bar") in the tracked item's log file at ~/workspace/goals/ticketsatwork-deal-scan/hidden_files/scan-log.md (append; create the file if missing), and append any prices you observed for standing offers (e.g. AMC per-ticket) so price changes can be spotted next run.
- Standing context: the family already has separate free-ticket watches for ZooLights and the Centennial Wheel — do not duplicate free-ticket alerts for those; paid discounts on other things are in scope.
- Temperatures in Celsius if any appear. Do not report PJM-related anything (not his world).
