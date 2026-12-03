---
id: jewel-roast-reorder-wed-2026-11-25
title: 'Jewel: place Wed roast order x1, 9–10 AM pickup + cleanup'
enabled: true
owner: goal:jewel-roast-reorder-nov-24-pickup
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-11-25T07:30:00
delivery:
  - chat_id: 7572d76c-cd58-4f7f-a0de-f7346d792d87
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"7572d76c-cd58-4f7f-a0de-f7346d792d87","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Place Gustavo's replacement Jewel-Osco rib roast order on the morning of Wed Nov 25, 2026, and clean up the leftovers from the unpicked Nov 24 order. Gustavo approved this plan on Nov 24 ~21:39 CST and corrected the quantity at 21:40 CST: NEW order, quantity ONE roast, pickup Wed Nov 25, 9–10 AM slot.

Background:
- Nov 24 order #199299761 (1 roast) was never picked up. Jewel's FAQ: orders unclaimed by 20:00 the ready day are cancelled, restocked, and credited to the original payment form. Its order page last showed a final total of $39.23 paid with Jewel-Osco Cash (the weighed roast came in far under the $70.95 estimate). A 16-week Schedule & Save rib-roast subscription created by that order may still be active.
- Weekly ad: Beef Bone-in Rib Roast $6.99/lb through Nov 26, Limit 1.
- Account: Gustavo's ONLY (jewelosco2@aylons.com). Never touch Hiển Anh's account. Sign-in is code-based (email to jewelosco2@aylons.com or SMS to (872) 529-5667); protected code references do NOT work for this site — if a code is needed, message Gustavo in the delivery chat and wait for him to type the digits; do not loop. The saved vault password for this site is STALE (rejected Nov 24) — go straight to code sign-in.

Steps:
1. Sign in as Gustavo (code flow if prompted; ask him for digits via the delivery chat if needed).
2. Check order #199299761's status: if cancelled, confirm whether the $39.23 credit is back in Jewel-Osco Cash (note the account's Cash balance). Report what you find in the final message either way.
3. Check Manage Schedule & Save: if the Nov 24 rib-roast subscription is still active, CANCEL it (only that one). Note: reaching Manage may need a second code — if blocked, note it and continue with the order; flag it in the final message.
4. Build a NEW DriveUp & Go order, store 5343 N Broadway: 1x USDA Choice Beef Rib Roast Bone In (9–11 lb). Pickup slot: TODAY Wed Nov 25, 9–10 AM (if gone, take 10–11 AM and say so).
5. PRICE CHECK: verify the roast rings at the $6.99/lb sale price (≈$69.90 before any discounts). If yes, place the order, paying Jewel-Osco Cash first and the saved Mastercard ••••6874 only for any excess. If the sale price is gone, STOP — do not place the order; message Gustavo with the current price. If Schedule & Save attaches a new subscription, leave it (it gets cancelled after pickup) but note it.
6. On success: message Gustavo with order number, slot, price, total, Cash vs card split, remaining Cash balance if shown, the #199299761 credit status, and subscription status. Log the outcome in ~/memory/2026-11-25.md.
7. Then create a follow-up watch cron (id jewel-pickup3-schedule-save-cancel-2026-11-25, interval 10m starting 08:40 Nov 25, delivering to this same chat) that waits for the picked-up email for the new order and then cancels any rib-roast Schedule & Save subscription created by it, reporting the final charge — same pattern as the Nov 24 watch (job jewel-pickup2-schedule-save-cancel-2026-11-24, now removed). If the new order created no subscription, the watch should just report the final charge after pickup and remove itself.
