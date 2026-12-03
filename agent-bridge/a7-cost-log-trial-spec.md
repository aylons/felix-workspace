# A7 cost-log tooling — Orchestrator trial build spec (D7)

**Trial:** this build is done by Antigravity via `agy` with model `gemini-pro-orchestrator-neon`
(the Orchestrator: switches Carbon/Hydrogen inside one session). Gustavo authorised a
real trial on a genuine build (D7, 2026-11-27). Félix times the run and records its
cost, then compares against Neon/Hydrogen runs of similar work. This spec is the
ground truth for the build; the agent builds to it.

## Goal

A script in the faifo repo, `scripts/a7_cost_log.py`, plus a weekly report generator,
that logs Faifo's LLM spend per captain/key/model for one week and compares it against
the pre-migration 3.8 Flash baseline (acceptance A7 of the Gemini 4 plan).

## Inputs (ground truth — verify, don't assume)

- LiteLLM proxy at `http://127.0.0.1:4000` on bruno-home (container `litellm`).
  Master key is sourced at runtime via `docker exec litellm printenv LITELLM_MASTER_KEY`
  — never printed, never written to a file.
- Per-captain key files in `/home/aylons/knowledge/litellm_keys/`:
  `svc-scout`, `svc-scout-operator`, `svc-operator`, `svc-browser_automation`,
  `svc-uncle_ho`, `svc-hoankiem`, `svc-printer`, `svc-mcdvoice` (each `$50/30d` cap),
  plus `/home/aylons/knowledge/litellm_opencode.key` (`$50/30d` cap, spend ~$2.50).
- Reference implementation for auth + safe output: `/tmp/litellm_key_admin.py`
  (ops `info` = GET /key/info, `ping` = one chat completion). It prints only
  aliases, models, spend, budgets — never key values. Follow that pattern.
- Per-model spend: research the reliable source and pick one — LiteLLM's spend-logs
  endpoint (`/spend/logs`, if it exposes per-model cost) or the proxy's Postgres DB.
  If neither gives a trustworthy per-model breakdown, say so explicitly and fall
  back to per-key spend only; do not invent per-model numbers.

## What the tool must do

1. **Snapshot (default run):** fetch current spend per key via `/key/info` and
   per-model spend via the source chosen above; write a timestamped JSON snapshot
   to `data/a7-cost-log/snapshots/YYYY-MM-DDTHHMMSSZ.json` (create the dir if needed).
   A second run appends a new snapshot; it never overwrites an earlier one.
2. **Weekly report (`--report`):** read all snapshots from the last 7 days and print
   (and write to `data/a7-cost-log/reports/week-YYYY-Www.md`) a Markdown report with:
   - spend per captain/key (alias, spend, cap, % of cap),
   - spend per model (Hydrogen / Neon / Carbon / deepseek / groq-speed /
     gemini-flash-paid / gemini-3.8-flash / gemini-3.6-flash / others),
   - total for the week, and a comparison against the 3.8 Flash baseline.
3. **Baseline honesty:** the 3.8 Flash baseline is the pre-migration weekly spend
   pattern. Check whether historical spend exists (LiteLLM spend logs / DB) that can
   establish it. If it cannot be established, the report must say so explicitly
   ("no pre-migration baseline available — first week is the reference") and use the
   first week's mix as the reference instead. Never present a guessed baseline as fact.
4. **Secrets:** never print a key value or the master key — only aliases, models,
   spend, budgets. Key values are read from the key files into memory only.
5. **Failure mode:** if LiteLLM is unreachable, exit non-zero with a one-line
   clear error (no traceback dump as the user-facing message).

## Constraints

- Python 3, stdlib + `requests` only (no new dependencies).
- Runs as user `aylons` on bruno-home, from the faifo repo root.
- Read-only against LiteLLM (no key updates, no config changes).
- The script must work when run twice in a row (idempotent snapshot writes).

## Acceptance (Félix verifies personally, no simulation)

- (a) Running `python3 scripts/a7_cost_log.py` produces a snapshot JSON containing
      per-key spend (all 9 keys) and per-model spend (or an explicit per-model
      "unavailable" note if the source doesn't support it).
- (b) Running `python3 scripts/a7_cost_log.py --report` produces a Markdown report
      with the per-key table, the per-model table, and the baseline comparison
      (or the explicit "no baseline yet" note).
- (c) A second snapshot run creates a second file; the first is untouched.
- (d) With LiteLLM stopped (or the proxy URL pointed at a dead port), the script
      exits non-zero with a one-line error.
- (e) No key value or master key appears in any output, snapshot, or report
      (grep for `sk-` finds nothing).

## Trial measurement (Félix's job, not the agent's)

- Wall-clock time of this agy run, and any token/quota usage the CLI reports.
- Comparison: Neon/Hydrogen agy runs of similar spec work (plan-mode reviews
  ~26–28 s; full builds longer). A strict A/B would need the same build twice;
  this trial yields one Orchestrator data point plus a qualitative assessment
  (did the switching help, or waste time?). Report the limitation honestly.
