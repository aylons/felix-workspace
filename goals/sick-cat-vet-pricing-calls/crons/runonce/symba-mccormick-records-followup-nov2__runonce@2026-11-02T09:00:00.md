---
id: symba-mccormick-records-followup-nov2
title: Symba McCormick records — follow-up check (mcah8260)
enabled: true
owner: goal:sick-cat-vet-pricing-calls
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
    method: users.messages.get
  - connector: gmail
    method: users.messages.list
  - connector: gmail
    method: users.messages.send
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"392638be-c75d-4afc-aa1c-b2ed856c88d5"}'
  presentation_locale: en-US
---
TASK: Follow up on Symba's McCormick Animal Hospital records hunt.

BACKGROUND
- McCormick Animal Hospital (Skokie) has closed. Oz Animal Hospital confirmed on Oct 27 that it does NOT hold McCormick's records; Oz pointed to mcah8260@sbcglobal.net as an address to try for records, and also suggested asking the Illinois State Veterinary Medical Association (ISVMA) where the records were transferred.
- On Wed Oct 28, Felix emailed mcah8260@sbcglobal.net from gustavo@aylons.com.br (message 1a18335ede3a5876) requesting Symba's complete records (vaccination history, lab results, treatments) be emailed to vet@aylons.com. Owner: Gustavo Bruno, 4935 N Kenmore Ave, Chicago, IL 60640, phone +1 872-529-5667. Cat's name is spelled Symba (with a Y).

STEPS
1. Search BOTH Gmail accounts for any reply from mcah8260@sbcglobal.net, or any delivery of Symba's records, received since Oct 28: aylons@gmail.com (account 95e329afb1294a1e99dfdd85c39225dc — vet@aylons.com forwards into it) and gustavo@aylons.com.br (account 67231a9b8bbf4029a958e29e762ed1bd).
2. If the records arrived: tell Gustavo in the main chat what arrived (sender, date, what they cover — vaccination history, labs, treatments), and log an entry on tracked item goal_9122d3153f6c. Done.
3. If a reply arrived WITHOUT records (e.g. they don't hold them, or they name another custodian): report the reply's substance to Gustavo in the main chat, including any next lead named. Do NOT email anyone new without his approval. Log an entry on goal_9122d3153f6c.
4. If there is NO reply at all: send ONE short, polite nudge to mcah8260@sbcglobal.net from gustavo@aylons.com.br, referencing the Oct 28 request for Symba's complete McCormick records (records to vet@aylons.com). Then tell Gustavo in the main chat that the nudge was sent, and include a ready-to-send draft email to the Illinois State Veterinary Medical Association asking where McCormick Animal Hospital's patient records were transferred — for his approval; do NOT send anything to ISVMA. Log an entry on goal_9122d3153f6c.
