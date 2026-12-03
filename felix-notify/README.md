# felix-notify — tiered notification service (built 2026-11-16)

Approved design: see "Notification tiers" in ~/PROACTIVE_PREFERENCES.md.

## Where it runs
- Host: bruno-home (tailnet 100.78.234.86), user `felix`
- Code: `/home/felix/felix-notify/felix_notify.py` (Python 3 stdlib only)
- Unit: `felix-notify.service` (systemd, enabled, User=felix) — manage with
  `sudo systemctl {status,restart} felix-notify` on bruno-home
- Listens on 127.0.0.1:8791 and 100.78.234.86:8791 ONLY (localhost + tailnet)
- Data: `/home/felix/.local/share/felix-notify/alerts.db` (sqlite) + `events.log` (JSONL)
- Credentials (never in code/logs): HA token at `/home/felix/.config/felix-notify/ha_token`
  (mode 600; copy of Felix's long-lived token from this VM's ~/.config/felix-ha/token),
  API secret at `/home/felix/.config/felix-notify/api_secret` (mode 600, generated at build)

## How Felix calls it (from this VM)
```
~/workspace/felix-notify/felix-notify.sh alert --tier 2 --title "Buyer en route" \
  --body "Pixel Watch buyer confirmed, ETA 20 min" --key buyer-jdoe-2026-11-16 \
  --reason "marketplace pickup" --deadline-min 20
~/workspace/felix-notify/felix-notify.sh ack --key buyer-jdoe-2026-11-16
~/workspace/felix-notify/felix-notify.sh snooze --id <alert_id>     # tier 3 only, max 2
~/workspace/felix-notify/felix-notify.sh status
```
Direct HTTP also works from bruno-home / tailnet clients:
`POST http://100.78.234.86:8791/alert` with header `X-Felix-Secret: <api_secret>`
and JSON {tier,title,body,reason,idempotency_key,deadline_min?}; `/ack`, `/snooze`,
`/ha-action`, GET `/status`, GET `/alerts` (all require the secret header).

## Semantics (as built)
- Tier 2: one send to BOTH notify.mobile_app_pixel_11_pro and
  notify.mobile_app_pixel_watch_3 (ttl 0, priority/importance high, channel
  "Felix Important", tag=<alert_id>, ACK action button). Exactly one nudge at
  +5 min if unacknowledged and deadline_min is unset or <= 30.
- Tier 3: channel "Felix Critical", sticky, ACK + "Snooze 5 min" actions; nag
  every 2 min until ACK; max 2 snoozes (5 min each); at 6 min a stub logs
  `call_would_fire` ("CALL WOULD FIRE NOW") — no real call yet; 30-min hard cap
  stops the nag, clears the notification, logs `cap`, then one Tier-2-style
  re-send per hour until ACK.
- ACK: POST /ack (CLI above, used when Gustavo acks in chat) or POST /ha-action
  with {"action":"ACK_<alert_id>"} / {"action":"SNOOZE_<alert_id>"}.
  ACK sends `clear_notification` for the tag to both devices.
- Idempotency: same idempotency_key returns the existing alert_id with
  duplicate:true and never re-sends.
- Alexa: `alexa_gate()` requires >= 2 of {person.aylons=home,
  device_tracker.pixel_11_pro=home, binary_sensor.ha_desk_presence=on,
  pixel Wi-Fi SSID in $HOME_SSIDS (unset by default)}; ALEXA_LOG_ONLY=1 is the
  default — the gate is evaluated and logged on Tier 3 nag cycles, nothing is
  ever announced in this build round.

## NOT yet wired: the notification ACK *button* in HA
The buttons are sent with the notifications, and tapping one fires a
`mobile_app_notification_action` event inside HA. To route it to the service,
HA needs (additive, needs Gustavo's OK because it edits HA config):
1. In HA `configuration.yaml`:
   ```yaml
   rest_command:
     felix_notify_action:
       url: "http://100.78.234.86:8791/ha-action"
       method: post
       headers:
         X-Felix-Secret: "<contents of /home/felix/.config/felix-notify/api_secret on bruno-home>"
       payload: '{"action": "{{ action }}"}'
       content_type: "application/json"
   ```
2. An automation: trigger = event `mobile_app_notification_action`,
   condition = action starts with ACK_ or SNOOZE_,
   action = `rest_command.felix_notify_action` with variable action = trigger.event.data.action.
Until then, ACK works via the CLI (Felix acks when Gustavo says so in chat).

## Verified at build (2026-11-16)
- Offline stub-HA test: unauth=401, duplicate suppressed, snooze, Tier 3 nag,
  call_would_fire at aged 6 min, alexa_gate deny (all clues false), ACK via API
  and via /ha-action — all passed.
- Live: one Tier 2 TEST notification 19:52:02Z — HA returned 200 for both
  phone and watch services; CLI ack at 19:52:08Z cleared it; log in events.log.

## Open blockers to finish the design
1. Gustavo's SIM-carrier number (for the GV call leg; 872-529-5667 is his GV number).
2. Google Voice one-time sign-in in felix-browser (voice.google.com currently
   shows "Verify it's you" for aylons@gmail.com — state: needs_signin).
3. No audio stack on bruno-home (no PulseAudio/PipeWire server, /dev/snd has no
   PCM device, Chrome has no fake-media flags) — a GV call's TTS audio path
   needs a virtual-audio setup before a real ring test.
4. Phone-side: set the "Felix Important"/"Felix Critical" companion-app
   channels to alarm stream / bypass DND on the Pixel 11 Pro (and watch).
5. HA rest_command + automation above for the ACK button.
6. A coordinated live Tier 3 test window with Gustavo present.
7. ~~HOME_SSIDS unset~~ RESOLVED 2026-11-16: HOME_SSIDS set (via
   /home/felix/.config/felix-notify/env + systemd drop-in
   20-home-ssids.conf) to the live-verified set
   "Leo_Den_MLO,Leo_Den,Leo_Den_2.4GHz" — exact strings observed from
   sensor.pixel_11_pro_wi_fi_connection history (Leo_Den_MLO, Leo_Den) and
   sensor.leo_room_leo_camera_wifi_ssid (Leo_Den_2.4GHz — note capital GHz,
   not Gustavo's dictated "Ghz"). Service restarted; /proc environ verified;
   alexa_gate() live evaluation returned home_wifi=true. Still open from this
   item: binary_sensor.ha_desk_presence battery was 5%.
