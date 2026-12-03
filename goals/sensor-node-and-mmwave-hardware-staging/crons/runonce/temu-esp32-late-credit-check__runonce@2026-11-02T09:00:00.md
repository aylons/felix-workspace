---
id: temu-esp32-late-credit-check
title: Temu ESP32 order late-delivery $5 credit check
enabled: true
owner: goal:sensor-node-and-mmwave-hardware-staging
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-02T09:00:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
One-off follow-up for Gustavo's Temu order #PO-211-18926820629111842 (placed 2026-10-09 ~16:36 CDT: 3x ESP32-C3 6-packs + INMP441 4-mic pack, ~$40). Temu's confirmation email promised delivery Oct 27-30 (11-14 business days) with a $5.00 credit auto-issued within 48 hours if delivered after Oct 30. This fires once on Nov 2 so the 48h credit window has fully elapsed for any Oct 31 delivery.

EACH RUN (fires once):
1. Search Gmail for Temu shipment/delivery emails for this order (from:transaction.temu.com or temu.com, newer_than:7d, matching order ID PO-211-18926820629111842). Read-only: never send, reply, archive, or delete anything.
2. DELIVERED ON/BEFORE OCT 30: append a one-line note to ~/memory/2026-11-02.md and stay silent (no chat report).
3. DELIVERED AFTER OCT 30: check whether a $5 credit confirmation arrived. Credit confirmed -> note in the memory log, stay silent. Not evidenced -> report to the main chat: the order arrived late, the $5 credit should have auto-issued within 48h — tell Gustavo to check the order page/credit balance.
4. NO DELIVERY EVIDENCE AT ALL: report to the main chat that the order hasn't arrived and the delivery window plus credit window have passed — flag him to check the order status.

Observations go to ~/memory/YYYY-MM-DD.md (daily log), never to MEMORY.md. High signal only: on-time delivery is a reason to stay quiet. This is a runonce job — it fires a single time, then it's done.
