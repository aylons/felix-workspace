# Calendar Clash Attribution Check

## Attribute before you flag

- Pull each candidate event with its calendar id and calendar name before you call anything a clash.

- Treat a merged agenda view as unproven until every event in it is attributed to a calendar.

- Record the attribution in your working notes as event, calendar id, and whose calendar it is.

## Decide whose availability counts

- Count only events on the user's own calendars toward the user's availability.

- Exclude calendars shared with the user and imported feeds from other people, even when they appear in the same agenda view.

- Treat an event on someone else's calendar as relevant only when the user is a named attendee or the activity is explicitly shared, and say that basis when you raise it.

## Reclaim.ai mirrors are not events

- Gustavo uses Reclaim.ai. It mirrors his personal-calendar events onto a calendar named "AyloNs Hazzud" as opaque busy blocks titled "🏠 Personal Commitment" (notes: "This event was created by Reclaim") and also duplicates ordinary events there (e.g. the same birthday in French).

- A Personal Commitment block is a mirror of one of his own events at that same time — never a separate commitment and never a clash. If a block exactly overlaps a known appointment, assume it mirrors that appointment until proven otherwise.

- Device calendar views include this calendar; Google Calendar API listing may not show it under the same name — check the device calendar (calendar.search) before declaring any clash final.

## Present the result

- Name the calendar each remaining clash belongs to when you report a clash.

- Say which calendars you excluded and why, in one short line, when an excluded event sits near the time in question.

- Ask the user before rescheduling anything when attribution is unclear, rather than flagging a clash you have not proven.

## Available connectors

- [Google Calendar](/opt/hatch/connectors/google_calendar/CONNECTOR.md) for the user's Google calendars, their ids, and the events on each one.

- [Outlook Calendar](/opt/hatch/connectors/outlook_calendar/CONNECTOR.md) for the user's Outlook calendars and their events.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the single calendar that holds the new appointment first, then widen to other owned calendars only if that check is clean.

- Prefer the calendar list view over a merged agenda when the two disagree about ownership.
