---
id: myq-craigslist-repost-monday
title: Repost myQ Craigslist ad (Monday Oct 12)
enabled: true
owner: goal:sell-myq-smart-garage-control-kit
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-12T09:00:00
timeout_secs: 7200
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.get
  - connector: gmail
    method: users.messages.list
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Repost Gustavo's myQ Smart Garage Control kit ad on Craigslist Chicago. Gustavo explicitly approved this repost on Sun 2026-10-11 ("Repost the myQ ad on Craigslist Monday") — this job is the authorized execution of that decision.

Ad details (verbatim from the original live post, 2026-10-02, post 7976564433):
- Title: "myQ Smart Garage Control Kit (Hub + Door Sensor)"
- Price: $20, condition: good (used_good), category: Electronics
- Location: Uptown Chicago, local pickup only
- Contact: Craigslist chat only (no phone number)
- Description: Chamberlain myQ Smart Garage Control kit (MYQ-G0401 hub + door sensor). Worked when removed. Will be factory-reset and removed from the myQ account before pickup. Local pickup in Uptown Chicago.
- Photos: ~/workspace/user/files/77_0_dgqa.jpg (white hub) and ~/workspace/user/files/78_1_j5nu.jpg (black door sensor). Attach both via the browser task's file grant.

Steps:
1. First check the old ad state: https://www.craigslist.org/view/d/chicago-myq-smart-garage-control-kit/w3TzTY8rN7BcUQd9GCyTtj — if it is still live, expire it via the Craigslist manage/delete email link before reposting (avoids a duplicate flag).
2. Post the new ad with browser.spawn_task on craigslist.org Chicago (for sale > electronics), filling through submission to the email-verification stage. The verification email goes to craigslist@aylons.com.
3. Read Gmail for the Craigslist verification email, extract the publish link, and visit it in the browser to complete the publish (the publish click is part of Gustavo's approved repost).
4. Verify the new ad is live and report the live URL back to the main chat. Log the new post ID/URL in ~/memory/2026-10-12.md.

Read-only otherwise: no seller contact, no purchases, no other changes. If the publish hits a CAPTCHA or block, stop and report the blocker to the main chat with the verification email details so Gustavo can tap the link himself.
