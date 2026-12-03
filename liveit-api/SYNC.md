# LiveIt — where the TEXT data actually syncs

Date: 2026-11-26 (America/Chicago) · Account: gustavo@aylons.com.br,
uid `I7riKX8KIGU30Pz9WellsuV3m6P2`, premium · Scope: read-only probes and
network observation only. No backend writes were performed and nothing
was created or edited in the app UI.

## Verdict

**Text data syncs through LiveIt's own first-party backend over HTTPS —
not through Firebase RTDB, and not through Google Drive.**

- Host: `https://myawesomediary-f0ee7.appspot.com` (China mirror:
  `https://api-cn.liveit.me/api`)
- The sync is a small RPC-style API of named endpoints ("PostEndPoint"s
  in the Kotlin core), each called as:

  ```
  POST <base>/<endpointName>?uid=<Firebase uid>&auth=<Firebase ID token>
  Content-Type: application/json
  ```

  The URL is built in core.js by `s9n(...)`: `Ve.s62() + "/" +
  endpointName + "?uid=…&auth=…"` (quoted in §3).
- Auth is the Firebase ID token (from the refresh-token exchange the
  client already performs), passed as the `auth` query parameter.
- Drive appData holds **media assets only** (photos/videos; the local
  `assets` table carries `drive_id` / `remote_storage_id` columns).
  RTDB `/users/<uid>` is empty for this account. The server-side store
  behind the backend is not client-visible (no firebaseio/firestore
  traffic occurs during sync at all).

## The sync protocol (observed live, 2026-11-26)

On page load / sync, the signed-in web app made exactly these backend
calls (CDP capture on the felix-browser tab; two reloads, same result):

1. `POST /getDeviceSyncData?uid=…&auth=…` → 200
   - Request body (`DeviceInfoSerializable`):
     `{id, databaseSchema: 31, model, manufacturer, platform: {type: 2},
       os: "Linux-undefined", appVersion: "10.5.36", appVersionInt: 712}`
     (`id` is the per-device record id, also stored locally as
     `device-<uid>` in `preference_files`.)
   - Response (`DeviceSyncDataSerializable`, 959 bytes in our capture):
     `{serverTime: {withTzMillis, noTzMillis},
       changes: {entities: […], nextPage: null},
       backupFiles: […], userInfo: {…},
       maxSchema: 31, remoteDatabaseSchema: 31, latestSchema: 33}`
   - In our captures `changes.entities` was **empty (0)** and
     `backupFiles` was **empty (0)** — this device was fully caught up.
     `changes` is the server→device channel: entity changes made on
     *other* devices arrive here, paged via `nextPage`.
     `backupFiles` entries are `DownloadableBackupFileSerializable`
     `{zipName, extractedName, entityCount, link}` — the bootstrap
     channel for a fresh device.
   - `userInfo` (17 keys) includes `encryptionEnabled: false`,
     `passphraseEncryptedKey: null`, `provider: 0` — payloads for this
     account are **plaintext**, no E2E passphrase layer.
2. `POST /updateDeviceSyncInfo?uid=…&auth=…` → 200, empty body
   - Request (`UpdateDeviceSyncInfoRequestSerializable`):
     `{device: {…}, lastSyncServerTime: {…}}` — post-sync bookkeeping.
3. `GET /subscriptionInfo?uid=…&appVersion=…` → 200 `{subscriptions: [1], uid}`
   and `GET /appInfo` → 200 (version/launch config). Not data sync.

No requests to `*.firebaseio.com` or Drive `files` endpoints occurred
during load/sync. (Google Calendar list/events calls also occur — that
is the calendar integration, unrelated to LiveIt data sync.)

**When local changes exist**, the third leg (not observed live — see
Unknowns) is the `updateData` PostEndPoint, reconstructed from the
bundle in §3.

## Evidence by hypothesis

### H1 — RTDB at a non-`/users` root: RULED OUT (for this token)

With a fresh Firebase ID token for Gustavo's uid (securetoken exchange
verified, `user_id` == uid):

| GET (shallow=true) | Result |
|---|---|
| `/<uid>_schema11.json` | **401** `{"error":"Permission denied"}` |
| `/<uid>.json` | **401** Permission denied |
| `/databases/<uid>_schema11.json` | **401** Permission denied |
| `/.json` (root) | **401** Permission denied |
| `/<uid>_schema11.json` (full, non-shallow) | **401** Permission denied |
| `/users/<uid>.json` (from earlier work) | 200, **null** (empty) |

RTDB rules grant this user exactly one readable path — `/users/<own
uid>` — and it is empty. If the app stored text at a sibling root,
the owner's token would be able to read it; it cannot. Combined with
the total absence of firebaseio traffic during a live sync, RTDB is
not the text-sync transport for this account.

Bundle side: `_schema11` is a **local-only** name. The only two hits in
core.js are the local DB file constructor, verbatim:

```js
function Voa(t){return new xaa("database/"+t.j2qm_1+"_schema11.jpg")}
… LocalDatabaseSqlJSImpl … deleteDatabaseFiles … new xaa("database/"+t+"_schema11.jpg")
```

i.e. the on-device SQL.js database file is named
`database/<uid>_schema11.jpg`. There is no remote use of the name, and
no other Firebase database host exists in either bundle (the only
firebaseio URLs in core.js are
`https://myawesomediary-f0ee7.firebaseio.com` and `…/users/`).

### H2 — the appspot call: IDENTIFIED

It is `POST /getDeviceSyncData?uid=…&auth=…` (plus
`updateDeviceSyncInfo`, `subscriptionInfo`, `appInfo` above). The
appspot host is LiveIt's sync backend, not merely an OAuth broker as
the first recon assumed. The full appspot `/api/…` surface in the
bundle remains only the integration/pCloud/attribution set
(`/api/integration/exchange-code`, `/api/integration/refresh-token`,
`/api/proxy/pcloud/*`, `/api/attribution/capture`) — the sync endpoints
live at the host **root**, without the `/api` prefix.

### H3 — bundle forensics

- PostEndPoint registry in core.js (class `Backend`, type `PostEndPoint`):
  `Login`, `LinkAnonymous`, `GetDeviceSyncData`, `UpdateData`,
  `UpdateDeviceSyncInfo`, `UpdateUserInfo`, `DeleteNewUser`, …
  Verbatim definitions:

  ```js
  function P0n(){s_=this,H0n.call(this,Lia("getDeviceSyncData"),xkt.h1f(),emu().h1f())}
  function N0n(){e_=this,H0n.call(this,Lia("updateData"),N0u().h1f(),H0u().h1f())}
  function M0n(){r_=this,H0n.call(this,Lia("updateDeviceSyncInfo"),dEt.h1f(),Wfi())}
  ```

- URL builder, verbatim (this is the whole addressing scheme):

  ```js
  function s9n(t,n,i,s){…var _=Ve.s62(),u=t.naf().iue(),a=r.r2();
    return _+"/"+u+"?"+OPt(a,"&",…,function(t){return t+"="+SFt(YRt(h.q2(t)))})}
  // with the parameter map built as tea([dRt("uid",n), dRt("auth",i)])
  // and Ve.s62() = "https://myawesomediary-f0ee7.appspot.com"
  //             (or "https://api-cn.liveit.me/api" in China mode)
  ```

- Serializers (field lists quoted from core.js):
  - `DeviceInfoSerializable`: `id, databaseSchema, model, manufacturer,
    platform, os, appVersion, appVersionInt` — matches the captured
    request body key-for-key.
  - `DeviceSyncDataSerializable`: `serverTime, backupFiles, changes,
    userInfo, maxSchema, remoteDatabaseSchema, latestSchema` — matches
    the captured response key-for-key.
  - `UpdateServerDataRequestSerializable` (the `updateData` request):
    **`updated`, `userInfo`**.
  - `UpdateServerDataResultSerializable` (its response):
    `entities`, `userInfo`.
  - `EntityUpdateRequestSerializable` (element of `updated`):
    **`type`, `item`, `dateLastChanged`, `data`** — where `item` is
    `"<table>/<entityId>"` (e.g. `"tasks/<id>"`, `"entries/<id>"`) and
    `data` is the entity's full JSON as a string. This is the same
    record shape as the local backup-bundle lines
    (`{item, time, dateLastChanged, data}` — the bundle's own log
    string: `"SyncTextData getChangesFromBackupLink: lines: …"`), and
    entity ids are Firebase-style push ids (`-ObR…`, `-P7K…`).
  - Sync flow class names in the Dart bundle: `SyncTextData run: got N
    entities from querying`, `SyncTextData run: from backup: …`,
    `SyncUserInfoAndDataNew run: got syncData, remoteDatabaseSchema: …`.
  - The RTDB code path (`…firebaseio.com/users/"+uid`, URL builder
    `root+"/"+path+".json?auth="+token`) exists in the bundle but is
    not exercised by this account — a legacy/alternate transport.

- Backup zip: `LiveIt-backup-<date>.zip` is produced by the in-app
  backup/export flow (bundle: `ium_1 = "LiveIt-backup-" + date +
  ".zip"`, a `BackupAndRestore` component with Day One / Journey
  foreign-import parsers). Server-side, backup zips are *consumed* via
  `getDeviceSyncData`'s `backupFiles[].link` (device bootstrap). The
  browser-local `cache/backup_<uid>_<id>.zip` seen earlier is the
  local cache of that mechanism. No bundle evidence of the zip being
  uploaded to Drive/RTDB; if a full backup is uploaded anywhere, it is
  to the same appspot backend (unverified — see Unknowns).

### H4 — the second uid: DENIED, as expected

`GET /users/dDmpZJUnW7ceh9qKO44uAAO6gdH3.json?shallow=true` with
Gustavo's token → **401 Permission denied**. No further probing was
done. (Most plausible reading, from the bundle: it is the pre-login
anonymous uid from the May 2026 device — the app supports anonymous
sign-up with `anonymousDataToRestoreWithUid` — whose local DB file
`database/dDmp…_schema11.jpg` still existed on that device. Its cloud
data, if any, is not readable with Gustavo's credentials.)

### H5 — local sync bookkeeping

Local SQLite (`database/<uid>_schema11.jpg`, schema 11 file naming;
content schema 31):

- **Every entity table** (41 tables: entries, tasks, goals, habits,
  folders, categories, notes, …) carries a `need_check_sync` BOOLEAN
  column — the per-entity dirty flag. At capture time it was 0 for
  every row (entries 67, tasks 28, goals 1, habits 1, folders 1,
  categories 8, notes 13) — fully synced, consistent with
  `changes.entities == 0` server-side.
- Media bookkeeping is separate: the `assets` (and `photos`) table has
  `sync_state`, `sync_state_int_value`, `drive_id`,
  `remote_storage_id` — assets sync to Drive, text does not.
- `integrations` holds only the Google Calendar integration.

`preference_files` (IndexedDB) sync keys for this account:

- `current_user` = uid; `signInProvider-<uid>` = `"0"` (the backend
  provider enum — provider 0 in `userInfo` as well);
  `device-<uid>` = `{"id": "-P7LGQ4bdSc8cBOqE2A5", "databaseSchema": 31}`;
  `lastSync-<uid>` = `{withTzMillis, noTzMillis}`;
  `last_successful_sync_time` = epoch millis, updated by the syncs
  observed during this investigation;
  `firebaseRefreshToken` / `firebaseIdToken` present (values never
  recorded here).

Nothing in the local bookkeeping names RTDB or Drive as the *text*
provider; everything is consistent with the backend RPC above.

## What a write would look like (NOT performed)

> Superseded by "Write path — verified" below: the `item` field in
> this early sketch has the wrong (string) form. Do not build from
> this section.

Creating a task or journal entry via this API would be:

```
POST https://myawesomediary-f0ee7.appspot.com/updateData?uid=<uid>&auth=<fresh Firebase ID token>
Content-Type: application/json

{
  "updated": [
    {
      "type": <change type>,
      "item": "tasks/<new push-style id>",
      "dateLastChanged": <epoch millis>,
      "data": "<the entity's full JSON, stringified — same schema as the
               local SQLite row / backup-line payload>"
    }
  ],
  "userInfo": null
}
```

Expected response (`UpdateServerDataResultSerializable`):
`{entities: […], userInfo: …}` — the server's canonical copy of the
updated entities. A client would then mirror the app's follow-up:
mark the entity `need_check_sync = 0` locally and POST
`updateDeviceSyncInfo` with the new `lastSyncServerTime` from a
subsequent `getDeviceSyncData`.

Caveats before anyone builds this: the exact `type` enum values, the
id-generation rule (ids look like Firebase push ids and are probably
client-generated), and the entity JSON schema per table (recoverable
from the local SQLite + backup lines we already hold) all need one
controlled test write to confirm — deliberately not done here.

## Client change made

Read path proven → `liveit_client.py` gained **`cloud-status`**:

- Exchanges the Firebase refresh token, then POSTs `getDeviceSyncData`
  with a `DeviceInfoSerializable` body (device id read from the new
  optional `device_id` config field — Gustavo's web-device record id,
  captured from `preference_files`; config remains mode 600).
- Live test (2026-11-26 05:29 UTC) succeeded first try:

  ```
  LiveIt backend sync state (getDeviceSyncData):
    serverTime:          2026-11-26T05:29:17.155000+00:00
    remoteDatabaseSchema: 31
    maxSchema:            31
    latestSchema:         33
    pending server changes: 0 entit(ies), nextPage=no
    downloadable backup files: 0
    userInfo: email=gustavo@aylons.com.br, provider=0,
              encryptionEnabled=False, subscriptionExpiredDate=0
  ```

## Write path — controlled test write, 2026-11-26 (NOT verified — server rejected)

One controlled test write was performed under Gustavo's explicit
authorization (bounds: exactly one new task, max 2 POST attempts, no
deletion). **Both attempts were rejected and the task did not land** —
verified decisively app-side (below). Request/response evidence:
`captures/write-test-20261126.json`; post-test local DB:
`captures/local-db-after-write-test.sqlite`.

Resolved from bundle evidence before writing:

- **Endpoint**: `POST https://myawesomediary-f0ee7.appspot.com/updateData?uid=<uid>&auth=<fresh Firebase ID token>`,
  `Content-Type: application/json`.
- **`type` enum** (`EntityUpdateRequestSerializable.type`, an Int, not
  a string): the domain→serializable converter `lqu(...)` in core.js
  maps the sealed `EntityUpdateRequest` subclasses in registration
  order — **0 = Update, 1 = Delete**.
- **`dateLastChanged` format**: NOT a bare epoch number. It is a
  `DateTimeTzSerializable` object `{"withTzMillis": <ms>, "noTzMillis":
  <ms>}` (converter `Mbu(t) = new Fbu(R2s(t), A2s(t))`; descriptor
  `serializable.DateTimeTzSerializable` with exactly those two
  required fields). Attempt 1 sent a plain number (wrong); attempt 2
  sent the object form (still rejected — see below).
- **`item`**: `"<table>/<id>"`, e.g. `"tasks/<id>"` (matches the
  backup-line format; the converter builds it from the entity's table
  + id).
- **Id rule**: entity ids are Firebase-style push ids (20 chars,
  `-0-9A-Z_a-z` alphabet, first 8 chars encode the creation millis).
  The test id was generated with exactly that algorithm:
  `-P7LKsUbwqoLPPBUxBGb`.
- **Task entity schema** (`data` string, compact JSON, modeled
  key-for-key on the real ToDo task `-Ouh4fksyxpxblIz-3Fa` "Get Leo
  Vietnamese passport" from the backup bundle / SQLite):
  `{id, dateCreated, dateCreatedNoTz, dateLastChanged,
  dateLastChangedNoTz, schema: 7, title, subTasks: [], timeOfDay:
  {"schema": 3}, isDone: true, infoMedias: [], reflection: [{schema: 3,
  type: 2, id: <push id>, document: [{type: 0, text: "\n",
  attributes: []}]}], state: {"type": 4}, type: 0, commentTopMedias:
  [], draftSessions: "[]", kpiInfos: "[]"}`.
  - `state.type` is the `TaskStageSerializable` stage int (converter
    `hYu` + `sYu.w15w` in core.js): **0 = Single.Active, 1 = Done,
    2 = Dismissed, 3 = Idea, 4 = ToDo, 5 = Pending, 6 =
    Repeatable.Active, 7 = Repeatable.Paused, 8 = Repeatable.Finalized,
    9 = Repeatable.Pending**. The test task used `{"type": 4}` (ToDo,
    no due date — the ToDo variant carries only an optional dueDate).
  - `isDone: true` is faithful, not a mistake: all 28 real tasks in
    the local DB carry `is_done = 1` regardless of stage.
  - Timestamps: `dateCreated`/`dateLastChanged` are with-tz epoch
    millis; the `NoTz` twins are the same wall clock at UTC−6
    (America/Chicago) re-interpreted as UTC (observed delta exactly
    21 600 000 ms in every real record). Outer
    `dateLastChanged.withTzMillis` == the entity's `dateLastChanged`.
  - `need_check_sync` is a **local-DB-only** dirty flag (1 = locally
    created/unsynced, 0 = synced; all captured rows were 0). It does
    not appear in the wire entity JSON, so there is nothing to set in
    `data`; a client-side mirror would mark the entity dirty locally
    until the server accepts it.

Attempts (both to the endpoint above, body
`{"updated": [{...}], "userInfo": null}`):

1. `dateLastChanged` as a bare number → **HTTP 400, body: "Invalid
   sync request"**.
2. `dateLastChanged` as the `DateTimeTzSerializable` object (the
   bundle-evidenced fix for attempt 1) → **HTTP 400, "Invalid sync
   request"** (identical terse body; the server gives no field-level
   detail).

Verification (both read-only, after the attempts):

- `liveit_client.py cloud-status` (`getDeviceSyncData`): 200,
  `changes.entities` still 0, serverTime current — auth and the read
  path are healthy; nothing echoed.
- App side (decisive): the signed-in LiveIt tab in felix-browser was
  reloaded via CDP (triggering the app's own sync), the local SQLite
  was re-extracted from IndexedDB, and it still contains **exactly 28
  tasks, with no row for the test id or title**. The write did not
  land anywhere.

Because the write is not verified, **no `add-task` command was added
to the client** (that step was conditional on verification).

Leading hypotheses for the next diagnosis (all bundle-checkable, none
yet confirmed; the 400 body names no field):

1. `userInfo: null` — the field is optional in the serializer and the
   converter passes null through, but the app in practice sends a real
   `UserInfoSerializable` (`B0u`: `null==h?null:dKi(h)`); the server
   may require it.
2. `item` construction — `Ats(entity)` joins a root (`Zas()`), the
   table name and the id; the backup-line `"tasks/<id>"` form may not
   be byte-identical to the wire form.
3. The server may validate sync context the bare call lacks (e.g. the
   update must follow a `getDeviceSyncData` for a registered device,
   or carry a current `databaseSchema`/device binding).
4. The `data` string produced by the entity's `a14d()` (FB serializer)
   may include fields the backup-line format omits (the FB descriptors
   list e.g. an `encryption` field); the backup lines are
   `ServerEntitySerializable` records and were assumed byte-equal to
   what `updateData` sends — that assumption is now in doubt.
5. One benign in-app edit during a CDP network capture (the still-open
   Unknown #2 below) would settle all of the above at once and is the
   recommended next step before any further blind POST.

## Write path — verified (round 2, 2026-11-26)

**The write path works.** A genuine app write was captured on the wire,
replicated from `liveit_client.py` with no UI, and verified both in the
server echo and in the app's own local database. Evidence:
`captures/wire-capture-20261126.jsonl` (auth redacted to prefixes),
`captures/write-capture-diff-20261126.md`,
`captures/write-test-round2-20261126.json`,
`captures/local-db-after-write-round2.sqlite`.

How the capture was obtained (the non-obvious part): the app syncs
**only when local changes are pending** (`need_check_sync = 1`); clean
reloads produce no backend calls at all. When it does sync (observed
during the post-reload cycle), the sequence is `updateData` →
`getDeviceSyncData` → `subscriptionInfo` / `appInfo` →
`updateDeviceSyncInfo`, all 200. Its requests were **invisible to CDP's
Network domain** on every target (page, dedicated worker, service
worker — even with browser-level auto-attach and
waitForDebuggerOnStart), although synthetic page fetches to the same
host were captured fine; the **Fetch domain** (request interception)
did see them, attributed to the page target. One task was created
through the app UI ("API test 2026-11-25 — safe to delete",
id `-P7LLxOy8WywHxfDz0vd`, ToDo, no due date); its stage was flipped
in the UI to make it dirty, and the resulting push is the captured
write below. The task was afterwards flipped back to ToDo in the UI
and re-synced, so it sits in the account exactly as created.

### The exact working request

```
POST https://myawesomediary-f0ee7.appspot.com/updateData?uid=<uid>&auth=<fresh Firebase ID token>
Accept: */*
Content-Type: application/octet-stream      <-- not application/json

{"updated":[{"type":0,
  "item":{"model":{"modelType":"tasks"},"id":"<push id>"},
  "dateLastChanged":{"withTzMillis":<ms>,"noTzMillis":<ms>},
  "data":"<entity JSON, stringified — see below>"}],
 "userInfo":null}
```

Response 200: `{"entities":{"tasks/<id>":<accepted dateLastChanged ms>},
"userInfo":null}` — `entities` is a map, not a list.

The one fatal difference from round 1: **`item` is an object**,
`{"model":{"modelType":"tasks"},"id":"<id>"}`. The `"tasks/<id>"`
string form is only the *download* spelling (it is how the entity comes
back in `getDeviceSyncData`'s `changes.entities` and in backup-bundle
lines: `{"item":"tasks/<id>","time":<server receipt ms>,
"dateLastChanged":<ms>,"data":"…"}`). Round 1's other deltas were
secondary: the app sends `userInfo: null` too (so that was never the
problem), its `dateLastChanged` twin fields are **equal**
(withTz == noTz on the web device), and the current web entity format
for `reflection` is `[{schema:3, type:3, id, seDoc:{nodes:[{type:0,
id:"<id>-0", text:{text:"", attributes:[]}}]}}]` (the bundle/phone-era
`type:2` + `document:[…]` form round 1 copied is stale). No sync
context is required — the bare call is self-contained.

Entity `data` for a task (web app's own serialisation, null fields
omitted): `{id, dateCreated, dateCreatedNoTz, dateLastChanged,
dateLastChangedNoTz, schema: 7, title, subTasks: [], timeOfDay:
{"schema": 3}, isDone: true, infoMedias: [], reflection: […as above…],
state, type: 0, commentTopMedias: [], draftSessions: "[]", kpiInfos:
"[]"}` where `state` is `{"type": 4}` for ToDo, or `{"type": 0,
"dateStarted": {"day", "month", "year"}}` for Active.

### Replication

`liveit_client.py add-task "API test 2 2026-11-25 — safe to delete"`
(title, `--stage todo|active|idea|pending`, optional `--due
YYYY-MM-DD`, `--dry-run`) created task `-P7LQUQKdqbwq70_S_vu` on the
first attempt: `updateData` answered
`{"entities":{"tasks/-P7LQUQKdqbwq70_S_vu":1795672635093},
"userInfo":null}`, the follow-up `getDeviceSyncData` echoed the entity
in `changes.entities`, and after an app reload the app's local SQLite
held the row (30 tasks total; state `{"type":4}`, `need_check_sync`
0). Both test tasks remain in the account as proof, titles marked safe
to delete. No real data was edited or deleted (the only in-app edits
were stage flips of the test task itself, ending back at ToDo).

## Write path — projects (`progresses`) verified, 2026-11-26

**A "project" in LiveIt is a `progresses` entity.** The current data
model (schema 31) has no `projects` table and no `projects/<id>`
items exist in the backup bundle; `projects` survives only as an
organiser *field name* in a few serializers. The entities the app
presents as Projects are `progresses`: titled efforts with
`dateStarted`/`dateEnded`, a colour `swatches`, `archived` and
`isEnd` flags — Gustavo's account already held five ("Brasil trip",
with 14 tasks assigned to it, "Car maintenance", "House
maintenance" ×2, "Conference ideas gatherer"). `folders` are *note*
folders (the one folder, "Therapy", groups notes), not projects.
Tasks join a project through their own organiser map:
`"progresses": {"<project id>": true}` (placed right after `title`,
exactly as the app's Brazil-trip tasks serialise).

`liveit_client.py` gained **`add-project`** and an
**`add-task --progress <project id>`** option. Same verified envelope
as tasks (POST `/updateData`, `application/octet-stream`,
`userInfo: null`, equal withTz/noTz twins); only the modelType and
entity shape differ:

```json
{"updated":[{"type":0,
  "item":{"model":{"modelType":"progresses"},"id":"<push id>"},
  "dateLastChanged":{"withTzMillis":<ms>,"noTzMillis":<ms>},
  "data":"{\"id\":\"<push id>\",\"dateCreated\":<ms>,
    \"dateCreatedNoTz\":<ms>,\"dateLastChanged\":<ms>,
    \"dateLastChangedNoTz\":<ms>,\"schema\":1,\"title\":\"…\",
    \"dateStartedNoTz\":<UTC-midnight ms>,\"dateStarted\":<same>}"],
 "userInfo":null}
```

The entity is modeled on the sparsest real project record ("House
maintenance" `-Osl-RNtE-ICb_Z36UEc`, schema 1: only the fields above;
the serializer omits defaults such as `archived:false`,
`favorite:false`, `description:""`). `dateStartedNoTz` is the UTC
midnight of the start day in every real record.

Verified end-to-end (2026-11-26): project **"YNAB reconciliation
catch-up"** (`progresses/-P7NYsuvLRd9NjO9nVlh`) plus four ToDo tasks
assigned to it were created via the client — all five accepted
(`entities` map) and echoed by `getDeviceSyncData` on the first
attempt, then confirmed app-side in the re-extracted local SQLite
(`captures/local-db-after-project-creation.sqlite`, SHA-256
150a8fa3…76cd03): progresses 5 → 6, tasks 30 → 34, every new row
with `need_check_sync = 0` and the tasks' `progresses` column set to
the project id. The two round-2 API test tasks were left untouched.

App-side verification lesson: the felix-browser LiveIt tab had been
left on a Google OAuth callback URL and rendered a blank page; even
after navigating to the app root it did not sync while it was a
background tab. **The app syncs only when its tab is the active
target** (CDP `/json/activate/<id>`) — after activation
`last_successful_sync_time` advanced immediately and the pulled
entities appeared in the local DB. The local DB itself is the
IndexedDB `file` database, store `fileStore`, key
`database/<uid>_schema11.jpg`, whose value is a wrapper object
`{id, parent, data}` with `data` a Blob of the SQLite bytes.

## Write path — journal entries (`entries`) verified, 2026-11-28 / installed 2026-12-03

**`liveit_client.py entries add --text TEXT [--dry-run]`** creates a
journal entry (modelType `entries`, type 0, schema 7) through the same
verified `/updateData` envelope as tasks/projects. One wire-format
subtlety: local SQLite stores `entries.body` as a TEXT column, but the
sync serializer (`TimelineRecordFB` / `FHi`, field 27) expects `body`
as a JSON **array** (one `schema: 3, type: 3` block whose
`seDoc.nodes[0]` carries the text verbatim) inside the outer
compact-stringified `data` field, with `attachments: "[]"`. The text is
stored exactly as given — the command never prepends or rewords it.
Full spec and build notes: `SPEC-entries-2026-11-28.md` §4.

Built and self-verified live in the bruno-home staging copy on
2026-11-28 (test entry `-P7XMf3iFtO29gSUxPQc`, create/delete round
trip, tombstone-only afterwards), then ported into the installed
client on 2026-12-03 as a pure addition (93 lines, 0 removed) on top
of that day's read-path fix, and re-verified live from this VM on the
aylons@gmail.com account: test entry `-P7vjMhePEZc3gqK-8EB` created
(acceptance + `getDeviceSyncData` echo FOUND), deleted via the type-1
envelope (acceptance + echo FOUND), fresh sync showing only the
`data: null` tombstone. There is deliberately **no user-facing delete
command**; deletion reuses `delete_via_update_data` programmatically.

## What remains unknown

1. The backend's server-side storage (behind appspot) — opaque from
   the client; functionally irrelevant to building the API.
2. ~~`updateData` has never been observed on the wire~~ — resolved in
   round 2 (see "Write path — verified" above): wire-captured via the
   CDP Fetch domain and replicated successfully.
3. The `type` enum of `EntityUpdateRequestSerializable`: `0` = Update
   is now wire-confirmed (creates ride as Updates with fresh push
   ids). Whether deletions travel as a distinct type or as tombstone
   entities (`trashItems` table exists locally) is still unobserved.
4. Whether `changes.entities` paging (`nextPage`) uses a cursor token
   in the follow-up `getDeviceSyncData` body — the request body has no
   page field, so paging may be driven by `databaseSchema`/`id` only,
   or by repeated calls; unverified with 0 pending changes.
5. Whether a full `LiveIt-backup-*.zip` is ever uploaded to the
   backend by the web app (only the download direction is evidenced).
6. The second uid's (`dDmpZJUnW7…`) cloud state — inaccessible with
   Gustavo's token (401) and out of scope.

## Broker token refresh — RESOLVED 2026-11-27 (was: 401 "Missing uid or auth", unsolved since 2026-11-26)
Proven live against the broker by Félix: `POST /api/integration/refresh-token/google-calendar?uid=<uid>&auth=<Firebase ID token>`, JSON body `{"refresh_token": <integration refreshToken>}` → 200 `{access_token, expires_in: 3599}`, no rotation. Provider segment is `google-calendar` (`google` → 400 "Unknown provider"); auth rides in the query params like updateData — a Bearer header + JSON body without them 401s "Missing uid or auth". `calendar_access_token` in liveit_client.py patched to this shape. The Drive grant's provider segment is still unknown (google / google-drive / googledrive / googleDrive / drive all "Unknown provider"); `google_access_token()` refresh remains unproven.

## Known limitation — echo verification on large sync payloads (2026-11-27)
`delete_via_update_data`'s follow-up `getDeviceSyncData` read fails with `IncompleteRead` when the pending-changes response is large (~1.36 MB; cloud-status showed 400 pending entities). The `updateData` acceptance map (`entities: {"<table>/<id>": T}`) is the reliable confirmation; the app's Sync dialog is the final check. Fix pending: make the echo best-effort (warn, don't fail the command) after acceptance succeeds.
