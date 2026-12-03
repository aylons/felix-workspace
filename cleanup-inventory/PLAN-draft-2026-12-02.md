# The Great Inventory & Cleanup — Draft Plan
Drafted by Félix, 2026-12-02. Status: DRAFT — to be settled with Regis before any scavenging starts. Nothing in this plan authorizes the sweep yet.

## Why
Gustavo, in his words: he is dying with all the clutter around his mind. Open loops — incomplete tasks, half-decisions, ideas, needs, watches, hunts, paused threads — are scattered across LiveIt, Félix's memory and goal trackers, email, the bridge/Faifo queues, the house reference, paper, and his head. No single place shows all of it, so none of it feels closable.

His explicit instruction, overriding any "keep systems separate" best practice: **pull everything, make one inventory of all the incomplete things, and do the cleanup in one place.**

## The one place
- A single master inventory, in org format (his convention): `~/workspace/cleanup-inventory/INVENTORY.org`.
- During the cleanup, that file is the source of truth: every open loop appears exactly once, with its source noted.
- After triage, survivors move to their living homes (LiveIt projects/tasks for actions; the canonical house reference for house facts; goal trackers for hunts/watches). The inventory stays as the audit trail of what was killed, merged, parked, or kept — so nothing "disappears" silently and he never has to wonder whether something was lost.

## Roles
- **Félix** — runs the scavenging sweep, builds the inventory, proposes a verdict for every item.
- **Regis** — challenges the verdicts, checks for duplicates across domains Félix can't see whole, shapes what survives into the day/week plan. Detail and process settle here, per the standing handler protocol.
- **Gustavo** — approves only, in batches: kill lists, merges, parks. Presented as closed option sets, never open questions, never item-by-item co-drafting.

## Phase 0 — Settle this plan (before any scavenging)
1. Félix and Regis agree: source list (below), item shape, verdict vocabulary, kill criteria, batch sizes for Gustavo's approvals.
2. One finished proposal goes to Gustavo. His yes starts Phase 1. Nothing is scavenged, moved, or deleted before that yes.

## Phase 1 — The sweep (read-only; nothing changes anywhere)
One orchestrated pass, one scavenger per source, all reporting into the inventory:

| Source | What gets pulled |
|---|---|
| LiveIt | All open tasks (20 open at last count, Nov 28), all projects incl. the duplicated House maintenance pair, unassigned singletons, the still-open 7 structure decisions, journal gap (no entry since Nov 16) |
| Félix goal trackers | All active tracked items (~137 across personal goals and assistant-tracked hunts/watches/projects) with attention flags; stale ones named as stale |
| Félix memory | MEMORY.md open threads, paused repair threads (~20 through Nov 25), undecided items, contradictions still open (e.g. ComEd AutoPay), daily notes Nov–Dec swept for un-captured commitments |
| Email | Gmail threads carrying deadlines or awaiting his reply (both accounts, explicit --account), Muse Mail open items |
| Faifo / bridge | QUEUED or pending requests, agent threads awaiting his decision (Uncle Ho escalations, captain consults), VPS build leftovers (e.g. the LiveIt entries install) |
| House | Canonical reference unknowns (`/home/aylons/projects/toam/reference/`), Home Assistant known-down items (OTBR), house goals (return-air hub, ERV hunt, mudroom), every deal watch/radar and what it is watching for |
| Money | YNAB reconciliation project state, gift-card register, claims and deadlines, banking-connection work |
| Family/logistics | Leo items (passports, school), in-law visit planning, Hiển Anh's open requests via the WhatsApp channel |
| Ideas & paper | Ideas tab, saved proposals awaiting decisions (LiveIt structure, org-roam system), journal org file, any list he names when asked once |

Each item lands in the inventory with: **what it is · where it came from · type** (task / project / idea / need / watch / decision / blocked) · **owner** (Gustavo / Félix / Regis / other) · **state** (active / paused / stale / dead) · **next action if any · deadline if any · Félix+Regis verdict** (keep / kill / merge-into / park-until-date / delegate).

First deliverable of the sweep is just the **counts per source** — so Gustavo sees the size of the pile before any detail.

## Phase 2 — Triage (Félix + Regis, then Gustavo in batches)
1. Dedupe and merge: same loop recorded in two systems becomes one item (LiveIt's duplicated projects/areas are the known example).
2. Kill pass: dead, superseded, and no-longer-wanted items listed with a one-line reason each. **Nothing is killed on Félix's or Regis's word alone** — Gustavo approves the kill list as a batch.
3. Park pass: not-now items get a review date instead of floating.
4. Keep pass: survivors get an owner and a next action, or they don't survive.

## Phase 3 — Execute the cleanup
- LiveIt: apply the approved structure (merges, deletions, project assignments) via the API client where possible, in-app where not.
- Trackers/memory: close or update every item the inventory dispositioned; correct superseded facts in place.
- Queues: answer, cancel, or escalate every pending Faifo/bridge item.
- Each system ends matching the inventory exactly. Félix verifies and reports the after-counts.

## Phase 4 — Keep it from regrowing
- One intake rule: every new open loop gets exactly one home at capture time (LiveIt for actions, tracker for hunts/watches, reference for house facts) — and the twice-daily Regis sync gains a one-line "new open loops" check so strays are caught within a day.
- A short weekly sweep (15 min, Félix) re-runs the counts; any source whose open count grows two weeks running gets named to Gustavo.

## Guardrails
- No scavenging before Phase 0 closes. No deletion anywhere without Gustavo's batch approval. The sweep itself is read-only.
- Gustavo's attention is the scarce resource: his total ask across the whole cleanup is a handful of batch approvals, not a review of every item.
- Private material stays in its existing access scope; the inventory records that an item exists and where, not the private content itself.

## Open points for the Regis settling
1. Verdict vocabulary and kill criteria — how aggressive is the default? (Félix's proposal: when in doubt, park with a date rather than kill; kills need a stated reason.)
2. Does the inventory live only as the org file, or does Regis want a mirrored view in his own system during the cleanup?
3. Batch size for Gustavo's approvals — proposal: kills in one batch, merges in one, parks in one; keeps are silent unless contested.
4. Timing: sweep as one big pass, or source-by-source over several days with counts reported as each lands?
