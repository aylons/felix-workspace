---
id: router-wol-setup-reminder
title: Set up Wake-on-LAN on the bench router
enabled: true
owner: goal:packard-bell-lab-satellite-outpost-computer
mode: task
schedule:
  kind: runonce
  timezone: America/Chicago
  at: 2026-12-04T08:16:41
delivery:
  - chat_id: 2b7eb214-38c8-4794-9806-8810e7257700
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"2b7eb214-38c8-4794-9806-8810e7257700","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Remind Gustavo: this morning is the router Wake-on-LAN setup for barradopirai (the Packard Bell bench satellite at Argonne, which he powered off by mistake on Dec 3 and which cannot be woken through the tunnel because the GL.iNet does not relay tunneled broadcasts).

First, quickly check whether barradopirai is still offline (tailnet status / SSH to 100.88.193.117 via the usual butanta path). Tailor the reminder:
- If it is still off (expected): the setup below doubles as the fix — the test wake should bring it back.
- If it is somehow already on: frame the reminder as installing the tool now so the next power-off is recoverable remotely.

The steps for Gustavo (he does them from home; the router's SSH at 192.168.8.1 was verified reachable through the tailnet/WireGuard path on Dec 3):
1. ssh root@192.168.8.1 (password = the router's admin-panel password)
2. opkg update && opkg install etherwake
3. printf '#!/bin/sh\netherwake -i br-lan 00:1d:60:48:56:df\n' > /root/wake-barradopirai.sh && chmod +x /root/wake-barradopirai.sh
4. Run /root/wake-barradopirai.sh and give the laptop ~3 minutes to boot; Félix can confirm from the tailnet when he says it's run.

Notes: the package survives router reboots but a router firmware upgrade wipes it (re-run step 2 then). If the opkg install errors, he should send Félix the error text. Log the reminder's delivery on the goal timeline (tracking.create_entry on goal_67a0379dd72d).
