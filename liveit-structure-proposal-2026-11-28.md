# LiveIt structure proposal — 2026-11-28

**DRAFT for Gustavo's approval. Nothing in LiveIt changes until he approves.**

## Bottom line

LiveIt is migrated and healthy — aylons@gmail.com, Lifetime Pro, calendars 26/26 verified live just now — but the inside is unstructured: every Area except Academic is duplicated, "House maintenance" exists twice, 13 of 34 tasks sit outside any project, 2 leftover API-test tasks, and no journal entry since Nov 16. The structure below is 8 Areas, 7 projects (1 new, 1 merged), tasks assigned, journal nightly in the debrief.

## What I verified (Nov 28)

- **Account:** aylons@gmail.com, Lifetime Pro, Firebase uid `dDmpZJUnW7ceh9qKO44uAAO6gdH3`. Inventory from the local mirror `liveit_new_local.sqlite` (Nov 28 04:56); calendars checked live against Google just now.
- **Calendars: 26, all FOUND live, 0 untracked.** Main calendar gustavo@aylons.com.br is connected (owner). Argonne re-added via API Nov 27, verified.
- **7 calendars still out** — Calendar, hienanh@aylons.com.br, Chicago IL USA, Runna, Routines, Garbage, hackerspacesp@gmail.com. They are invisible to aylons@gmail.com: they live under the .com.br account and were never shared to it. The fix is at Google (share from .com.br → aylons@gmail.com), then the API re-adds them in one shot. "Scheduled routine" IS connected — its identity vs Routines needs confirming (decision 7).
- **Projects (7):** Lose 20 pounds in 6 months · Brasil trip (archived) · Car maintenance · House maintenance ×2 (May 11 + May 16, both active) · Conference ideas gatherer · YNAB reconciliation catch-up (Nov 26, 4 open todos).
- **Tasks (34):** 14 completed, 20 open (8 active, 11 todo, 1 idea). 13 unassigned; 2 are API-test residue ("API test 2026-11-25 — safe to delete" and "API test 2…"). Note: the local mirror shows `is_done=1` on all 34 including fresh todos — that field is not a completion signal (the client's own task builder sets it True on creation); stage type is the signal.
- **Areas (15 rows, 8 unique):** Academic · Family ×2 · Finance ×2 · Health ×2 · Home ×2 · Personal ×2 · Relationships ×2 · Work ×2.
- **Goals (1):** Build journaling habit (active). **Habits (1):** Exercise. **Journal entries (68), newest Nov 16** — journaling hasn't started; trial is tonight's debrief. The 2,997 noteItems are content blocks inside notes/entries, not a list to manage.

## Proposed structure

Rule: **calendar = when** (time-bound, mirrors Google — never restructured in LiveIt); **task = what** (due date where real); **project = multi-step effort**; **area = life domain**; **journal = the daily record**.

- **Areas (8, after merging the 7 duplicate pairs in the app):** Academic, Family, Finance, Health, Home, Personal, Relationships, Work.
- **Projects:**
  - **Home infrastructure (NEW, area Home)** — network, Home Assistant, servers, devices. First task: the SBG10 reset. (Alternative: fold into House maintenance — decision 2.)
  - **House maintenance (MERGED from the two duplicates)** — physical house jobs (10 tasks between them).
  - **YNAB reconciliation catch-up** (keep; 4 open todos). **Lose 20 pounds in 6 months** (keep). **Car maintenance** (keep). **Conference ideas gatherer** (keep).
  - **Leo's passports (NEW, proposed)** — the two unassigned passport todos, one project, two tracks.
  - Brasil trip stays archived.
- **Tasks:** the 2 passport todos → Leo's passports. The other open singletons (Mom's housing situation, Get Leo Lycee school spot, Repair hardwood floor patches, Mestrado, Move music to Spotify Brazil) stay unassigned — a one-step task needs no project. The 4 completed unassigned tasks stay as history. Delete the 2 API-test tasks (decision 5).
- **Journal:** one entry per evening debrief, trial tonight Nov 28, via the API once the `entries add` build lands; paper journal unchanged. The "Build journaling habit" goal already exists and matches.
- **Calendars:** no LiveIt-side changes. Main calendar stays the appointment source; Routines returns via the Google share (decision 1) and stays the routine-blocks source.

## Where the infrastructure tasks go

- **SBG10 factory reset → new "Home infrastructure" project, area Home**, as a ToDo task "Factory-reset the ARRIS SBG10 (12V adapter)", noted as blocking the Facebook draft ([listing 1168105682282069](https://www.facebook.com/marketplace/item/1168105682282069), $20). The debrief reminder for it stays on.
- The temp file `~/workspace/infrastructure-tasks.md` is deleted once the LiveIt project exists — per Gustavo, the list lives in LiveIt, not in MD files.
- **Wyze Cam: PARKED, not a live task.** Gustavo doesn't know where that Wyze came from — possibly a mis-heard phrase or an unrecognized camera in the house. No task created. If a Wyze camera turns up, it goes in Home infrastructure.

## What the API can / can't do (verified in `liveit_client.py`)

- **Can (verified):** create task (with project + due date), create project, delete entity, list/check/add/remove calendars, read everything.
- **Can't (no command):** edit/move an existing task, merge Areas, edit goals/habits, create a journal entry. `entries add` is being built now (Orchestrator launched 07:29 today) — but the build process is no longer running and the command is **not yet in the client**, so its status is unverified; tonight's journal trial may need the manual in-app fallback.
- So: creating the new projects + tasks is API work once approved. Moving/merging existing items is manual in the app, or a small client build (edit-task + merge-areas), or an Ada tool build.

## Decisions needed from Gustavo

1. Share the 7 missing calendars (incl. Routines) from .com.br to aylons@gmail.com, so the API can re-add them? (Your Google step; I do the re-add.)
2. New "Home infrastructure" project, or fold infra tasks into "House maintenance"?
3. Merge the 7 duplicate Area pairs in the app? (No API for it — manual, or build it.)
4. Merge the two "House maintenance" projects into one?
5. Delete the 2 API-test tasks?
6. New "Leo's passports" project for the two passport todos?
7. What is "Scheduled routine" (already connected)? The old routine calendar, or something else?
