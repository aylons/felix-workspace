---
id: gpu-auction-watch-pny-hp
title: 'GPU auction check: PNY + HP RTX 3060 12GB'
enabled: true
owner: goal:gpu-deal-hunt-rtx-3060-12gb-under-250
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-09-30T18:24:00
metadata:
  tags: [cron:flexible-time]
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Read-only auction check for Gustavo's GPU hunt (goal: gpu-deal-hunt-rtx-3060-12gb-under-250). Use browser.open on these two eBay item pages and read the live listing state:
1. https://www.ebay.com/itm/137772457764 (PNY RTX 3060 XLR8 12GB, auction ending Wednesday 2026-09-30 around 8:10 PM CDT)
2. https://www.ebay.com/itm/800706986730 (HP OEM RTX 3060 12GB pulled from HP Omen, auction ending Wednesday 2026-09-30 around 8:40 PM CDT)

For each, report: current bid, number of bids, shipping cost to Chicago, time remaining, and the current all-in total (bid + shipping). Gustavo says he is not charged sales tax on eBay, so do not add tax. His hard ceiling is $250 total — say plainly for each card whether it's still under the cap and worth bidding on, or whether bidding has run past $250 and he should let it go. Do not bid, buy, or contact sellers. This is read-only.

Log the outcome with tracking.create_entry on goal_e26cb804bd5d. Deliver a concise status to the main chat.
