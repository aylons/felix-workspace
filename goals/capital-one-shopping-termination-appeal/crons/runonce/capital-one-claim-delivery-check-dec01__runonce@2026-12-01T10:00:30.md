---
id: capital-one-claim-delivery-check-dec01
title: Capital One Claim Notice — delivery check and 30-day clock
enabled: true
owner: goal:capital-one-shopping-termination-appeal
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-12-01T10:00:30
delivery:
  - chat_id: 10ed0725-ca2c-483c-8793-531a1495f5c9
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"10ed0725-ca2c-483c-8793-531a1495f5c9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Capital One Shopping case (ticket #1497973): Gustavo mailed the signed §31.9 Claim Notice on Wed 2026-11-25 from the Uptown post office, First-Class + Certified Mail, article number 9589 0710 5270 3699 9197 42, to Capital One Shopping Holdings, LLC, PO Box 269030, Plano, TX 75026-9030. No return receipt was purchased, so the delivery proof is the USPS tracking delivery scan.

On this run:
1. Check USPS tracking for article 9589 0710 5270 3699 9197 42 (usps.com tracking; if the site blocks automated access, report that the check could not be completed rather than guessing).
2. If DELIVERED: record the delivery date in ~/workspace/capital-one-shopping-termination-2026-11-18.md and in the daily log, log it on tracked item goal_f05bd61918e9, compute the earliest arbitration-filing date (delivery date + 30 days), tell Gustavo that date in this chat, and create a one-time follow-up for that date asking whether he wants to file arbitration and/or submit the prepared CFPB and IL Attorney General complaints.
3. If NOT yet delivered: report the current tracking status briefly in this chat and create one follow-up check 3 days out with these same instructions. Do not nag beyond that.
4. Never contact Capital One; this case is written-only and all submissions are Gustavo's own.
