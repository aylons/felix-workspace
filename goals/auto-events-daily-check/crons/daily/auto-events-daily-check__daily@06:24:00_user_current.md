---
id: auto-events-daily-check
title: Auto Events daily check (Spark's finds)
enabled: true
owner: goal:auto-events-daily-check
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 06:24:00
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  tags: [cron:flexible-time]
  predicted_connector_permissions:
  - connector: google_calendar
    method: calendar.events.list
  originating_chat_context_json: '{"chat_id":"d5d1e366-1481-4c50-9112-eb0f390cac18","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
Daily check of the "Auto events" calendar — the calendar Gemini Spark posts interesting finds to (mostly local free family events). This is a READ-ONLY watch: never edit, delete, or create events on it.

HOW: Use the Google Calendar CLI (/opt/hatch/bin/hatch_gws_cli calendar) with account 22b5900ba4da4c58a6e238b34205c12d (aylons@gmail.com), calendar ID bcd9a19a7e2841f1a27f3cd8e384fa036f645cbb08bcc1a242ffb97bd2902032@group.calendar.google.com. List events from today (America/Chicago) through 14 days ahead, singleEvents, ordered by start time.

STATE: Keep seen event IDs in ~/workspace/auto-events-watch-state.json (create if missing). An event is NEW if its ID is not in the state file; after checking, add all listed IDs to the state file.

REPORT to the main chat ONLY if there is something worth surfacing:
- Any event happening TODAY (or tomorrow, if it needs advance reservation) — lead with these.
- Any NEW event in the 14-day window not previously reported — one line each: date/time, what it is, and any reservation/fee note from its description.
- If nothing is today/tomorrow and there are no new events, stay silent — send no message.

PRESENTATION (Gustavo, 2026-11-04): these entries are NOT tentative leads — Spark's posts are practical, concrete options for Gustavo to digest and pick from. Present them plainly as a menu of options with the practical details up front (date/time, reservation needed, fees). Do not hedge them as unverified/tentative or bury them in caveats.

Keep the report compact. Family context: Gustavo, his wife Hien Anh, and 3-year-old Leo; temperatures in Celsius if any appear. Do not act on events (no bookings or reservations) — surfacing only.
