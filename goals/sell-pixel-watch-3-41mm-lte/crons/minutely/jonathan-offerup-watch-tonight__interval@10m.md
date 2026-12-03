---
id: jonathan-offerup-watch-tonight
title: Jonathan OfferUp tight watch — Pixel Watch pickup tonight
enabled: false
owner: goal:sell-pixel-watch-3-41mm-lte
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-11-07T20:00:00
  every: 10m
timeout_secs: 600
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Tight watch for ONE conversation tonight: Jonathan (OfferUp buyer) and the Google Pixel Watch 3 41mm LTE sale ($95, pickup at Gustavo's home). Gustavo confirmed at 10:24 AM today (Sat Nov 7, 2026): "$95 tonight after 8 at Argyle & Kenmore" and Jonathan was asked to name his arrival time after his 8 PM work end.

WINDOW: Only act on Sat Nov 7, 2026 between 20:00 and 23:00 America/Chicago. Outside that window, do nothing and report nothing.

STATE: ~/workspace/goals/sell-pixel-watch-3-41mm-lte/hidden_files/jonathan-watch-state.json — read it first each run; record address_sent (bool), alexa_announced (bool), last seen message, and each check time. Never send the address twice; never announce twice.

EACH RUN:
1. Open the OfferUp conversation with Jonathan about the Pixel Watch 3 listing (conversation: https://offerup.com/inbox/message/7517248282222288896) in the browser using Gustavo's signed-in OfferUp session. Read the newest messages.
2. If there is NO new inbound message from Jonathan since Gustavo's 10:24 AM message: stay completely silent.
3. If Jonathan CONFIRMS he is coming tonight (agrees to the meetup, gives an ETA, says he is leaving / on his way): send exactly this message in the thread, once:
"Great — the address is 4935 N Kenmore Ave, Chicago, IL 60640. See you when you get here."
Then verify it appears in the thread and mark address_sent=true in the state file.
3b. ALEXA ANNOUNCEMENT (Gustavo directed this on 2026-11-07; he chose the Everywhere group and explicitly said NO test announcement beforehand — announce only on a real confirmation, exactly once): after the address is sent and verified, announce through Home Assistant directly over Tailscale (NOT Faifo). HA base: http://100.90.175.98:8123, reached via the tailnet proxy on port 3130; the long-lived access token is stored ONLY at ~/.config/felix-ha/token (mode 600) — read it from that file at call time, use it as a Bearer token, never print, quote, or log its value. Call the Alexa Media Player notify service for the Everywhere group (service name notify.alexa_media_everywhere, as verified live on 2026-11-07) with the message: "Jonathan is on his way to pick up the watch." If the exact Everywhere service name does not resolve, pick the Alexa Media notify service whose name contains "everywhere" from GET /api/services; if none exists, skip the announcement and note the failure in your report. On success mark alexa_announced=true in the state file.
4. Then report to the main chat as URGENT: Jonathan confirmed, his exact words, his ETA if given, that the address was sent, and whether the Alexa Everywhere announcement succeeded or failed.
5. If Jonathan sends anything else (a question, a delay, a cancellation, a new time proposal): do NOT send the address and do NOT announce. Report his exact message to the main chat immediately so Gustavo can decide.
6. Never negotiate price, never add personal details beyond the address above, never send any other message.

Gustavo authorized this conditional address-send and Alexa announcement himself on 2026-11-07 ("When he confirms he's coming, tell them my full address and send me a notification through phone and ask Alexa" — phone notification is the urgent main-chat report; speaker group: Everywhere; no test announcement).
