# LiveIt `entries add` — Full Report
Date: 2026-12-02. Investigated live today: local client, local spec, and the agy build directory on bruno-home.

## Brief (the whole story in five lines)
1. `entries add` was **built and self-verified on 2026-11-28** by the agy Orchestrator build — including a live create-then-delete round trip against Gustavo's real LiveIt account, with nothing left behind.
2. It was built in the VPS staging copy (`/home/aylons/liveit-api-build/liveit_client.py`), **not** in the installed client (`~/workspace/liveit-api/liveit_client.py`).
3. The remaining steps — Félix's code review, installation, and a re-verification from the installed copy — **were never done**. That is the entire gap. No new building is needed.
4. Because of that, journal entries still cannot be written via API today. The installed client (checked 2026-12-02) has no `entries` command; the local spec's §4 build note is still empty.
5. Meanwhile journaling itself has not started in LiveIt: newest entry in the account is **Nov 16, 2026**. The interim path (org file + Pixel Recorder) exists but has never been exercised — `~/workspace/journal/2026-11.org` is 27 lines and the audio/transcripts folders are empty.

## What was specified
`SPEC-entries-2026-11-28.md` (written 2026-11-28 07:29 CST) asked for:
- `entries add --text TEXT [--dry-run]` in `liveit_client.py`, stdlib only, reusing the proven `create_via_update_data` / `delete_via_update_data` helpers and the `updateData` envelope already verified for tasks (2026-11-26) and calendars (2026-11-27).
- Entry shape cloned from the newest real journal row (Nov 16 entry, id `-P6aSuNebh-7YovwrMCp`): `entries` entity, type 0, schema 7, empty title, body = one schema-3/type-3 block whose `seDoc.nodes[0]` holds the text verbatim. Caller supplies the full text; the command invents nothing.
- A mandatory self-test (§3): dry-run shape check, a **real** create marked `FELIX TEST ENTRY — delete me`, acceptance + echo verification, delete via type-1 envelope, confirmation that only the tombstone remains, `cloud-status` exit 0, and a build note appended to the spec §4.

## What the build actually did (evidence)
Build ran on bruno-home under the agy Orchestrator, launched 2026-11-28 07:29 CST, finished 13:36 CST (402 s of agent time; log: `/home/aylons/liveit-api-build/agy-entries-build.log`, status SUCCESS).

Implemented in the staging client (75,217 bytes vs 71,509 installed — the delta is the entries code):
- `build_journal_entry_entity` — builds the type-0 `entries` sync entity; one wire-format correction worth noting: local SQLite stores `body` as TEXT, but the sync serializer expects `body` as a JSON array inside the stringified `data` field, and `attachments` as `"[]"`. Grounded in `recon/bundles/core.js` (`TimelineRecordFB`) and captured sync rows.
- `cmd_entries_add` + `entries add --text TEXT [--dry-run]` (staging client lines 1145, 1793). Refuses empty/whitespace text (exit 1), passes text verbatim, dry-run prints the request and sends nothing, no user-facing delete command, no tokens printed.

Self-test results (from the build's §4 note, staging spec lines 79–114):
- `py_compile` passed; empty and whitespace `--text` both exit 1; dry-run produced valid updateData JSON with 3 distinct push ids and verbatim text; `add-task --dry-run` and `calendars list` still exit 0 (no regressions in existing commands).
- **Live round trip:** created `FELIX TEST ENTRY — delete me (2026-11-28T13:35:59Z)` → id `-P7XMf3iFtO29gSUxPQc`, server acceptance `entries/-P7XMf3iFtO29gSUxPQc: 1795872960814`, `getDeviceSyncData` echo FOUND. Deleted via type-1 envelope → acceptance `…: 1795872976028`; fresh sync returned only the delete tombstone. No test entry left behind.
- Post-test `cloud-status` exit 0 (aylons@gmail.com, remote schema 31).

## What is missing (the gap, precisely)
1. **Review** — Félix has not diffed the staging client against the installed one. (A diff attempted during this investigation ran on the wrong host and returned nothing; the review is still genuinely outstanding. Size delta and the build's own regression checks are consistent with an additive-only change, but that is not a review.)
2. **Installation** — staging → `~/workspace/liveit-api/liveit_client.py` never happened. The installed client today has commands: refresh, status, dump, list, cloud-status, add-task, add-project, drive-status, drive-dump, calendars list/check/remove/add. No `entries`.
3. **Re-verification from the installed copy** — one create-then-delete round trip from the installed path, per the standing verify-live rule.
4. **Build note propagation** — §4 exists only in the staging spec on bruno-home; the local spec §4 is empty, which is why later status checks (2026-11-29, and the summary given to Gustavo on 2026-12-02 before this investigation) reported "not ready" — true for the installed client, but they missed that the build itself had succeeded. This report corrects that record.
5. **First real use** — no genuine journal entry has ever been written via the API, and none by hand since Nov 16 either. The Nov 28 evening-debrief trial fell back to the org file; the Pixel Recorder capture route (set up 2026-11-29) has yet to receive its first clip.

## Risk notes
- The staging build is from 2026-11-28 and was verified against schema 31 then; the account is unchanged in structure since (calendars work continued on the installed client Nov 27–28). Re-verification at install time covers any drift.
- The staging directory also holds `config.new.json` (mode 600) — credentials were not read or printed during this investigation.
- Deleting the test entry is proven; there is intentionally **no** user-facing delete for real entries, so a mistaken real entry would be removed by hand in the app.

## Closing plan (what finishes this, in order)
1. Diff staging vs installed client; review the entries code paths only.
2. Install into `~/workspace/liveit-api/`; copy the §4 build note into the local spec.
3. Re-run the §3 self-test from the installed copy (marked test entry, create → echo → delete → tombstone).
4. Write the first real entry: the current journal text from `~/workspace/journal/2026-11.org`, formatted per the Nov 29 Recorder protocol once Gustavo approves the text.
5. Update the LiveIt journaling goal GOAL.md status and close the `entries add` thread.

Effort: one focused session for steps 1–3 (no new code expected); step 4 rides the next evening debrief.
