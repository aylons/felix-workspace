---
id: temu-coupon-deadline-guard
title: Temu coupon deadline guard — one shot
enabled: true
owner: goal:temu-q7-robot-consumables-order
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-10-04T21:25:00
metadata:
  originating_chat_context_json: '{"origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
# Temu coupon-deadline guard — one shot, Sunday night Oct 4

**Purpose:** Guard Gustavo's $10-off-$60 Temu coupon (uscpn60, dies tonight 11:59 PM CDT) for the urgent Q7 robot consumables restock. Fire once at 21:25 CDT Sunday Oct 4, decide once, then stop. This schedule does not repeat.

**Context (as of 18:42 CDT today):** The main chat is live on this thread. Gustavo reactivated the full coupon ladder this evening ($9 off $60 and $16 off $80 are back). But his Temu cart's selected subtotal had dropped to $28.36 (handheld sprayer removed, prices fell further since the morning audit), the Q7 consumable kit ($12.41) and 16 dust bags ($14.24) were NOT in the cart — his add attempt didn't go through — and even with both added the subtotal would be $55.01, still short of $60. The assistant's last message (18:42 CDT) asked whether he wants a filler suggestion to clear the $60 threshold; he had not replied yet.

**What to do:** Check whether anything changed since 18:42 CDT Oct 4 — did Gustavo reply in the main chat, get the robot items into the cart, check out, or explicitly say he's skipping tonight? Read the tracked item goal_21d0582bf8bb for the latest state and check the recent conversation for replies.

- If he already replied, placed the order, or said skip/defer: do nothing and stay silent. Quiescent or resolved state is a reason to stay quiet — unchanged state never earns a message.
- If the thread went quiet with no reply and no checkout, and the coupon is still alive: send ONE brief message before 21:30 (his message window closes 21:30): the $10 coupon dies at 11:59 PM tonight; the current path needs the robot items actually in the cart plus roughly $5+ of something he'd buy anyway to clear $60 (per his TOAM filler-pool rule — pre-vetted, non-urgent items at known-reasonable prices); offer to pick the filler. Keep it to one message, no hovering beyond that.

**Do not** place any order, add anything to any cart, or spend money — everything beyond the reminder needs his explicit approval. After this one run, this job is done; if any further follow-up is ever wanted, a new schedule must be created explicitly.
