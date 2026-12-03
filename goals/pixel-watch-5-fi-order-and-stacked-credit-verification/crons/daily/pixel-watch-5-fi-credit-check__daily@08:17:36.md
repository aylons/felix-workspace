---
id: pixel-watch-5-fi-credit-check
title: Pixel Watch 5 Fi order + stacked-credit check
enabled: true
owner: goal:pixel-watch-5-fi-order-and-stacked-credit-verification
mode: task
schedule:
  kind: daily
  timezone: America/Chicago
  time: 08:17:36
delivery:
  - chat_id: 1bfd8881-a2c2-4352-88a6-71435fa0418f
metadata:
  tags: [cron:timing-window:3600s]
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.get
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"chat_id":"1bfd8881-a2c2-4352-88a6-71435fa0418f","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Track Gustavo's Google Pixel Watch 5 Fi order through to verified stacked bill credits. Tracked item: goal_6d25f288e96e ("Pixel Watch 5 Fi order and stacked-credit verification").

KNOWN BASELINE (verified 2026-11-20, do not re-report these as news):
- Order GS.0471-4585-4794 confirmed Fri Nov 20, 2026 06:02 CST from Google Fi Wireless (googlefi-noreply@google.com) to aylons@gmail.com. Pixel Watch 5 (45mm) Satin Pyrite / Olive Active Band LTE (Fi), $529.99 financed, $0 shipping, $33.12 tax, Mastercard ••••1792.
- Carrier delivery estimate at order time: Nov 24–25, 2026.
- Promotion details email received Fri Nov 20, 2026 12:02 CST: $529.99 back over 24 monthly credits ($22.09/mo) after activation — terms only, credit NOT yet granted. Already reported to Gustavo; do not re-report it.
- Baseline Fi bill (Oct 22, 2026 statement): Unlimited Essentials $35.00, service credit -$33.30 (the Pixel 11 Pro launch promo, $799/24), taxes/fees $8.58, total $10.28, NO device-financing line. Fi statements arrive by email from Google Payments (payments-noreply@google.com) around the 22nd–23rd of each month with a PDF attachment; his PDFs may render in French.

EACH RUN:
1. Search the aylons@gmail.com Gmail account (account_id 95e329afb1294a1e99dfdd85c39225dc) for new mail since the last stage you can establish from the tracked item's timeline: Google Fi / Google Store order shipment and delivery notices for order GS.0471-4585-4794; any Fi activation or promotion-confirmation email for the Pixel Watch 5 (wording like "you've activated service on Fi" / "you'll be getting monthly bill credits"); and the newest "Your Google Fi monthly statement" email.
2. Compare against the tracked item's timeline (tracking.get goal_6d25f288e96e) so you only act on genuinely new stages.

REPORT to this chat ONLY when a stage changes, and log each stage change with tracking.create_entry on goal_6d25f288e96e:
- Shipped: report tracking/delivery estimate if given.
- Delivered: report delivery; remind Gustavo (once) to activate the watch on his Fi line the same day — activation within 30 days of the shipment-confirmation email is a hard promo requirement, and early activation keeps the watch's 24-month tail shortest.
- Activation/promotion confirmation email received: report it, quoting the credit amount and term it confirms.
- EARLY WARNING (added 2026-11-21, Gustavo asked Felix to keep close tabs on the activation gate specifically): once a delivery notice for the watch has been logged on the tracked item, if 4 days have passed since the delivery date and NO activation/promotion confirmation email has been found, ALERT Gustavo in this chat once: the activation→confirmation step is where Fi promotions commonly fail; ask whether he activated; if he did, advise checking the Fi app promotion tracker and opening a Fi support case while still inside the 30-day window. Log the alert on the tracked item so later runs do not repeat it.
- ALERT if no activation confirmation has appeared by Dec 20, 2026: tell Gustavo the 30-day activation window is closing and ask whether he activated. (Backstop; applies even if no delivery stage was ever logged.)

FINAL VERIFICATION (the point of this watch):
- On the first Fi statement dated after the watch activation, download the statement PDF attachment, extract its text (pdftotext -layout), and check for BOTH: (a) the Pixel 11 Pro service credit still present at -$33.30, and (b) the watch: a device-financing charge of about $22.08 AND a corresponding promo credit of about -$22.09 (or an explicit watch line netting to ~$0). Note the statement total vs the $10.28 baseline.
- If BOTH are present: report success to this chat with the exact lines and the new total, log it on the tracked item, mark the tracked item completed (tracking.set_status, reason: both Fi credits verified stacked on the statement), then remove this cron (cron.remove id pixel-watch-5-fi-credit-check).
- If a post-activation statement is missing either credit, or the total jumped unexpectedly: report the discrepancy to this chat immediately with the exact lines found, log it on the tracked item, and keep this watch running.
- If nothing new has arrived, end silently with no chat message.
