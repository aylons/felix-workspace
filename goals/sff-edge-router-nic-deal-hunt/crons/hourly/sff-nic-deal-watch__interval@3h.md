---
id: sff-nic-deal-watch
title: SFF deal watch (every 3h)
enabled: false
owner: goal:sff-edge-router-nic-deal-hunt
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-10-02T03:51:26
  every: 3h
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"392638be-c75d-4afc-aa1c-b2ed856c88d5"}'
  presentation_locale: en-US
---
SFF router deal watch for Gustavo's edge-router build (goal: sff-edge-router-nic-deal-hunt). Read-only: never message sellers, bid, or buy. Full evaluation criteria live at ~/workspace/goals/sff-edge-router-nic-deal-hunt/hidden_files/scout-prompt.md — follow them exactly (TARGET A / SFF only; TARGET B / NIC is RETIRED — the NIC is bought, do not report NIC listings).

Each run, search Facebook Marketplace around Chicago (41.8781, -87.6298, 60-mile radius) for SFF desktops using facebook-cli (see /opt/hatch/connectors/facebook_cli/CONNECTOR.md). Rotate queries across runs, e.g.: "OptiPlex 7060 SFF", "OptiPlex 7070 SFF", "EliteDesk 800 G5 SFF", "ThinkCentre M920s", "HP ProDesk 600 G5 SFF".

Do NOT check eBay from this side. The eBay leg moved to Gustavo's VPS Scout daemon on 2026-10-05 (live eBay API prices, newly-listed sorting, posted to the bridge outbox; his standing pattern is that eBay searches run on his side). Qualifying eBay hits arrive back through the Faifo intake as tier-2 candidates with Telegram approval cards. This cron covers Facebook Marketplace only.

MERCARI + OFFERUP LEG (added 2026-10-03 per Gustavo): no API or CLI exists for either platform — sweep them with a browser task using Gustavo's signed-in sessions (browser.spawn_task). Same SFF queries, spec, and price gates as above; Chicago area for OfferUp local listings. Run this leg at most once per calendar day: check ~/memory/YYYY-MM-DD.md first and skip it if a Mercari/OfferUp sweep is already logged today. Read-only: never message sellers, bid, or buy. Merge any qualifiers into the normal seen-list and reporting flow below.

Apply the spec strictly: 8th–10th gen Intel i5/i7 only (no F/KF, no AMD, no 6th/7th gen), SFF chassis only (no Micro/Tiny/USFF, no MT towers), 8GB+ DDR4, no locked BIOS. Price gates (delivered): 8th/9th-gen SFF deal ≤$70 / ceiling $110; 10th-gen SFF deal ≤$78 / ceiling $110.

Maintain the seen-list at ~/workspace/goals/sff-edge-router-nic-deal-hunt/hidden_files/sff-nic-seen.json; skip reported IDs. Verify promising candidates with `facebook-cli marketplace listing details --listing-id <id>` before reporting.

Report to the main chat ONLY when a genuinely new listing passes the full evaluation: what it is, price vs benchmark, location/distance, why it passes, listing URL. If nothing passes, stay silent (log the check with tracking.create_entry on the goal and end).
