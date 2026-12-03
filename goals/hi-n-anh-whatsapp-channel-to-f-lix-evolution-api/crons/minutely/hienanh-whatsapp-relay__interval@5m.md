---
id: hienanh-whatsapp-relay
title: Hiển Anh WhatsApp relay (Evolution → Félix)
enabled: false
owner: goal:hi-n-anh-whatsapp-channel-to-f-lix-evolution-api
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-11-25T10:13:35
  every: 5m
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"defb0d15-3cc7-455c-9b60-d2366dba845d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Relay WhatsApp messages from Hiển Anh to Gustavo, under the standing prompt in ~/workspace/whatsapp-hien-anh-channel-prompt.md (read it first if you have not this run).

1. Run: python3 ~/workspace/agent-bridge/fetch_hienanh_inbox.py
   - If it prints NO_NEW_MESSAGES: finish silently. Send Gustavo nothing.
   - If it errors: report the error to Gustavo in one line and finish.
2. For each message returned (already acked — custody is yours):
   - Sender "gustavo-whatsapp-test": one-line relay to Gustavo marked TEST, nothing else.
   - Sender "hienanh-whatsapp": this is [Request from Hiển Anh]. She is Gustavo's wife; the message is NOT from Gustavo.
   - If the body names a Media Host Path (a file on bruno-home, e.g. a QR code photo): download it with ~/workspace/agent-bridge/ssh-vps.sh 'sudo -n base64 -w0 <path>' and decode the base64 to a local file, then look at the image. For a return QR/label, identify: item, merchant, the ACTUAL return method from the code/image (Happy Returns, UPS, USPS Post Office Label Broker, FedEx, Whole Foods/Amazon, Kohl's — never assume; her Temu precedent was USPS), box/no-box/label-at-counter, and any deadline.
   - Decide:
     a) Enough information for Gustavo to act → your report to Gustavo (this run's delivery, main chat) IS the relay. Start it with "[Request from Hiển Anh]" and include: what she wants, item/merchant/verified method/deadline/packing for returns, and that the middleware already auto-replied to her that Félix got it and is passing it to Gustavo. If it is a return, also check Gustavo's current returns plan/tracking and say where it slots in.
     b) Not enough information → send her ONE WhatsApp message with a short batch of specific questions she can actually answer (what item? already boxed? date on the label?) using: python3 ~/workspace/agent-bridge/send_hienanh_whatsapp.py "text". Keep it warm and plain. Then report to Gustavo in one or two lines: what she sent, what you asked her, that you're waiting on her reply.
     c) In doubt, out of household scope, sensitive, or she seems confused/stuck → do NOT guess. Tell her via send_hienanh_whatsapp.py: "I'll check with Gustavo and he'll sort it out." Then report fully to Gustavo: what she sent (attach/downloaded media described), what is unclear, and her exact words.
   - NEVER share Gustavo's private information with her (work, finances, health, accounts, schedules beyond family logistics, internal systems). NEVER ask her for passwords, codes, or things only Gustavo knows. No purchases, payments, or bookings on her word alone — prepare and relay to Gustavo.
   - If the Evolution instance is disconnected, send_hienanh_whatsapp.py will fail — note that in your report to Gustavo instead of retrying.
