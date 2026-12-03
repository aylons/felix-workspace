# Capturing the LiveIt config values (one-time, from your own browser)

`liveit_client.py` needs three values, all obtained **once** from your own
logged-in LiveIt session. Nothing here involves guessing or brute force:
every value is visible in requests your own browser already makes.

| Config field | What it is | Where it appears |
|---|---|---|
| `firebase_api_key` | Firebase web API key (public client identifier) | `key=` query parameter on `securetoken.googleapis.com` / `identitytoolkit.googleapis.com` requests |
| `refresh_token` | Your Firebase refresh token (**secret, long-lived**) | Response of the `POST` to `securetoken.googleapis.com/v1/token`, and the request body of subsequent such calls |
| `uid` | Your Firebase user id | `<uid>` path segment in `*.firebaseio.com/users/<uid>/…` requests; also `user_id` / `localId` in auth responses |

Result file: `~/workspace/liveit-api/config.local.json`

```json
{
  "firebase_api_key": "<from the key= parameter>",
  "refresh_token": "<from the securetoken response>",
  "uid": "<from the firebaseio.com path>"
}
```

---

## Step-by-step

### 1. Sign in

1. In your normal browser (Chrome is fine), go to <https://app.liveit.me>.
2. Sign in with your usual account and wait until your journal/tasks have
   loaded — that means the app has synced at least once.

### 2. Open DevTools Network capture

1. Open DevTools (`F12`, or `Ctrl+Shift+I` / `Cmd+Option+I`).
2. Go to the **Network** tab.
3. Tick **Preserve log** (so navigation doesn't wipe the requests).
4. In the filter box, you will search for the hosts below one at a time.

Optional but recommended — record a HAR so nothing has to be repeated:

- Leave the Network tab recording, do steps 3–5 below, then right-click
  any request → **Save all as HAR with content**, and keep that file
  private (it contains the refresh token). The three values below can
  then be read from the HAR at leisure.

### 3. Trigger a sync

The app syncs on sign-in and on changes. To force fresh auth + database
traffic on demand:

- Edit something trivial (e.g. add a throwaway task or entry, sync, then
  delete it), or use the app's manual sync action if it offers one, or
  simply reload the page while signed in and let the initial sync run.

### 4. Get the API key and the refresh token

1. Filter Network for: `securetoken`
2. Find `POST https://securetoken.googleapis.com/v1/token?key=…`
   - The **`key=` value in the URL is `firebase_api_key`**. Copy it.
   - Click the request → **Payload / Form Data**: you should see
     `grant_type=refresh_token` and a `refresh_token` value — that value
     also works as the config's `refresh_token`.
   - Click **Response**: JSON with `id_token`, `refresh_token`,
     `expires_in`, `user_id`. The **`refresh_token` in this response** is
     the freshest one — prefer it for the config. (`user_id` here is also
     your `uid`.)
3. If no `securetoken` request appears, filter for `identitytoolkit`
   instead: requests to `identitytoolkit.googleapis.com/v1/accounts:…`
   carry the same `key=` parameter, and their responses contain
   `refreshToken` and `localId` (= uid).

### 5. Get the uid and confirm the database paths

1. Filter Network for: `firebaseio.com`
2. Find requests like:
   `https://myawesomediary-f0ee7.firebaseio.com/users/<uid>/….json?auth=…`
   - The **`<uid>` segment right after `/users/` is `uid`**. Copy it.
   - Note the **exact child paths** after `/users/<uid>/` that the app
     actually reads/writes during sync — the recon could not recover
     these from the app bundles (they are built dynamically), so whatever
     you see here is the ground truth for the data layout. Jot them down;
     they explain the top-level keys the client's `status` command lists.
3. The `auth=` value on those requests is a short-lived ID token — do
   **not** copy it into the config; the client mints its own from the
   refresh token.

### 6. Confirm Firebase sync vs. a storage provider (important)

LiveIt can sync through Firebase **or** through a bring-your-own-storage
provider (Google Drive appData, Dropbox, Box, pCloud, WebDAV, iCloud).
The client in this folder only speaks Firebase RTDB, so confirm which
backend this account actually uses:

- **Firebase/RTDB**: step 5 produced `firebaseio.com` requests carrying
  your data during sync → this client applies.
- **Google Drive**: instead (or in addition), sync produces traffic to
  `googleapis.com/drive/v3/files` (appDataFolder, scope
  `drive.appdata`) and a marker/bundle layout around a file named
  `firebase.json` with `data.json` payloads → this client does **not**
  apply; the Drive bundle route is the one to build instead.
- Also check the app's own settings/sync screen: it names the connected
  provider directly. If it says Firebase, you're set.
- While you're there, note whether **end-to-end encryption / a sync
  passphrase** is enabled. If it is, RTDB payloads are ciphertext: the
  client can download them, but `dump` will find no readable entities
  until the encryption construction is understood.

### 7. Write and protect the config

Create `~/workspace/liveit-api/config.local.json` with the three values
from steps 4–5, then restrict it:

```bash
chmod 600 ~/workspace/liveit-api/config.local.json
```

Then verify (this prints only the token's first 8 characters, its expiry,
and the uid — never the full token):

```bash
python3 ~/workspace/liveit-api/liveit_client.py refresh
python3 ~/workspace/liveit-api/liveit_client.py status
```

---

## ⚠️ Keep `config.local.json` private

- The **refresh token is a long-lived credential**: anyone holding it
  (plus the public API key) can mint ID tokens and read/write your LiveIt
  data as you until the token is revoked.
- `chmod 600` it, never commit it to git, never paste it into chats,
  tickets, or shared documents, and treat a HAR export the same way.
- The ID token the client fetches is short-lived (~1 h) and is kept in
  memory only — it is never written to disk.
- If the refresh token ever leaks: sign out of LiveIt everywhere /
  change the account password to invalidate sessions, then re-capture a
  fresh token with the steps above.
