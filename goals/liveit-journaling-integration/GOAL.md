# LiveIt journaling integration

Goal ID: goal_d7485b19e417
Goal slug: liveit-journaling-integration

## Description
Gustavo wants a daily log of what he actually did, kept for journaling, with LiveIt working for him and integrated with Félix. The integration route is a liveit.* procedure built with Ada through Faifo using the app directly, and the license needs moving from his .com.br login to aylons@gmail.com.

## Status 2026-11-27 (evening)
- License moved to aylons@gmail.com (Lifetime Pro, AppSumo) — verified in-app.
- Data migration DONE and verified by re-export count comparison (all old counts present in the new account; see ~/memory/2026-11-27.md LiveIt entry).
- Calendar: no Workspace org block (verified in Admin). Connection rebuilt fresh as aylons@gmail.com (34 calendars); main calendars sync (planner events flowing). A subset still 404s in LiveIt's sync — LiveIt-side issue, grant has full calendar scope. Per-calendar removal is Gustavo's call.
- Open: re-capture API-client tokens (config.local.json) for the new account — needs a fresh sign-in's securetoken exchange; storage route blocked.
- Note: duplicate Areas (Work ×2, Health ×2) from the import merge — Gustavo can dedupe in-app.

## Status 2026-11-27 (late evening)
- Calendar API built (agy Hydrogen, reviewed by Félix) and in use: `liveit_client.py` now has `calendars list/check/remove/add` (dateSchedulers, updateData type-1 deletes, Google calendarList checks). Broker token refresh fixed by Félix (provider `google-calendar` + `?uid&auth` query auth).
- All 8 failing calendars are out: 5 removed manually in the UI, 3 (Routines, Garbage, hackerspacesp@gmail.com) removed via the API 22:25–22:30 CST, server-confirmed; Sync issue dialog verified gone after reload, planner events flowing.
- **Re-add blocked by Google, not LiveIt:** `calendars check` shows 26 FOUND / 3 MISSING / 0 candidates — 7 of the 8 calendars are not in aylons@gmail.com's Google calendarList at all. Only Argonne could be re-added fresh (needs a fresh SQLite extraction first, since the local copy is stale). The other 7 need sharing from the owning Google account to aylons@gmail.com before the API can re-add them.
- Open: Gustavo's call on re-adding Argonne now vs. later; sharing the 7 from the .com.br account; duplicate Areas dedupe (Work ×2, Health ×2) still undecided; felix-browser memory bump still runtime-only.

## Status 2026-11-27 (23:00 CST) — Argonne re-added
- Argonne re-added via the API on Gustavo's pick: server-accepted, echo FOUND, no Sync issue dialog after reload, and a fresh local extraction shows the scheduler back in the app (26 schedulers, 0 unscheduled live calendars). The stale local row had to be corrected first (blob lags server deletions).
- Remaining: the other 7 calendars need Google-side sharing to aylons@gmail.com before the API can re-add them; duplicate Areas dedupe (Work ×2, Health ×2) undecided; felix-browser memory bump still runtime-only; extraction helper needs hardening (CDP timeouts when the app is busy syncing).

## Status 2026-11-28 (morning) — usage phase: journal trial tonight
- Gustavo agreed to trial the LiveIt journal in tonight's evening debrief: 2–3 prompts from Félix, answers logged verbatim as a type-0 entry (daily-log paragraph style). Paper journal unchanged. Morning planner glance is phase 2, only if the evening trial earns its keep.
- `entries add` command being built by agy Orchestrator (spec SPEC-entries-2026-11-28.md; launched 07:29 CST). Félix to review, install, and test-verify (create + delete) before the debrief; fallback is manual UI entry if the build fails.
