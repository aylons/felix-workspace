---
id: phone-sched-amc-river-east-21-chicago-3f404556f5ac42c4b2268fd58c416471
title: Call AMC River East 21, Chicago
enabled: true
owner: goal:cat-in-the-hat-sensory-screening-tickets
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-28T22:27:19Z
timeout_secs: 8100
delivery:
  - chat_id: 52194b8b-9d2d-44cc-a012-8030e242b0aa
metadata:
  originating_chat_context_json: '{"chat_id":"52194b8b-9d2d-44cc-a012-8030e242b0aa","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Invoke `phone.place_call` exactly once with this frozen JSON argument object: {"contact_number":"+18725295667","context":"Confirmation #: 0205104016. Booking email: gustavo@aylons.com. Booking: The Cat in the Hat — Sensory Friendly Screening, AMC River East 21, Saturday November 14, 2026, 10:00 AM, Auditorium 15, 2 Adult + 1 Child. Current seats D1, D2, D3; requested seats E4, E5, E6 (available online). Tickets were paid with AMC exchange vouchers plus a $9.04 online fee, which is why cancelling is not acceptable. Caller states he is calling on behalf of Gustavo Bruno.","counterparty":"AMC River East 21, Chicago","executor":"ai_assistant","from_scheduled":"phone-sched-amc-river-east-21-chicago-3f404556f5ac42c4b2268fd58c416471","goal":"Ask theatre staff to move the seats on the existing booking from D1-D3 to E4-E6 on the SAME confirmation, without cancelling, refunding, or rebooking; if staff say a move requires cancelling/rebooking or any charge, decline, keep D1-D3, and report exactly what they said.","handoff_condition":"theatre staff require speaking with Gustavo Bruno directly to authorize the seat change","purpose":"Move AMC booking seats","represented_name":"Gustavo Bruno","to":"+13125960333","voice_style":"male"}
After it completes, report the supported summary and exact transcript link when present. Do not retry, alter the arguments, or place another call.
