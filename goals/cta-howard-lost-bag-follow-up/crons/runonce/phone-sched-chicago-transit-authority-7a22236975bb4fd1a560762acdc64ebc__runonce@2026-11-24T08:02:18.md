---
id: phone-sched-chicago-transit-authority-7a22236975bb4fd1a560762acdc64ebc
title: Call Chicago Transit Authority
enabled: true
owner: goal:cta-howard-lost-bag-follow-up
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-24T14:02:18Z
timeout_secs: 8100
delivery:
  - chat_id: 87d73518-c89d-4d70-a799-cc32097d0a88
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"87d73518-c89d-4d70-a799-cc32097d0a88","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Invoke `phone.place_call` exactly once with this frozen JSON argument object: {"contact_number":"+18725295667","context":"Menu path: 5 lost and found, then 2 rail, then 1 Red Line, then 1 Howard terminal. Bag lost Sat Nov 21 night on a Howard-bound Red Line train, first or second car. Contents: Ghost Blitz and Exploding Kittens board games plus a takeout box of chicken legs (the food is not worth asking about). No reference number exists for the report. Staff advised this 08:00 check-back on the previous call.","counterparty":"Chicago Transit Authority","executor":"ai_assistant","from_scheduled":"phone-sched-chicago-transit-authority-7a22236975bb4fd1a560762acdc64ebc","goal":"Ask the Red Line Howard terminal lost and found whether the grey Costco insulated bag registered on Mon Nov 23 under Gustavo Bruno has been turned in, and also ask separately about the two board games that were inside it — Ghost Blitz (Geister Blitz) and Exploding Kittens — in case the games were turned in on their own without the bag. If any item has been found, get where and when to claim it and what ID is needed; if nothing has, confirm the registration is still on file and ask when to check again. Accept a callback offer instead of holding.","purpose":"CTA lost bag and games check-back","represented_name":"Gustavo Bruno","to":"+18889687282","voice_style":"male"}
After it completes, report the supported summary and exact transcript link when present. Do not retry, alter the arguments, or place another call.
