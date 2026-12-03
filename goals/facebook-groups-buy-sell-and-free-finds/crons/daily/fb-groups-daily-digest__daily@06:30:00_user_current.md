---
id: fb-groups-daily-digest
title: Facebook groups daily digest (~09:00)
enabled: true
owner: goal:facebook-groups-buy-sell-and-free-finds
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 06:30:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  originating_chat_context_json: '{"chat_id":"7ebc7065-6dcd-4a0b-8369-2c8748347a03","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Facebook group monitor — DAILY DIGEST (read-only; never post, comment, join a group, or message anyone on Facebook).

1. Run: python3 ~/workspace/facebook-groups-monitor/sweep.py --mode digest
2. The script prints the ranked digest accumulated in ~/workspace/facebook-groups-monitor/digest-pool.json (candidates collected by the 30-minute fast sweeps): very good deals, popular items, uncertain matches, and exploratory items just outside Gustavo's confirmed buckets (smart home gear, electronics, tools/test gear, kids' stuff, furniture/household).
3. Send Gustavo the digest in main chat, keeping the script's sections and, for each item: group, price (or FREE), age/posted time, category + score, why it was flagged, the short snippet, and the post link.
4. End the message by inviting him to reply yes/no + a short reason per item, and tell him his replies refine the fuzzy matcher (terms/categories he rejects get down-weighted or blocklisted; terms he approves get up-weighted).
5. If the pool is empty, send a one-line note that there were no digest candidates today.
6. Do not edit weights.json or groups.json during this run. Gustavo's yes/no replies arrive in main chat afterward; logging them to feedback-log.json is the main agent's follow-up job, not this run's.
7. Do not add pending groups (Pilsen-Loop-Bridgeport, Norwood Park/Edison Park, Hacienda Edgewater) or the excluded Georgia "Edgewater Neighborhood" group or the women-only Chicago Girls group to the active list.
