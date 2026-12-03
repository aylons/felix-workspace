# SPEC — LiveIt API: external Google calendar commands

Date: 2026-11-27. Owner: Félix. Implementer: agy (Hydrogen) on bruno-home.
Workdir on the VPS: `/home/aylons/liveit-api-build/` (this spec + `liveit_client.py`
+ `SYNC.md` + `CAPTURE.md` + `config.new.json` + `captures/` + `recon/bundles/core.js`).

## 1. What exists (do not rebuild)

`liveit_client.py` (stdlib only, ~1211 lines) is a working client for LiveIt's
*unofficial* sync backend. There is no official REST API (vendor confirmed).
Verified working against the **new** account (see §2):

- `refresh` — exchanges the Firebase refresh token for an ID token.
- `cloud-status` — `POST /getDeviceSyncData` (backend sync state).
- `add-task` / `add-project` — create entities via `POST /updateData`.
- `drive-status` / `drive-dump` — Google Drive appData (media only for this
  account; **no data.json bundle exists** — do not rely on Drive for text data).

The write path (`create_via_update_data`, line ~895) is the pattern to reuse:

```
POST https://myawesomediary-f0ee7.appspot.com/updateData?uid=<uid>&auth=<Firebase ID token>
Content-Type: application/octet-stream
{"updated": [{"type": 0,
              "item": {"model": {"modelType": "<table>"}, "id": "<entity id>"},
              "dateLastChanged": {"withTzMillis": T, "noTzMillis": T},
              "data": "<entity JSON, compact, stringified>"}],
 "userInfo": null}
```

Acceptance: response `{"entities": {"<table>/<id>": T}}` AND a follow-up
`getDeviceSyncData` echoing the entity in `changes.entities`. Both checks are
already implemented in `create_via_update_data` — reuse it for creates, and
write a delete analogue that applies the same two checks.

## 2. The account (already verified — do not re-derive)

- LiveIt account: **aylons@gmail.com** (Firebase uid
  `dDmpZJUnW7ceh9qKO44uAAO6gdH3`, device id `-P7UltYYv7DAMhRQUoEo`).
  Encryption is OFF, so synced data is readable JSON.
- `config.new.json` in the workdir holds `firebase_api_key`, `refresh_token`,
  `uid`, `device_id`, `google_refresh_token`, `google_access_token`. It is
  mode 600. **Never print any token value.** `refresh` and `cloud-status`
  already pass against it (uid confirmed, userInfo email=aylons@gmail.com).
- Google Calendar integration row (`integrations` table, id `google-calendar`):
  `{"type":0,"accessToken":"<Google OAuth access token>",` +
  `"refreshToken":"<Google OAuth refresh token>",` +
  `"expiresAt":<epoch ms>,"email":"aylons@gmail.com","accountId":null}`.
  This is the token the app uses for Google Calendar API calls. The
  `googleAccountAuthInfo` tokens in `config.new.json` are Drive/profile scope
  ONLY (no calendar scopes) — do **not** use them for calendar API calls.
- Google token refresh: `google_access_token()` in the client already wraps
  the LiveIt broker `POST {BACKEND}/api/integration/refresh-token/google`
  with `{refresh_token, uid}` + Firebase Bearer. It returned 401
  "Missing uid or auth" on 2026-11-26 for the old account — untested for this
  account / this refresh token. Try the broker first with the *integration*
  refresh token; if it 401s, refresh directly at
  `https://oauth2.googleapis.com/token` (grant_type=refresh_token) using the
  app's OAuth client id/secret — extract them from `recon/bundles/core.js`
  (the app's own web client credentials; they are public client-side values,
  not user secrets).

## 3. The data model (ground truth — read the files, do not guess)

External Google calendars are **`dateSchedulers`** entities. Real rows:

- `captures/liveit_new_local.sqlite` — the NEW account's local DB (extracted
  2026-11-27 19:47 CST from the signed-in browser). 29 calendar schedulers.
  Schema: `id, date_created, date_created_no_tz, date_last_changed,
  date_last_changed_no_tz, need_check_sync, schema_, encryption, title,
  state, item_info1, type, source, calendar_id, calendar_description,
  calendar_access_role, calendar_is_deleted, calendar_is_primary, sync,
  starting_date, ...`
- `captures/drive-data-20261126-052156.json` — the OLD account's Drive bundle,
  `tables.dateSchedulers` (18 rows): the same entities in **sync-data
  representation** (key names the `updateData` `data` string must use):
  `id, dateCreated, dateCreatedNoTz, dateLastChanged, dateLastChangedNoTz,
  schema, state, itemInfo1, itemInfo_intValue, type, source, calendarId,
  calendarAccessRole, calendarIsPrimary, sync, startingDate`.
- `captures/local-db-20261126-052156.sqlite` — the old account's local DB.

Scheduler id encoding: the Google calendarId with `.`→`dot`, `@`→`at`,
`#`→`hash`. Examples: `gustavo@aylons.com.br` → `gustavoataylonsdotcomdotbr`;
`c_ff67…@group.calendar.google.com` →
`c_ff67…atgroupdotcalendardotgoogledotcom`.

Fixed values for calendar schedulers: `schema: 7`, `type: 4`, `source: 1`,
`sync: 1` (row) / `true` (inside itemInfo1), `state: {"schema":3,"type":1,
"nextInstanceDate":null,"nextInstanceDate1":null,"span":null}`.
`itemInfo1` is a stringified JSON object; copy a real row's itemInfo1 whole
and substitute only: `title`, `calendarId`, `calendarDescription`,
`calendarAccessRole`, `calendarIsPrimary`, `calendarIsDeleted`,
`calendarOriginalApiData` (stringified Google `calendar#calendarListEntry`),
`swatch` (`{"color":{"value":"#FF"+backgroundColor}}`, e.g. bg `#cabdbf` →
`#FFCABDBF`), `sync: true`. `itemInfo1.type` is 4, `priority` is `{"type":1}`.
`calendarAccessRole`: Google `accessRole` `owner` → `{"type":3}`,
`reader` → `{"type":1}` (verify `writer` from other rows if needed).
`startingDate`: `{"type":0,"date":{"day":D,"month":M,"year":Y},"theme":null,
"block":null,"after":null,"target":null,"days":null,"nonOrDates":null}` —
use the creation date.
`dateCreated`/`dateLastChanged` (+ `NoTz` twins) are epoch millis; the NoTz
twin is the same wall clock at UTC−6 re-interpreted as UTC (see SYNC.md).
`calendarOriginalApiData` is the Google calendarList entry verbatim
(kind/etag/id/summary/timeZone/colorId/backgroundColor/foregroundColor/
selected/accessRole/description/location/hidden/defaultReminders/
conferenceProperties/dataOwner/summaryOverride as present).

The three calendars still failing (verified in the app's Sync issue dialog
2026-11-27 19:50 CST — the authoritative server state):

| title | calendarId | scheduler id |
|---|---|---|
| Routines | `c_ff6733477e5a166230d3315876eeb6b8d58a9a537796dcd2b8407ac3da2cc7f4@group.calendar.google.com` | `c_ff673347…atgroupdotcalendardotgoogledotcom` |
| Garbage | `p0u3pamc86qti28ejp2fe0lbgqp86omj@import.calendar.google.com` | `p0u3pamc86qti28ejp2fe0lbgqp86omjatimportdotcalendardotgoogledotcom` |
| hackerspacesp@gmail.com | `hackerspacesp@gmail.com` | `hackerspacespatgmaildotcom` |

Five others (Calendar, hienanh@aylons.com.br, ❖ Chicago IL USA, Runna,
Argonne) were already removed via the app UI and no longer appear in the
dialog. Do NOT recreate them.

## 4. Commands to implement (in `liveit_client.py`, same style as add-task)

All commands take the global `--config` (default `config.local.json`; tests
use `--config config.new.json`). Every mutating command supports `--dry-run`
(print the exact request body, send nothing). Never print token values.

### 4.1 `calendars list [--db PATH]`

Read the `dateSchedulers` rows with `sync` set from a local SQLite file
(default: the newest `captures/liveit_new_local.sqlite`-style file, or
`--db` explicit). Print one line per calendar: scheduler id, calendarId,
title (from itemInfo1), sync flag. Exit non-zero if the file/table is missing.
This is the offline list; the live server state is the app's Sync dialog.

### 4.2 `calendars check`

For each stored calendarId (from the same SQLite source as list):
`GET https://www.googleapis.com/calendar/v3/users/me/calendarList?showHidden=true&showDeleted=true`
with the integration's Google access token (refresh first if expired — see
§2), and report per calendar: FOUND (with current summary/accessRole) or
MISSING (Google 404 — the calendar is gone or not shared with
aylons@gmail.com). Also list calendarList entries that have NO scheduler
(candidates for a fresh add, matched by summary). This command decides
whether a re-add can possibly work — see §5.

### 4.3 `calendars remove <id-or-title> [--dry-run]`

Delete one `dateSchedulers` entity via `/updateData` with `type: 1`
(Delete; SYNC.md: "order — 0 = Update, 1 = Delete"). Ground the delete
envelope in the app bundle before coding it: grep
`recon/bundles/core.js` for the `EntityUpdateRequest` converter `lqu(...)`
and the Delete serialization — in particular what the `data` field carries
for a delete (empty string vs omitted vs the entity). The wire capture
(`captures/wire-capture-20261126.jsonl`) holds only type-0 examples, so the
bundle is the authority. Reuse the acceptance + echo verification from
`create_via_update_data` (adapted: the server must confirm the deletion in
`entities` and the follow-up `getDeviceSyncData` must echo it). Resolve
`<id-or-title>` against the SQLite list (accept the scheduler id, the
calendarId, or the exact title; refuse ambiguous matches). Print the
server's confirmation; on any non-confirmation, exit non-zero and say so —
never claim a removal that was not confirmed.

### 4.4 `calendars add <calendarId-or-summary> [--dry-run]`

Re-create one `dateSchedulers` entity from the LIVE Google calendarList
entry: fetch the entry (same token path as check), build the entity exactly
as §3 prescribes (copy a real row's itemInfo1 template, fresh
`calendarOriginalApiData`, today's `startingDate`, new
`dateCreated`/`dateLastChanged` = now), then `POST /updateData` type 0 via
`create_via_update_data` with `modelType: "dateSchedulers"` and the encoded
scheduler id. Refuse to create a duplicate when a scheduler for that
calendarId already exists. `--dry-run` prints the full entity JSON.

## 5. The re-add rule (this is the point of the whole build)

The app's error for the three remaining calendars is "Calendar not found on
the server" — Google returns 404 for those calendarIds under the
aylons@gmail.com integration. Re-creating the same scheduler with the same
calendarId only helps if the calendar IS in the live calendarList (stale
stored metadata) or if it exists under a different id (match by summary).
**`calendars add` must therefore refuse when `calendars check` reports the
calendar MISSING, and the operator (Félix) will report that to the user
instead of recreating a doomed scheduler.** A re-add that Google would 404
is not a fix.

## 6. Constraints

- Stdlib only (the client has no dependencies). Keep the existing commands
  untouched and working; keep `--config` handling identical.
- No network call in `--dry-run` except none at all (dry-run prints the
  request that *would* be sent; for `add`, the Google fetch is a read — do
  it, but print the entity instead of posting it).
- Never write tokens to stdout, logs, or any file other than the existing
  config (mode 600). Never commit or copy `config.new.json` anywhere else.
- Timestamps: `withTzMillis`/`noTzMillis` as in §3 (same convention as
  add-task: both = now; the NoTz twin differs only for wall-clock fields —
  follow `build_task_entity`'s convention exactly).
- Self-test (no real deletes/creates — Félix runs those): `calendars list`
  against `captures/liveit_new_local.sqlite` must print the 29 calendars
  including Routines/Garbage/hackerspacesp@gmail.com; `calendars check`
  must run against live Google and classify the three; `calendars remove`
  and `calendars add` must `--dry-run` cleanly and print the exact bodies.
  Report the full self-test output.

## 7. Deliverable

Modified `liveit_client.py` in the workdir + a short build note appended to
this spec file (what was implemented, the delete-envelope grounding found in
core.js, the `calendars check` result for the three calendars, and the
self-test output). Do NOT run any real remove/add.


## 8. Build Note (2026-11-28)

### What was implemented
Added the four `calendars` subcommands and supporting helpers to `liveit_client.py` (stdlib only, no tokens printed):
- `encode_scheduler_id`, `_resolve_calendars_db`, `_open_calendars_db`, `_load_calendar_schedulers`, `_load_template_item_info1`
- `calendar_access_token` (reads `integrations` row `google-calendar` from SQLite, never using the Drive-only `google_access_token` in config; refreshes via `POST /api/integration/refresh-token/google` if expired)
- `fetch_google_calendar_list` (paginated `GET /calendar/v3/users/me/calendarList?showHidden=true&showDeleted=true`)
- `build_calendar_scheduler_entity` (builds `dateSchedulers` sync-data entity using a real row's `item_info1` template, `schema: 7`, `type: 4`, `source: 1`, `sync: true`, `calendarAccessRole` mapping `freeBusyReader:0, reader:1, writer:2, owner:3`)
- `delete_via_update_data` (sends `type: 1` delete to `/updateData` and verifies both `entities` acceptance and `getDeviceSyncData` echo)
- `cmd_calendars_list`, `cmd_calendars_check`, `cmd_calendars_remove`, `cmd_calendars_add` (with `--dry-run` on mutating commands, refusal of MISSING or duplicate calendars on `add`, and ambiguity/missing checks on `remove`).

### Delete-envelope grounding (`recon/bundles/core.js`)
In `recon/bundles/core.js`:
- `lqu(t)` constructs `EntityUpdateRequestSerializable` (`oqu(type, item, dateLastChanged, data)`):
  - For updates (`t instanceof l9n`): `new oqu(0, MCu(Ats(t.euf_1)), Mbu(t.fuf_1), i)` (`type = 0`, `data` = serialized entity string).
  - For deletes (`t instanceof c9n`): `new oqu(1, MCu(t.muf_1), Mbu(t.nuf_1))` (`type = 1`, `data` defaults to `null`).
- The serializer `_qu.m2od` writes `type`, `item`, `dateLastChanged`, and conditionally writes `data` only if `(s.wz(i,3) || null != n.q2od_1)`. Since `data` is `null` and `encodeDefaults` is false, **`"data"` is omitted** from the JSON object on a `type: 1` delete.

### `calendars check` result for the three failing calendars
All 29 stored `sync=1` schedulers in `captures/liveit_new_local.sqlite` were checked against live Google `calendarList` (26 entries, 0 untracked candidates). 26 were `FOUND`, and the exact 3 failing calendars were classified `MISSING`:
- `Routines` (`c_ff6733477e5a166230d3315876eeb6b8d58a9a537796dcd2b8407ac3da2cc7f4@group.calendar.google.com`) — `MISSING`
- `hackerspacesp@gmail.com` (`hackerspacesp@gmail.com`) — `MISSING`
- `Garbage` (`p0u3pamc86qti28ejp2fe0lbgqp86omj@import.calendar.google.com`) — `MISSING`

### Self-test output (dry-run only; no real remove/add executed)
- `python3 liveit_client.py --config config.new.json calendars list --db captures/liveit_new_local.sqlite`: exit `0`, printed 29 `sync=1` schedulers including `Routines`, `Garbage`, and `hackerspacesp@gmail.com`.
- `python3 liveit_client.py --config config.new.json calendars check`: exit `0`, checked 29 schedulers against 26 live `calendarList` entries (`26 FOUND`, `3 MISSING`, `0 CANDIDATE`).
- `python3 liveit_client.py --config config.new.json calendars remove Routines --dry-run`: exit `0`, printed `type: 1` delete envelope for `dateSchedulers/c_ff6733477e5a166230d3315876eeb6b8d58a9a537796dcd2b8407ac3da2cc7f4atgroupdotcalendardotgoogledotcom` with `data` omitted.
- `python3 liveit_client.py --config config.new.json calendars add Routines --dry-run`: exit `1`, printed `Refusing to add: 'Routines' is MISSING from live Google calendarList (would 404).`
- `python3 liveit_client.py --config config.new.json calendars add "O Politécnico" --dry-run`: exit `1`, printed `Refusing to add duplicate: scheduler already exists for calendarId=1dt8fbvj20le4mbh1r9672f3tc@group.calendar.google.com (id=1dt8fbvj20le4mbh1r9672f3tcatgroupdotcalendardotgoogledotcom).`
- `python3 liveit_client.py --config config.new.json cloud-status`: exit `0` (`remoteDatabaseSchema: 31`, `pending server changes: 400 entit(ies)`).
