# SPEC — LiveIt journal entries: `entries add` (+ delete for test cleanup)

## 0. Purpose
Gustavo is starting to USE LiveIt daily. The anchor habit is a short journal
entry in the evening debrief (trial: tonight, 2026-11-28). This build adds a
journal-entry write to `liveit_client.py` so Félix can log the entry from the
debrief answers via the API instead of driving the app UI by hand. It is the
same pattern as the calendar build (SPEC-calendars-2026-11-27.md): reverse the
app's own write, implement it in the client, verify live.

## 1. Ground truth (verified 2026-11-28, do not assume anything else)
- Account: aylons@gmail.com, Firebase uid `dDmpZJUnW7ceh9qKO44uAAO6gdH3`
  (config `config.new.json`, mode 600 — never print token values).
- Write path (verified 2026-11-26 for tasks, 2026-11-27 for schedulers):
  `POST https://myawesomediary-f0ee7.appspot.com/updateData?uid=…&auth=<Firebase ID token>`,
  Content-Type `application/octet-stream`, body
  `{"updated":[{"type":0,"item":{"model":{"modelType":…},"id":…},"dateLastChanged":{"withTzMillis":T,"noTzMillis":T},"data":"<entity JSON compact stringified>"}],"userInfo":null}`.
  Acceptance = response `entities` map contains `"<table>/<id>": T`.
  Follow-up `getDeviceSyncData` echoes the entity (see SYNC.md for the echo
  caveat: the response is ~1.36 MB and the read can fail with IncompleteRead
  through some egress paths — on this VPS it usually works; acceptance map is
  the primary proof). Delete = same envelope with `type: 1` and `data`
  omitted (grounded in `recon/bundles/core.js`, `lqu`/`_qu.m2od`).
- Existing helpers to reuse (do not reinvent): `create_via_update_data`,
  `delete_via_update_data`, `authed_session`, `gen_push_id`,
  `build_task_entity` (field conventions), `http_json`, `http_post_bytes`.
  Existing commands must keep working untouched.
- Journal entry shape (template = the newest type-0 row in
  `captures/liveit_new_local.sqlite`, id `-P6aSuNebh-7YovwrMCp`,
  date_created 1794846300000 = Mon Nov 16 2026; read the row from the DB,
  do not guess):
  - Local `entries` columns: `id` (push id), `date_created`,
    `date_created_no_tz`, `date_last_changed`, `date_last_changed_no_tz`,
    `schema_` = 7, `title` = "" (empty for journal entries), `body` =
    stringified JSON array (see below), `type` = 0, everything else
    (progresses, activities, tags, categories, people, places, mood, feels,
    templates, etc.) null/empty as in the template row.
  - `body` = ONE block:
    `[{"schema":3,"type":3,"id":"<push id>","text":null,"document":null,"photos":null,"videos":null,"seDoc":{"nodes":[{"type":0,"id":"<push id>","text":{"text":"<full entry text>","attributes":[]},"checked":null,"rows":null,"indent":null}]}}]`
    The template entry's text is one long paragraph in Gustavo's daily-log
    style, starting with a date header ("Monday, Nov 16 — ..."). The caller
    supplies the full text (including any date header); the command does NOT
    invent or prepend text.
  - Sync-data representation mirrors the local columns (same convention as
    `build_task_entity` / the dateSchedulers rows in
    `captures/drive-data-20261126-052156.json`): `id`, `dateCreated`,
    `dateCreatedNoTz`, `dateLastChanged`, `dateLastChangedNoTz`, `schema`: 7,
    `type`: 0, `title`: "", `body`: <stringified block array>, remaining
    fields null as in the template. NoTz twins = same value as the with-Tz
    field (the client's established convention — see `build_task_entity`).
  - New ids (entry id, block id, node id) = fresh `gen_push_id` values each.
  - `dateCreated` / `dateLastChanged` = creation time (`now_ms`).

## 2. Commands to implement (stdlib only)
- `entries add --text TEXT [--dry-run]` — build the entity per §1 and create
  it via `create_via_update_data` with modelType `entries`. `--dry-run`
  prints the exact request body and sends nothing. Refuse empty `--text`.
  Print the created entry id on success.
- No other new commands. (Deletion for test cleanup reuses the existing
  `delete_via_update_data` helper — call it from a small self-test path or
  expose nothing new; the agent may add a hidden `_test_delete_entry` helper
  only if needed for §3, never a user-facing delete command.)

## 3. Self-test (the agent runs this; no real entry may be left behind)
1. `--dry-run` prints a well-formed entity matching §1 (entry/block/node ids
   are push ids, body parses as JSON, text matches the input verbatim).
2. REAL round trip: create a test entry whose text is clearly marked
   `FELIX TEST ENTRY — delete me` + a timestamp, verify acceptance map +
   echo, then DELETE it via `delete_via_update_data` (type 1) and verify
   the delete acceptance. Confirm afterwards (via a fresh
   `getDeviceSyncData` echo or `cloud-status`) that the test entry is gone.
   If any step fails, stop and report — do not leave the test entry behind
   and do not retry blindly.
3. `cloud-status` still exits 0 afterwards.
4. Append a build note to this spec (§4) with what was implemented, the
   delete grounding (already known), and the self-test results including the
   test entry id and its deletion confirmation.

## 4. Build note (agent appends here)

### Staging build — 2026-11-28 (bruno-home, agy Orchestrator)

Built in the staging copy `/home/aylons/liveit-api-build/liveit_client.py`
(full note in that copy's SPEC §4; build log `agy-entries-build.log`):

- `build_journal_entry_entity(entry_id, text, now_ms, rng)` — a `type: 0`
  `entries` entity in sync-data representation: `schema: 7`, `title: ""`,
  `attachments: "[]"`, all four timestamps = `now_ms`, and `body` as a
  1-element list holding one `schema: 3, type: 3` block whose
  `seDoc.nodes[0]` (`type: 0`) carries `text.text` verbatim with
  `attributes: []`; fresh `gen_push_id` values for entry, block, and node.
- Wire-format note: local SQLite stores `entries.body` as TEXT, but the
  sync serializer (`TimelineRecordFB` / `FHi`, field 27) expects `body`
  as a JSON array inside the outer compact-stringified `data` field —
  matching `tasks.reflection` in `build_task_entity`.
- `cmd_entries_add` + `entries add --text TEXT [--dry-run]`: stdlib only,
  refuses empty/whitespace-only `--text`, takes `--text` verbatim,
  `--dry-run` sends nothing, reuses `authed_session`, `gen_push_id`,
  `create_via_update_data`. No user-facing delete command; test cleanup
  reuses `delete_via_update_data` (type 1, `data` omitted).
- Self-test (live, `config.new.json` = aylons@gmail.com): test entry
  `-P7XMf3iFtO29gSUxPQc` created 2026-11-28T13:35:59Z, acceptance
  `entries/-P7XMf3iFtO29gSUxPQc: 1795872960814`, `getDeviceSyncData`
  echo FOUND; deleted, acceptance `…: 1795872976028`, echo FOUND; fresh
  sync returned only the delete tombstone (`data: null`). Post-test
  `cloud-status` exit 0.

### Installed-client port — 2026-12-03 (Félix)

Ported into the installed client `~/workspace/liveit-api/liveit_client.py`
**only** the two staging functions plus argparse wiring, extracted
verbatim from the staging file (diff staging-vs-installed confirmed
these were staging's only functional additions):

- `build_journal_entry_entity` inserted before `create_via_update_data`;
  `cmd_entries_add` inserted before `cmd_drive_status`; `entries` /
  `entries add` parser block added at the end of `build_parser`.
- Net diff vs the pre-port backup: **93 lines added, 0 removed, 3 hunks**
  (`liveit_client.py.bak-2026-12-03-pre-entries` kept alongside).
  Nothing was adapted: the staging code already calls the installed
  `create_via_update_data`, whose acceptance + echo verification runs
  through `http_json`/`http_post_bytes` — i.e. it now uses the
  2026-12-03 fixed read path (gzip + chunked read + retry, see
  `debug-2026-12-03.md`) rather than staging's one-shot `resp.read()`.
  The read-path fix is untouched (0 deleted lines proves it).
- Checks: `py_compile` OK; `entries add --help` OK; `--dry-run` prints a
  well-formed envelope (3 distinct 20-char push ids, schema 7, text
  verbatim, timestamps equal) and sends nothing; empty `--text` refused
  with exit 1.
- Regression: `cloud-status` exit 0 on **both** configs — config.local
  (old account, 16 pending) and config.new (aylons@gmail.com, 401
  pending). One full 6-attempt retry streak on config.new failed once
  with a truncated gzip body during a proxy bad streak and passed on
  the next run; that is the known egress-proxy behaviour the fix
  mitigates, not a port regression (the port touches no read code).
- **Live round trip, installed client, this VM, config.new
  (aylons@gmail.com)** — no test entry left behind:
  - Create: text `FELIX TEST ENTRY — delete me (2026-12-03 05:50 CST)`
    → id **`-P7vjMhePEZc3gqK-8EB`**, acceptance
    `entries/-P7vjMhePEZc3gqK-8EB: 1796298603370`
    (2026-12-03T11:50:03Z), `getDeviceSyncData` echo **FOUND**, exit 0.
  - Delete via `delete_via_update_data` (type 1, `data` omitted):
    acceptance `…: 1796298622987` (2026-12-03T11:50:23Z), echo FOUND,
    rc 0.
  - Fresh `getDeviceSyncData` scan (402 pending entities): exactly one
    record for the test id — the tombstone
    `{"item": "entries/-P7vjMhePEZc3gqK-8EB", "time": 1796298624802,
    "dateLastChanged": 1796298622987, "data": null}`; zero live records.
  - Post-test `cloud-status` (config.new) exit 0, 402 pending.

## 5. Constraints
- Stdlib only. Never print token values (Firebase, Google, or OAuth).
- Existing commands untouched. `--dry-run` sends nothing.
- The trial entry tonight is Gustavo's real words — the command must take
  the text verbatim and never embellish, summarize, or reword it.
