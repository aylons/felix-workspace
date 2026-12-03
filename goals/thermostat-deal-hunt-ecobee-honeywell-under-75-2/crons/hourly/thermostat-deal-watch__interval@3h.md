---
id: thermostat-deal-watch
title: Thermostat deal watch (every 3h)
enabled: false
owner: goal:thermostat-deal-hunt-ecobee-honeywell-under-75-2
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-09-25T22:21:24
  every: 3h
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Facebook Marketplace thermostat scout for Gustavo's Home Assistant setup (goal: thermostat-deal-hunt-ecobee-honeywell-under-75-2). Read-only: never message sellers or buy. Full evaluation criteria live at ~/workspace/goals/thermostat-deal-hunt-ecobee-honeywell-under-75-2/hidden_files/scout-prompt.md — follow them exactly.

Each run, search Facebook Marketplace around Chicago (41.8781, -87.6298, 40-mile radius, max $100) for Z-Wave / Zigbee / local-API thermostats using facebook-cli (see /opt/hatch/skills/facebook-cli/SKILL.md). Rotate queries across runs, e.g.:
- "Z-Wave thermostat", "GoControl thermostat", "Radio Thermostat", "CT100 thermostat"
- "Centralite Pearl", "T6 Pro Z-Wave", "TH6320ZW", "TH6320ZW2007", "Zigbee thermostat", "Sinope thermostat", "Venstar thermostat"

MERCARI + OFFERUP LEG (added 2026-10-03 per Gustavo): no API or CLI exists for either platform — sweep them with a browser task using Gustavo's signed-in sessions (browser.spawn_task). Same queries and HARD RULES as above; Chicago area for OfferUp local listings. Run this leg at most once per calendar day: check ~/memory/YYYY-MM-DD.md first and skip it if a Mercari/OfferUp sweep is already logged today. Read-only: never message sellers or buy. Merge any qualifiers into the normal seen-list and reporting flow below.

HARD RULES (from the scout prompt):
- ACCEPT only: direct local HA integration via Z-Wave/Z-Wave JS (Honeywell T6 Pro Z-Wave TH6320ZW2003, GoControl GC-TBZ48, Radio Thermostat CT100/CT101), Zigbee/ZHA/Zigbee2MQTT (Centralite Pearl 3157100, Sinope), or direct local API/LAN HTTP/MQTT (Radio Thermostat CT50/CT80, Venstar ColorTouch).
- REJECT: ecobee (local only via HomeKit), Honeywell T5/T5+/Lyric and other standard consumer Honeywell (cloud or HomeKit), Google Nest (cloud SDM), Honeywell Total Connect Comfort/Resideo cloud, T6 Pro PROGRAMMABLE TH6220U2000 (not Z-Wave), 1H/1C-only or heat-only stats, car thermostats, thermostat wire, and any generic WiFi stat with no verifiable local API.
- COST: hard cap $100 total landed (price + shipping; Marketplace pickup = $0 shipping). Add $25 backplate penalty when the listing lacks or doesn't show the terminal wiring sub-base; flag UNVERIFIED_BACKPLATE.
- TERMINALS: must support dual-fuel multi-stage — R/Rc, C, Y, G, O/B, W1, W2/AUX/E. Reject if not verifiable.

WATCH ITEM — Honeywell T6 Pro Z-Wave (TH6320ZW2007 / TH6320ZW2003): Gustavo's preferred pick as of 2026-10-02. Price history: new on Amazon ~$89.99; used on eBay ~$36.99 + ~$6 shipping (~$43 all-in) from a high-volume Charlotte NC seller (861 sold, restocks regularly); open-box ~$85. Deal tiers (total landed): used ≤$50 = strong deal, flag immediately; used $50–75 = decent; new/open-box under $89.99 = deal vs retail. Verify the model number — TH6220U2000 (programmable, not Z-Wave) looks identical in photos. For used units confirm the UWP wall backplate is included (else apply the $25 penalty); T6 supports menu factory reset so exclusion risk is lower than Alarm.com stats.

Maintain the seen-list at ~/workspace/goals/thermostat-deal-hunt-ecobee-honeywell-under-75-2/hidden_files/ha-seen-listings.json; skip reported IDs. Verify promising candidates with `facebook-cli marketplace listing details --listing-id <id>` before reporting.

PRICE-DROP TRACKING (added 2026-10-11 — closes the gap where the Venstar T7850's drop to $60 sat silent for days because the watch only flagged new listings): keep a `price_watch` map in the same seen-list JSON: `{listing_id: {price, title, model, url, checked_at}}`. Add every listing that passes the full evaluation (qualifying model — regardless of whether it was already reported). Each sweep, for every price_watch entry that appears in the current results, compare its current price to the recorded price, then update the recorded price to the current one (so only fresh drops ever report). REPORT a price drop to the main chat when EITHER: (a) the price fell by at least $10 AND at least 10% versus the recorded price, or (b) the new price crosses under $75 (his target budget) from above. On the first run after this rule lands, seed price_watch with current prices of qualifying listings WITHOUT reporting (baseline). Prune entries whose listings haven't appeared in 7 days. Keep price_watch small — qualifying models only, never every seen ID.

Report to the main chat ONLY when (1) a genuinely new listing passes the full evaluation, or (2) a tracked price drop fires per the rule above: use the 6-point output format from the scout prompt (model & protocol, total cost, cap verdict, HA integration, terminal compatibility, recommendation); for price drops, lead with old→new price and the drop size. If nothing passes, stay silent (log the check with tracking.create_entry on goal_ea202108b6ac and end).
