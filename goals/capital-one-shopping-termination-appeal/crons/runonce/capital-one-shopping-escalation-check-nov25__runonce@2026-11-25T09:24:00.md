---
id: capital-one-shopping-escalation-check-nov25
title: Capital One Shopping — Claim Notice status check
enabled: true
owner: goal:capital-one-shopping-termination-appeal
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-25T09:24:00
delivery:
  - chat_id: 10ed0725-ca2c-483c-8793-531a1495f5c9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Capital One Shopping case (ticket #1497973): the appeal was DENIED on 2026-11-21 — account stays terminated, all rewards forfeited, boilerplate reply with no findings. A formal Claim Notice under Terms §31.9 has been drafted and is at ~/workspace/capital-one-claim-notice-draft-2026-11-21.md, ready for Gustavo's signature; it is mailed to Capital One Shopping Holdings, LLC, PO Box 269030, Plano, TX 75026-9030, and the 30-day pre-arbitration clock runs from their receipt.

On this run, check with Gustavo in the main chat: has he signed and mailed the Claim Notice yet?
- If yes: ask for (or confirm) the mailing/receipt date, record it in ~/workspace/capital-one-shopping-termination-2026-11-18.md, and tell him the earliest arbitration-filing date (receipt + 30 days). Then set a follow-up for that date.
- If no: surface the draft once, briefly, and note that each day unmailed pushes the arbitration window out by a day. Do not nag beyond this one check.
- Also check Gmail (account aylons@gmail.com, always with explicit --account) for any new mail from help@capitaloneshopping.com since 2026-11-21 and report anything substantive.

Never send anything to Capital One automatically; written-only case, all submissions are Gustavo's own.
