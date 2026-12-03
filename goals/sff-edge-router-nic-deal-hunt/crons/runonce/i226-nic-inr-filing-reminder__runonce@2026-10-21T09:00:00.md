---
id: i226-nic-inr-filing-reminder
title: 'Reminder: i226 NIC eBay INR case eligible Wed Oct 21 (if not arrived)'
enabled: true
owner: goal:sff-edge-router-nic-deal-hunt
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-21T09:00:00
metadata:
  originating_chat_context_json: '{"origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
One-time conditional nudge for Gustavo about the ovolink dual-port i226 NIC (the $40 eBay half of his SFF edge-router build; eBay item 198436490193, shipping via UniUni, tracking stalled, estimated delivery Tue Oct 20).

Context: on Sun Oct 19 Gustavo confirmed he understands the eBay Item Not Received (INR) process and wants to file if the card doesn't arrive. eBay lets him open the INR case ONE DAY AFTER THE LATEST ESTIMATED DELIVERY DATE — currently that means Wed Oct 21 (30-day filing window from that date).

When this fires Wednesday morning:
1. Check the conversation for any mention that the NIC arrived Mon/Tue. If it arrived, stay silent — nothing to do.
2. If it has NOT arrived: before telling him to file, note the critical caveat — eligibility keys off the LATEST estimated delivery date on the eBay order. If UniUni/eBay moved the estimate past Oct 20, filing Wednesday is premature; he must wait until one day after the NEW estimate. Tell him to glance at the order's current estimate first.
3. If the estimate still says Oct 20 (or earlier) and nothing arrived: nudge him to file the INR case today from the PURCHASING eBay account (the case lives with that account). Remind him of the tail: seller gets 3 business days to respond, then he must click "ask eBay to step in" himself (escalation opens ~Tue Oct 27) — the refund is not automatic after their silence. eBay then rules on live tracking within 24–48h.

Keep it to one brief conditional message with the escape hatch (if it landed, ignore). Do not re-explain the whole INR process — he got the full walkthrough on Oct 19. This reminder is one-shot; it must not repeat.
