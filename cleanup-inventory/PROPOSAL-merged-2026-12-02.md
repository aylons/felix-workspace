# The Great Inventory & Cleanup — Merged Proposal
Merged by Félix from Félix's draft + Regis's co-draft + Regis's LiveIt revision, 2026-12-02. For Gustavo's approval. No scavenging, moving, or deleting happens before his yes.

## The problem, in his words
Too many open loops — incomplete tasks, half-decisions, ideas, needs, watches, hunts, paused threads — scattered across every system, and the clutter itself is the burden. His instruction: pull everything into one inventory, do the cleanup in one place, regardless of best-practice arguments for keeping systems separate.

## The one place
- One master inventory in org format: `~/workspace/cleanup-inventory/INVENTORY.org`. Every open loop appears exactly once, with its source noted. During the cleanup this file is the source of truth.
- **One hard constraint (Regis, not negotiable):** Argonne work content does not cross to the personal side. Work items are written by Regis on the ANL side, personal items by Félix; only counts and one-line sanitized summaries cross. Gustavo still sees everything in one place.
- After triage, survivors move to their living homes (decided below); the inventory remains the audit trail of every kill, merge, and park, so nothing silently disappears.

## Item shape
What it is · source · source link · type (task / project / idea / need / watch / decision / blocked) · owner (Gustavo / Félix / Regis / other) · state (active / paused / stale / dead) · last touched · next action · deadline · verdict.

## Verdicts and kill criteria (Regis's defaults, aggressive — the clutter is the problem)
- **KILL, auto-proposed:** duplicates; superseded; done-but-never-closed; items that belong to someone else; notifications that are not tasks; anything with no next action AND untouched over 60 days. Every proposed kill carries a one-line reason.
- **PARK, the default for ideas:** every idea and "someday" item with no deadline. Parked means out of his head, not lost, with a review date.
- **KEEP only with:** an owner + a next action + a deadline or a reason it matters this month.
- Before any old item is surfaced as open, verify it is really open (sent mail, journal) — stale loops are noise too.
- **Nothing is killed on Félix's or Regis's word alone.** Gustavo approves each kill batch.

## How Gustavo's part works (built around how he works)
- Batches of **10–15 items**, pre-sorted, each with the recommended verdict. He answers in one line ("all yes except 3, 7").
- At most **one batch per pomodoro, two per day**, and only in a dedicated planning pomodoro — never inside work pomodoros. A wall of ~137 items would recreate the clutter.
- Decision-ready only: bottom line, recommendation, why, deadline. Habits before software; calm and gradual; one or two nudges at a time.
- Guardrail for Félix and Regis both: this must not become a tool-building project. One org file, not a new system.

## LiveIt (folded in per Regis's revision)
- The sweep pulls LiveIt fully via Félix's reverse-engineered client — counts and items, exact and cheap.
- **Safety first:** the API is unofficial. Before ANY delete, a full export snapshot (JSON) is taken as a restore point; deletes happen only inside Gustavo-approved batches; every write is logged. If the backend changes, the plan does not depend on the API — create/delete are conveniences, not requirements.
- **Asymmetry handled:** the changes that need his taps in the app (Area merges, task moves the API can't do) are collected into ONE short in-app session, 10–15 minutes, as a numbered checklist — not sprinkled across batches.
- The 7 pending LiveIt structure decisions (from Nov 28) are absorbed into the triage batches with a recommended default each — never asked twice.
- **End-state homes — DECIDED by Gustavo, 2026-12-02, corrected 15:30 CST:** all personal stuff lives in **LiveIt**; work things live in **org**. LiveIt's scope is exactly: task management, schedule, journal, habits. **Technical details do NOT go to LiveIt** — how toam is structured, the Home Assistant setup, and all technical reference material stay in the org reference system (the canonical toam reference on bruno-home). Non-action stores unchanged: Félix's trackers for hunts/watches, the canonical reference for house facts.

## Phases
- **Phase 0 (now):** this proposal. His yes starts Phase 1.
- **Phase 1 — sweep, read-only, one shot:** every source below, both sides in parallel. First deliverable is **counts per source + 3 example items each** — he sees the size of the pile before any detail.
  Sources: LiveIt (full pull) · Félix's goal trackers (~137 active items) · Félix's memory (open threads, ~20 paused repair threads, undecided items, open contradictions) · deadline/reply email (both Gmail accounts) · Muse Mail · Faifo/bridge queues and pending agent decisions · house reference unknowns + Home Assistant known-down items · house goals and every deal watch/radar · money (YNAB project, gift-card register, claims/deadlines, banking work) · family logistics (Leo passports/school, in-law visit, Hiển Anh's WhatsApp-channel requests) · ideas and pending proposals.
- **Phase 2 — triage:** dedupe/merge across systems; kill, park, and keep batches as above. Source-by-source, ordered by **weight on his head, not by size** — he picks the first source from the counts (Regis's guess: personal admin/money and deadline mail). Target: backlog triaged in about 2 weeks, without eating work time.
- **Phase 3 — execute:** each system ends matching the inventory exactly; LiveIt per the safety rules above; trackers/memory corrected in place; queues answered, cancelled, or escalated. After-counts reported.
- **Phase 4 — keep it from regrowing:** intake rule — any new open loop is captured into the inventory within a day by Félix or Regis, not by Gustavo — plus a weekly 1-pomodoro review of the counts.

## Open for Gustavo (two, both can wait for the planning pomodoro)
1. Where the master file lives — Regis proposes his org/ on uptown, next to the agenda; Félix's working copy starts in `~/workspace/cleanup-inventory/` either way.
2. Kill aggressiveness — the proposal is aggressive-with-PARK-as-safety-net, as above.
(Answered 2026-12-02: end-state homes — personal in LiveIt (tasks, schedule, journal, habits only), work in org, technical reference stays in the org reference system, never LiveIt.)

## Approvals this proposal asks for
One yes to: the shape, the kill defaults, the batch rhythm, and Phase 1 (read-only sweep + counts). Kills, merges, and the LiveIt-vs-org decision each come back as their own batches later.
