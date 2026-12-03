---
id: fb-groups-fast-sweep
title: Facebook groups fast sweep (hourly)
enabled: true
owner: goal:facebook-groups-buy-sell-and-free-finds
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-11-04T09:54:00
  every: 1h
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"d5d1e366-1481-4c50-9112-eb0f390cac18","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Facebook group monitor — FAST tier sweep + JUMP action on clear deals.

1. Run: python3 ~/workspace/facebook-groups-monitor/sweep.py --mode fast
2. The script reads the active groups from ~/workspace/facebook-groups-monitor/groups.json, fetches only posts newer than the last run, dedupes via seen.json, and scores them against the fuzzy broad categories in weights.json (smart home gear, electronics, tools/test gear, kids' stuff, furniture/household).
3. If the FAST ALERTS section is non-empty, send Gustavo a message in main chat with those alerts, each showing: group, price (or FREE), age/posted time, category + score, why it was flagged, the short snippet, and the post link. Keep it tight — these are time-sensitive, fresh posts only.
4. JUMP (Gustavo authorized 2026-10-26, narrow scope): for FAST-tier items only — never digest/uncertain items — post ONE short interest comment on the post via the browser (the Facebook connector cannot post in groups), e.g. "Hi, I'm interested — is this still available?" Record each commented post in ~/workspace/facebook-groups-monitor/jumped.json so no post is ever commented on twice. Then notify Gustavo immediately in main chat with the post link, what was commented, and that he can veto/reschedule.
5. PICKUP PROPOSALS: on each run, check the comments on posts in jumped.json for seller replies proposing a pickup time or place. If the seller proposes one, accept it provisionally with a short reply (accepting as-is; Gustavo will reschedule later if needed) and notify Gustavo immediately with the proposed time/place so he can reschedule. Do NOT propose a different time/place yourself.
6. HARD LIMITS (never, even on jumped items): never pay, never negotiate or change price, never share his address, phone number, or any private info, never commit to a non-refundable arrangement, never message anyone privately. If commenting is blocked, challenged, or fails, stop that item, note it in the run record, and notify Gustavo once — do not retry aggressively or loop.
7. If FAST ALERTS is empty and there are no new pickup proposals, send nothing to the user this run.
8. If one or two groups fail to fetch, note it in the run record but do not message the user about it. If ALL groups fail, report that failure to the user once.
9. Do not edit weights.json, groups.json, or feedback-log.json during this run. Do not add pending groups (Pilsen-Loop-Bridgeport, Norwood Park/Edison Park, Hacienda Edgewater) or the excluded Georgia "Edgewater Neighborhood" group or the women-only Chicago Girls group to the active list.
