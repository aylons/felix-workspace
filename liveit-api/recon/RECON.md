# LiveIt (formerly Journal It!) — Public-Asset API Recon

Date: 2026-11-25 (America/Chicago) · Scope: public assets only, no login, no credentials, no account access.
App: https://app.liveit.me · Evidence files in this folder: `index.html`, `headers.txt`, `manifest.json`,
`flutter_service_worker.js`, `bundles/main.dart.js` (20 MB, Flutter/Dart), `bundles/core.js` (14 MB, Kotlin/JS
shared core, served as `assets/js/core.js`), `bundles/AssetManifest.json`, `core-urls.txt`, `json-keys.txt`,
`strings-rd.txt`, `probe-rtdb-users.json`.

> Keys/tokens that appear in the bundles are public client identifiers (Firebase web API key, OAuth client IDs).
> The recon tooling redacted several `AIza…` values in output; they are **not reproduced here**. No client
> secrets were extracted or are needed for the flows below — OAuth code exchange is done by LiveIt's backend
> (see §4), which returns a Firebase custom token.

## 1. Architecture — verdict

LiveIt is a **Flutter web app** (`main.dart.js`, serviceWorkerVersion `3394476794` in `index.html`) with a
**Kotlin Multiplatform shared core** (`assets/js/core.js`). There is **no LiveIt REST/GraphQL data API and no
Firestore** (0 hits for `firestore`, `graphql`, `supabase`, `appwrite`, `wss://` in either bundle). Data lives in
three places:

1. **Firebase Realtime Database (primary cloud sync)** — project `myawesomediary-f0ee7`:
   - Code evidence (core.js): `this.xrp_1="https://myawesomediary-f0ee7.firebaseio.com/users/"+this.urp_1`
     and `this.yrp_1="https://myawesomediary-f0ee7.firebaseio.com"`
   - URL builder evidence: `return null==n ? t.yrp_1+".json?auth="+i : t.yrp_1+"/"+n+".json?auth="+i`
     i.e. classic RTDB REST: `GET/PUT/PATCH https://myawesomediary-f0ee7.firebaseio.com/<path>.json?auth=<Firebase ID token>`,
     with the user's root at `/users/<uid>`.
   - Sync state machine in Dart (`RDSyncState…`): `SyncingTextDataStarted/Done`, `SyncingAssetStarted/Done`,
     `SyncingExternalCalendar…`, errors `RDSyncStateErrorFirebaseAuth`, `…FirebaseConnectionFailed`,
     `…EncryptionPassphraseIncorrect`, `…EntityTooLarge`, `…NeedUpdateApp`. So text data and media assets sync
     as separate phases, optionally **end-to-end encrypted with a user passphrase**
     (`encryption_passphrase`, `end_to_end_encryption_explain` string keys).
2. **Bring-your-own-storage providers (alternative sync / backup backends)** — sign-in providers found verbatim
   as `RDSignInProvider{Apple,Google,Microsoft,Box,Dropbox,PCloud,WebDAV}` plus iCloud/CloudKit. The same data
   folder is identified in a provider by a marker file named **`firebase.json`** (constant in core.js:
   `this.b1mq_1="firebase.json"`, `this.d1mq_1="users"`), and data is stored as file bundles (see §3).
3. **Local-only mode** — string keys `local_only_explanation_body` ("your data stays on this device…"),
   `signin_try_without_login_notice`. On web, local storage is via Kotlin/JS impls over **IndexedDB databases
   named `file` and `preference_files`** (core.js: `indexedDB.open("file",1)`, `indexedDB.open("preference_files",1)`).

A small **first-party backend** exists only for OAuth brokering and China-region proxying (§4), hosted at
`https://myawesomediary-f0ee7.appspot.com` (Firebase project default App Engine host), with a China mirror
`https://api-cn.liveit.me` exposing `/api`, `/auth`, `/token`, `/storage`, `/geo`, `/maps`, `/tenor` prefixes
(core.js rewrites `identitytoolkit.googleapis.com → api-cn.liveit.me/auth`, `securetoken.googleapis.com →
api-cn.liveit.me/token`, `storage.googleapis.com → …/storage`, `tenor.googleapis.com → …/tenor`,
`maps.googleapis.com → …/maps`, `myawesomediary-f0ee7.appspot.com → api-cn.liveit.me/api` when China mode is on).

## 2. Auth model

**Firebase Authentication (Identity Toolkit REST), no Firebase JS SDK config object** — no
`apiKey/projectId/authDomain/…` literal config was found in `main.dart.js` (0 hits); the API key is passed as
`?key=` to Identity Toolkit calls from core.js. Endpoints actually constructed in core.js (base `Ve.yrg()` =
`https://identitytoolkit.googleapis.com`, or `https://api-cn.liveit.me/auth` in China mode):

| Endpoint | Body evidence |
|---|---|
| `POST /v1/accounts:signInWithIdp?key=<firebase-api-key>` | `{"postBody":"id_token=…","requestUri":"http://localhost…"}` (Google/Apple etc. IdP token → Firebase) |
| `POST /v1/accounts:signInWithCustomToken?key=…` | `{"token":"…","returnSecureToken":true}` — used after backend OAuth exchange returns `firebaseCustomToken` |
| `POST /v1/accounts:signUp?key=…` | `{"returnSecureToken":true}` (anonymous sign-up; `is_anonymous`, `anonymousDataToRestoreWithUid` keys) |
| `POST /v1/accounts:lookup?key=…` | `{"idToken":"…"}` |
| `POST https://securetoken.googleapis.com/v1/token?key=…` (base `Ve.zrg()`, CN: `api-cn.liveit.me/token`) | `grant_type=refresh_token&refresh_token=…`, returns `RefreshTokenResult{expires_in, refresh_token, id_token, user_id}` |

Sign-in providers (`RDSignInProvider…`): **Google, Apple, Microsoft, Box, Dropbox, pCloud, WebDAV**
(WebDAV = user-supplied server URL + credentials stored on-device; placeholder
`https://cloud.example.com/remote.php/dav`, string key `webdav_url_must_start_https`).

OAuth client IDs found verbatim:
- Google (Drive/sync, core.js + main.dart.js):
  `1083862894771-r0dkvgrprn9epbdplhgal83pc5ii66jj.apps.googleusercontent.com`
  — flow in main.dart.js: `https://accounts.google.com/o/oauth2/v2/auth?response_type=code&client_id=1083862894771-r0dkvgrprn9epbdplhgal83pc5ii66jj.apps.googleusercontent.com&redirect_uri=…&scope=…&state=…&access_type=offline&prompt=consent`,
  scope string verbatim: `"https://www.googleapis.com/auth/drive.appdata profile email openid"`.
- Google (second client, core.js, likely calendar/integration):
  `1083862894771-uofgduerc3k4djd1jndrsccvtjrjg61c.apps.googleusercontent.com`
- Microsoft: `https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id=6273605e-e46c-408d-8096-196bdbb15714&redirect_uri=…`
- Box: `https://account.box.com/api/oauth2/authorize?client_id=6xj2prwidy4nqh2h8zxa5qf78mr6576q&redirect_uri=…`
- Dropbox: `https://www.dropbox.com/oauth2/authorize?client_id=mpnin4s6ynjgak1&redirect_uri=…`
- pCloud: `https://my.pcloud.com/oauth2/authorize?client_id=JWWyKJpLYSX&redirect_uri=…`
- Apple: JS `AppleID.auth.init({clientId:…, scope:"email name", redirectURI:…, usePopup:true})`,
  response_type `code id_token`, response_mode `form_post`; Apple service ID verbatim:
  `"app.journalit.journalIt"`, redirect `https://myawesomediary-f0ee7.appspot.com/callbacks/sign_in_with_apple`.
- Cloud-provider OAuth callback (all providers): `https://myawesomediary-f0ee7.appspot.com/oauth/cloud-provider-callback`.
- Deep-link scheme: `journalitapp://oauth`, `journalitapp://redeem/<code>`.

**How a script authenticates as Gustavo (the integration path):**
1. Obtain a Firebase **refresh token** once, from a real sign-in (see §6 — this step needs his logged-in browser).
2. Exchange it: `POST https://securetoken.googleapis.com/v1/token?key=<api-key>` with
   `grant_type=refresh_token&refresh_token=<rt>` → `id_token` (≈1 h) + rotated refresh token.
3. Read/write data: `https://myawesomediary-f0ee7.firebaseio.com/users/<uid>/<path>.json?auth=<id_token>`
   (RTDB REST), or, if he syncs via Google Drive instead, use a Google access token with scope
   `https://www.googleapis.com/auth/drive.appdata` against the Drive v3 API (§3).
   Note: if his end-to-end encryption passphrase is enabled, RTDB/file payloads are ciphertext — a script can
   sync blobs but not read content without the passphrase/crypto details (needs live capture / source study).

## 3. Data model & storage inventory

The Dart/Kotlin model is a polymorphic JSON graph: objects carry a **`class-name`** discriminator
(e.g. `"RDSyncStateSyncingTextDataStarted"`, `"RDUI…"` — 945 `RD*` class names extracted to `strings-rd.txt`;
1,123 JSON field keys extracted to `json-keys.txt`). There are **no per-entity REST collections**; entities are
nodes in the synced graph / file bundles. Relevant entity & UI-model names found verbatim:

- **Journal entries**: `RDUI…` timeline/entry models — JSON keys `entry`, `entries`, `entryId`, `entryTitle`,
  `entryBody`, `entryBodyCoreJsonString`, `timeline`, `timelineRecords`, `RDUITimelineRecordEntry`,
  `mood`/`moods`/`feels` (`RDMood{Wonderful,Good,Neutral,Bad,Terrible}`), `medias`, `places`, `people`.
- **Tasks**: `RDUITaskSingle`, `RDUITaskRepeatable`, `RDUITaskInfo`, `RDUITaskInstance`, `RDTaskStage…`
  (Idea / ToDo / Active / Finalized-Done / Finalized-Dismissed / Paused / Pending), `subtasks`, `RDUITodo`,
  `calendarSessions`, `schedulers`.
- **Goals**: `RDUIGoalSingle`, `RDUIGoalRepeatable`, `RDGoalState…`, `RDGoalRepeat{Weekly,Monthly,Yearly}`,
  `kpis` / `RDUIKPIInfo…`.
- **Habits**: `RDUIHabit`, `RDUIHabitRecord`, `RDHabitState{OnGoing,Paused,Ended}`,
  `RDHabitRecordSlotState{OnDue,Done,Dismissed}`, `completionsGoal`.
- **Projects / Areas / Organizers**: `RDUIProject`, `RDUIArea`, organizer manager views verbatim:
  `RDUIOrganizerManagerView{Areas,Projects,Tasks,Goals,Habits,Trackers,Labels,People,Places}`,
  JSON keys `projects`, `areas`, `areaIds`, `organizers`, `journeys` (projects are grouped under
  areas/journeys: `RDBacklogGroupBy{Area,Block,Journey,Target}`).
- **Notes**: `RDUINote{Text,Outline,Collection,Whiteboard}`, `RDNoteType{Text,Outline,List,Whiteboard}`.
- **Trackers / collections**: `RDUITracker`, `RDUITrackingRecord`, `RDTrackingField{Checkbox,Checklist,Quantity,Selection,Text,Medias}`, `collection`, `collectionItem`, `properties`/`propertyValue…`.
- **Other**: `RDUITemplate`, `RDUITrashItem`, `RDUIComment`, `RDUIPlace`, `RDUIPerson`, `labels`/`tags`,
  `dashboardPanels`, `settingsValue`, `accountInfo`.

**File-bundle format (provider/local storage)**, filenames found verbatim in core.js:
`firebase.json` (data-folder marker), `data.json` (bundle payload — code throws `"Empty data.json in bundle."`),
`bundle.json`, `welcome_entry.json`, `glossary.json`, plus numbered sibling files in the same folder
(code enumerates folder files excluding `data.json` and parses their numeric names — media/chunk files).
Media also in Firebase Storage bucket `myawesomediary-f0ee7.appspot.com`
(e.g. public `https://storage.googleapis.com/myawesomediary-f0ee7.appspot.com/whiteboard-guidance/thumbnails/thumbnail<id>.png`).

## 4. Concrete endpoints by provider (all verbatim from core.js `core-urls.txt`)

First-party backend (base `https://myawesomediary-f0ee7.appspot.com`, CN mirror `https://api-cn.liveit.me/api`):
- `POST /api/integration/exchange-code/<provider>` → `ExchangeCodeForRefreshTokenResult{access_token, expires_in, refresh_token, scope, token_type, id_token, firebaseCustomToken, email, displayName}`
- `POST /api/integration/refresh-token/<provider>` — body keys `refresh_token`, optional `dedicated_client:true`
- `/api/proxy/pcloud/{upload,download,delete,getfilelink}` — pCloud proxy
- `/api/attribution/capture`
- Callbacks: `/callbacks/sign_in_with_apple`, `/oauth/cloud-provider-callback`

Firebase:
- RTDB: `https://myawesomediary-f0ee7.firebaseio.com/users/<uid>…` + `/<path>.json?auth=<idToken>` (see §1)
- Auth: Identity Toolkit + Secure Token endpoints (see §2)
- Storage: `https://storage.googleapis.com/myawesomediary-f0ee7.appspot.com/…`

Google:
- Drive: `https://www.googleapis.com/drive/v3/files/…`, `https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable`, scope `drive.appdata` (appDataFolder model; client name constant `"googleAPIClientForDrive"`)
- Calendar: `https://www.googleapis.com/calendar/v3/users/me/calendarList?showHidden=true&showDeleted=true&key=…`, `https://www.googleapis.com/calendar/v3/calendars/…`, scopes `auth/calendar.readonly`, `auth/calendar.events`
- Revoke: `https://oauth2.googleapis.com/revoke?token=…`
- Maps key is loaded in `index.html` via `https://maps.googleapis.com/maps/api/js?key=…` (key redacted by tooling, not reproduced)

Microsoft: `https://graph.microsoft.com/v1.0/me/drive`, `…/me/drive/special/approot`, `…/me/drive/items/…`,
`…/me/calendars/…`, `…/me/calendars?$select=id`
Dropbox: `https://api.dropboxapi.com/2`, `…/2/files/delete_v2`, `https://content.dropboxapi.com/2/files/{download,upload}`
Box: `https://api.box.com/2.0`, `…/2.0/files/`, `…/2.0/folders`, `https://upload.box.com/api/2.0/files/content`
pCloud: `https://api.pcloud.com`, `https://eapi.pcloud.com` (plus first-party proxy above)
Apple CloudKit: `https://api.apple-cloudkit.com/database/1/iCloud.app.journalit/production/private/records/{lookup,modify}`
WebDAV: arbitrary user server, Nextcloud-style (`/remote.php/dav` placeholder)
Other integrations: Google/Microsoft external-calendar sync (`RDIntegrationProvider{GoogleCalendar,MicrosoftCalendar}`,
`RDSyncExternalCalendar…`), Lemon Squeezy billing (`https://liveit.lemonsqueezy.com`, SKUs `RDSku…Web`),
Sentry DSN in core.js (`o566457.ingest.sentry.io/5709324`, DSN redacted/not reproduced in full),
Klipy stickers (`https://api.klipy.com/api/v1/<key>/stickers/…`, key in bundle, not reproduced),
Tenor (`https://tenor.googleapis.com`), HERE Places (`https://places.ls.hereapi.com/places/v1/discover/here?apiKey=…`).

App routes (Flutter, from main.dart.js): `/logIn`, `/intro`, `/auth/authorize`; deep links `journalitapp://…`.
Local storage keys (Dart): `app.journalit.journalit.viewState`, `app.journalit.nodes`; IndexedDB: `file`, `preference_files`.

## 5. Unauthenticated probe (the single probe performed)

`GET https://myawesomediary-f0ee7.firebaseio.com/users.json` → **HTTP 401** `{"error":"Permission denied"}`
(saved as `probe-rtdb-users.json`). Confirms RTDB is live and rule-gated; no data was accessible. No other
probe, no login attempt, no brute force was performed.

## 6. What still requires a live logged-in browser session (network capture)

1. **Which backend Gustavo actually uses** — Firebase/RTDB vs Google Drive appData vs another provider —
   and his Firebase `uid`, refresh token, and the exact RTDB child paths under `/users/<uid>` written during a
   sync (the path segments are built dynamically in Kotlin code and are not literal strings in the bundle).
2. The **Firebase web API key value** as actually sent (`?key=` values were redacted in tool output; it is also
   visible in any real Identity Toolkit request in DevTools → Network).
3. Whether **end-to-end encryption** is enabled on his account (determines whether a script can read content
   or only sync ciphertext), and the encryption construction if so.
4. The exact **`data.json` bundle schema** — capture one download from his Drive/provider (or an in-app export)
   and map it against `json-keys.txt` / `strings-rd.txt` (`class-name` discriminators).
5. Media asset layout: RTDB asset phase vs Firebase Storage paths for his own photos/attachments.
6. Recommended capture procedure: sign in at https://app.liveit.me in his browser, open DevTools → Network,
   trigger a manual sync, and export requests to `identitytoolkit.googleapis.com`, `securetoken.googleapis.com`,
   `*.firebaseio.com`, and `googleapis.com/drive` — that single HAR settles items 1–5.
