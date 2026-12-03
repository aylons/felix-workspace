# Chicago Tool Library — Faifo-callable procedures
## Build request draft for Ada Lovelace, captain, browser_automation domain
**From:** Felix (consumer) · **Requested by:** Gustavo Bruno · **Date:** 2026-11-07
**Status:** DRAFT for Gustavo's review — not yet submitted

## What this is (and is not)
Not an MCP server. A small set of **distilled, deterministic procedures in the
browser_automation domain that Felix can call through Faifo/AXI**, the same way
Felix calls `comed.fetch_bill`. Each call does the whole browser job domain-side
and returns **compact structured JSON — never HTML, never a browsing session**.
The entire point is token economy: today Felix burns a full browser session
(and thousands of tokens) to answer "is there a nibbler?"; after this build,
one call returns twenty lines.

The domain owns the build and the testing because execution *is* browser
automation — the procedures must be tested against the live site, and their
success must be verified against live account state, never simulated.

## Site ground truth (explored live by Felix, 2026-11-07, signed-in account)
- `app.chicagotoollibrary.org` — server-rendered HTML. **No API, JSON, RSS or
  data endpoint was found anywhere.** All procedures are HTML distillation.
- Catalog: 4,046 items, 20/page. Search: `/items?query=<terms>&commit=Submit+Search`
  (parameter is `query=`; header box Enter key does NOT submit — click only).
  Filters: `available=1`, `category=<id>` (Project Type / Tool Type trees),
  `staff_approval_required=true`. Sorts: `sort=name|number|added`, relevance
  after a search. **No brand/location/price facets.**
- Search-result card exposes: photo, title, status badge (Available / Checked
  Out + "Due in N days / tomorrow / today" / Overdue / In Maintenance),
  C-Tool tag, **item number** (e.g. `A-286` — the stable identifier), 1–3 spec
  chips, brand/model text, category links, and an "N holds" badge when holds
  exist. Cards do NOT expose exact due dates, location, or queue length.
- Item page: `/items/<numeric record id>` (separate from the item number;
  return both). Exactly **1 photo** per item. Fields when present: area/shelf
  location, size, voltage/strength, power source, brand, model, "More info"
  external links (manuals, guides), category links, quantity ("2 in stock"),
  prose description incl. an "Includes:" list, notes/restrictions (C-Tool
  rules), and a spec table on some items (torque, chuck, weight, dimensions…).
  Absent everywhere: loan period (site-wide policy is 1–2 weeks, renewal +1
  week), condition notes, next-available date, related items.
- **Copies are separate records.** The same tool exists as many item numbers
  (e.g. ~90 "cordless impact driver" results, many DeWalt DCF885). There is no
  grouping on the site — grouping is our procedure's job (see `ctl.search`).
- Holds: `/account/holds`. Placing = **one click on "Place a hold", NO
  confirmation step** (see Incident — this bit us during exploration).
  Available item → hold is ready, "schedule an appointment to pick up by
  <date>" — normally 1 week, **next open day for high-demand items**.
  Checked-out item → waitlist; the item page states your would-be position
  ("you will be number 1 on the waiting list") *before* you place it, and the
  library emails you when it's your turn; you then have 1 week to pick up.
  Holds page itself shows NO queue position, only status + pickup-by date.
  Actions per hold: Schedule Appointment, Remove Hold (see Open Questions —
  its confirmation step did not surface to automation).
- Appointments ARE the reservation system: `/account/appointments`,
  new at `/account/appointments/new` (from a hold: `?hold_id=<id>`). One form:
  checkboxes of loans to return + ready holds to pick up, project note, and a
  single date+window dropdown — open Wed–Sun only (closed Mon/Tue), 3 windows
  per day (Wed/Thu 12–2, 2–4:30, 4:30–7; Fri/Sat/Sun 10–12, 12–2, 2–4).
  Existing appointments are changed via a "Modify Appointment" button
  (UI unverified — no live appointment existed to inspect).
- Loans: `/account/loans` — per loan: photo, title, item number, due state
  ("Due tomorrow", "Due Sun 11/15 (renewed 1 time)"), one action button:
  "Renew Loan" (instant items) or "Request Renewal" (staff-approved), plus
  "Renew All". After action, state text ("Renewal requested") replaces the
  button. No fines/fees/balance shown anywhere. Loan history at
  `/account/loans/history` — one long page back to May 2023, per entry
  "Checked out MM/DD/YYYY, returned MM/DD/YYYY". Hold history at
  `/account/holds/history` (holds that became checkouts only).
- Account: `/account/member` — membership status, expiry, C-Tools approval
  state. **No inbox/messages/notifications on the site** — everything from
  the library arrives by email.
- **No watch / favorite / notify-me feature exists anywhere on the site.**
  The only built-in tracking of an unavailable item is placing a hold.
  Watching (Procedure 7) is therefore net-new value, built by the domain.

## Design rules (all procedures)
1. **Token-minimal returns.** Compact JSON, capped lists, photo as URL (never
   binary), no prose descriptions unless asked (`detail=true` on item).
   Server-side parsing and grouping; Felix never sees page HTML.
2. **Verified, never simulated.** Every mutation re-reads the authoritative
   page afterwards and returns the observed state + the site's banner text.
3. **Idempotent.** Re-calling renew on an already-renewed/requested item,
   hold on an already-held item, etc. returns the existing state, no
   duplicate action.
4. **Single-click danger gate.** "Place a hold", "Renew", "Schedule
   Appointment" all commit in ONE click with no site confirmation. Mutating
   procedures therefore require an explicit `confirm:true` from Felix, and
   Felix only sends it on Gustavo's authorization. A call without it is a
   dry run returning what *would* happen (incl. would-be waitlist position).
5. **Stable keys.** Address items by item number (`A-286`); carry the numeric
   record id alongside. Cache item detail (not status) 24 h — catalog data
   is slow-moving; status/due/holds are always live.
6. **Auth stays domain-side.** Gustavo's saved Tool Library login / persistent
   profile only. No credentials in code, params, logs, or returns.

## Procedures
### 1. `ctl.search` — the workhorse
Params: `query`, `available_only`, `category`, `sort`, `limit` (default 10),
`group_copies` (default true).
Returns: `total_found`, and grouped results — one entry per distinct
title+brand+model with a `copies[]` list, each copy: `item_no`, `record_id`,
`status`, `due` (relative chip + best-derived date), `holds` count, `photo_url`,
`url`; group header carries brand/model, spec chips, categories, `c_tool`,
`n_available / n_total`.

### 2. `ctl.item` — full retrieval of one tool
Params: `item_no` (or `record_id`).
Returns everything the page has: `photo_url`, `description` (verbatim,
incl. Includes list), `spec_table` {}, `location` (area/shelf), `size`,
`power`, `brand`, `model`, `more_info` links, `categories`, `in_stock` qty,
`status`, `due`, `holds` count, `waitlist_position_if_held_now` (when checked
out), restrictions/notes (C-Tool, staff approval), and Gustavo's own state on
it: `your_loan` (due, renewal state) / `your_hold` (pickup-by, hold id) — so
one call answers "what is it, can I get it, and do I already have it?".

### 3. `ctl.loans` / `ctl.loan_history`
`loans`: current loans (item, due date, renewed count, renewal state),
count, next due date. `loan_history`: paged (`limit`/`offset`), per entry
checked-out / returned dates — input for borrowing-pattern questions.

### 4. `ctl.renew`
Params: `item_nos[]` or `all:true`, `confirm:true`.
Per item returns: `renewed_instant` + new due date, or
`renewal_requested` (staff decision pending, library emails the result), or
failure + site reason. Verified by re-reading `/account/loans`.
(Baseline from Felix's manual run 2026-11-07: hole saw A-286 renewed
instantly to Sun 2026-11-15; five other items went to requested/pending.)

### 5. `ctl.holds` / `ctl.hold_place` / `ctl.hold_remove`
- `holds`: list — item, status, pickup-by date, hold id, appointment linked?
- `hold_place` (mutation, gated per Rule 4): returns hold id, ready-vs-
  waitlist, queue position if waitlisted, pickup-by date / window type
  (standard 1-week vs high-demand next-open-day), verified on `/account/holds`.
- `hold_remove` (mutation): returns verified removal. **Builder must solve
  the confirmation step** that did not surface to automation on 2026-11-07.

### 6. `ctl.appointment_book` / `ctl.appointment_modify`
Params: `pickup_hold_ids[]`, `return_item_nos[]`, preferred
`date` / `window` (or "first available"), `project_note`.
Returns the booked date+window and items, verified on `/account/appointments`.
Modify/cancel: builder first maps the Modify Appointment UI against one real
appointment Gustavo authorizes, then exposes the same contract.

### 7. `ctl.watch_*` — monitoring (Gustavo's priority; site has none)
Server-side watch registry + **deterministic poller in the domain** (no LLM,
no Felix tokens). Polls run distilled item checks on a cadence (default
daily; configurable per watch, e.g. 2×/day for a hot item).
- `ctl.watch_add`: by `item_no` **or by group** (title/brand/model — watch
  every copy, alert on the first that frees up). Params: `notify_on`
  [available, holds_changed, due_passed, position_one], `cadence`.
- Each poll stores a snapshot: timestamp, per-copy status, due chip/date,
  holds count. From the snapshot stream, derive the **pattern record**:
  observed loan lengths (status + due progression, return events), how long
  returned items sit before the next checkout, hold pickup windows actually
  observed (1 week standard / next-day high-demand), holds-count churn,
  time-of-week effects.
- `ctl.watch_status`: returns the timeline + stats for a watched item/group:
  current state, last change, observed loan/hold durations so far, and the
  honest limits below.
- Alerts go domain → Felix via Faifo when a notify condition fires (esp.
  **available** and **you would be #1 on the waitlist**), with the item
  payload from `ctl.item` attached so Felix can present photo + details
  immediately.
- **Honest limits to state in every watch return:** the site exposes only
  status, a relative due chip, and a holds count — no other members'
  checkout timestamps, no full queue, no estimated waits. Patterns are
  inferred at poll-cadence resolution; the procedure says what it observed
  and over what window, never a fabricated prediction.

### 8. `ctl.account`
Cheap health check: membership status/expiry, C-Tools approved?, counts
(loans, holds, next due), library open days/hours — for pre-flight checks
before hold/appointment calls.

## Incident that must shape the build (2026-11-07)
During Felix's read-only exploration, clicking "Place a hold" on A-286 to
inspect the flow **placed a real hold instantly — there is no confirmation
screen**. Consequences baked into this spec: Rule 4's confirm gate, and:
**the builder must never test `hold_place` / `hold_remove` on a live item
without Gustavo authorizing that specific test item.** A-286's accidental
hold (hold_id 121226) also exposed that Remove Hold's confirmation does not
surface to automation — Procedure 5's open problem.

## Acceptance stages (Felix verifies each against live state)
1. Read-only: `ctl.search` + `ctl.item` match the live site on 3 spot items
   (one available, one checked out to Gustavo, one checked out to another).
2. `ctl.loans` + `ctl.renew` reproduce Felix's 2026-11-07 manual results.
3. Hold place/remove on ONE item Gustavo names for the test.
4. Appointment book/modify on one real pickup Gustavo authorizes.
5. Watch: one item watched for a week; `watch_status` timeline matches
   spot-checked live states, and an availability alert round-trips to Felix.

## Open questions for the builder
- Pagination query parameter for `/items` (not captured) — trivial to map.
- Remove Hold confirmation mechanism (dialog? JS confirm? — see Incident).
- Modify Appointment UI (needs one live appointment to inspect).
- Is the HTML structure a known platform (MyTurn-style) with stable markup
  the domain already has patterns for?
