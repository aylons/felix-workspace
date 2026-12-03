---
id: daycare-grocery-list-watch
title: Daycare grocery list watch
enabled: false
owner: goal:daycare-class-grocery-list-watch
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 08:24:00
timeout_secs: 3600
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Daily watch for Jena's daycare class grocery-list email (owner: Gustavo's "Daycare class grocery list watch" tracked item, goal_94304a4daace). Gustavo expects the email from Jena at American Montessori Academy in ~2 weeks (as of 2026-10-05).

EACH RUN:
1. Search Gmail for the list email. Try queries like: `from:amaschools.com (grocery OR groceries OR "shopping list" OR snack OR snacks) newer_than:3d`, and `from:jmaldo` if a Jena Maldonado address appears. Read only matching candidates (triage first, then read the full body of the real hit). Jena's exact address is unknown — match on amaschools.com sender + grocery/snack-list content, not on a guessed address.
2. NO MATCH: append a one-line note to ~/memory/YYYY-MM-DD.md and stay silent (no chat report). If today's date is past 2026-11-02 and the email never arrived, report once to the main chat that the expected list is overdue, then disable this job.
3. MATCH FOUND — do the full distillation (this is the payoff; take the time to do it well):
   a. Extract every item on the school's list exactly as written (brand names, quantities, pack sizes).
   b. For EACH item: identify what the product actually is in plain words (Gustavo won't know some brands — e.g. "Ritz Crackers: savory round butter crackers"), then name the Aldi equivalent with Aldi's actual store-brand name (e.g. Savoritz, Clancy's, Millville, Simply Nature). If Aldi has no equivalent, say so and name the next-best option (Jewel-Osco, then Walmart/Amazon delivery — Costco rarely works for these quantities, don't recommend it).
   c. Price-check the odd items on Walmart (browser search / shopping skill, read-only — never buy): build a short Walmart price list so he can see what's actually worth getting at Aldi vs delivered.
   d. Flag: items with no good Aldi/Jewel equivalent; items cheaper at Walmart despite an Aldi option; any allergy constraints stated in the email (default to nut-free-safe picks and say so explicitly); class size / quantity scaling if stated.
   e. Deliver the distilled brief to the main chat: item-by-item (school brand → what it is → Aldi equivalent + Aldi brand name), then the Walmart price list for the odd ones, then the flags. Keep it scannable — he shops from his phone.
4. AFTER DELIVERING the brief: disable this cron (cron.update id daycare-grocery-list-watch, enabled false) and close the tracked item with tracking.set_status goal_94304a4daace → completed, reason "Grocery list email arrived and distilled brief delivered." Do not keep polling afterward.

Observations go to ~/memory/YYYY-MM-DD.md (daily log), never to MEMORY.md. Read-only on Gmail: never send, reply, archive, or delete anything.
