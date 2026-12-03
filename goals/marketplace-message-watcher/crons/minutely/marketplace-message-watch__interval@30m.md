---
id: marketplace-message-watch
title: Seller/buyer message watcher (open-items, nothing gets lost)
enabled: true
owner: goal:marketplace-message-watcher
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-11-04T22:12:21
  every: 30m
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:automatic-interval-anchor]
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.list
  - connector: messenger_read
    method: messages
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Watch for NEW inbound messages from marketplace buyers and sellers so none get lost the way Si-Di Huang's 2026-11-04 "Tonight?" reply did. State file: ~/workspace/marketplace-messages/open-items.json (read it first, update it every run).

Steps:
1. If the current local time in America/Chicago is outside 07:00–22:00, end silently (still update nothing).
2. Messenger (connector messenger_read, CLI /opt/hatch/bin/hatch_messenger_cli): sync threads, then list Marketplace-folder threads that are unread. For each, read the latest messages. A thread is an OPEN ITEM when its newest message is inbound (not from Gustavo) and Gustavo has not replied after it and has not dismissed it in chat. (Follow the connector doc at /opt/hatch/connectors/messenger_read/CONNECTOR.md; never use mark-read actions.)
3. Email notices: with the Gmail CLI (account aylons@gmail.com 95e329afb1294a1e99dfdd85c39225dc), search for new message-notification emails since the state's last_check from OfferUp (offerup.com), eBay, and Mercari that indicate a buyer/seller message (not shipping/order spam). Each becomes an open item naming the platform and seller/buyer if shown.
4. Reconcile against the state file: add newly detected open items (thread/platform, person, item/listing if known, the inbound message's gist and time, first_seen, alerted_count 0); remove items whose thread now ends with Gustavo's reply or that he dismissed in chat (move them to closed_items with the reason).
5. Alerting, to the main chat:
   - NEW open item: alert in the same run — who it's from, what they're asking (quote the gist), and any deadline implied. If the message is time-sensitive (says tonight/today/tomorrow, asks a yes/no scheduling question, or names a price/pickup), mark it URGENT and include a one-tap-ready draft reply for Gustavo's approval when a decision is needed.
   - STILL-OPEN item: re-flag it if 4+ hours have passed since the last alert for it (track last_alerted per item), briefly, with its age. Also make sure every open item is included in the next daily Gmail brief's world — but your own re-flag is the guarantee; do not rely on the brief.
   - If nothing is new and nothing is due for a re-flag: stay silent.
6. NEVER send any message to a buyer/seller from this job. Never close an item on your own judgment that it "doesn't matter" — only Gustavo's reply or his explicit dismissal closes one.
7. Update last_check and per-item alert bookkeeping in the state file, and append a one-line log to ~/memory/<today>.md only when something changed.
