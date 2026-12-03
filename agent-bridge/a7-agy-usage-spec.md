# A7 extension: agy usage as a separate cost line — build spec

**Build:** this is a real task done by Antigravity via `agy` with model
`gemini-pro-orchestrator-neon` (Gustavo, 2026-11-28: merge the A7 tool, then
"use the orchestrator on actual tasks and measure"). Gustavo's requirement:
incorporate agy usage metrics into the overall statistics as a **separate cost
line — no dollar value, but available in the same place for quick checks**
(i.e. in the A7 cost-log snapshots and weekly reports).

## Ground truth (verified live 2026-11-28 — do not assume otherwise)

- Repo: `/home/aylons/projects/faifo`, branch `master` at `c937e84`
  (A7 tool merged 2026-11-28). Existing files: `scripts/a7_cost_log.py`
  (stdlib + `requests` only, executable), `tests/test_a7_cost_log.py`
  (7 unit tests). Data dir: `data/a7-cost-log/` with `snapshots/` and
  `reports/`; the tool reads LiteLLM `GET /spend/logs?summarize=true`
  (proxy-wide and per-key) and `/key/info`. Never print key values or the
  master key (master key via `docker exec litellm printenv LITELLM_MASTER_KEY`,
  never printed).
- **agy usage source (verified by a live probe, hydrogen-low plan mode):**
  run agy with `--output-format stream-json` and each line is a JSON event.
  The `result` event carries `usage = {input_tokens, output_tokens,
  thinking_tokens, cache_read_tokens, total_tokens}` (probe values: input
  27634, output 43, thinking 38, cache_read 0, total 27677). `step_update`
  events carry per-step `usage` of the same shape. Use the `result` event's
  usage; if a run ends without a `result` event, sum the `step_update`
  usages. If neither exists, usage is `null` — never invent numbers.
  Text-mode agy output carries NO usage (the D7 trial log has none).
- **Run to backfill (the D7 trial):** 2026-11-27 22:17:28–22:59:22 CST,
  model `gemini-pro-orchestrator-neon`, exit 0, elapsed 2514 s, usage
  unknown (text mode). It must appear in the agy log as a manual record
  with `usage: null` and a note that it predates the recorder.
- Launch pattern for agy (Félix's side): detached via nohup + log file,
  as user `aylons`, from the faifo repo root, `agy -p "$PROMPT" --mode auto
  --dangerously-skip-permissions --model <id>` (note: `--mode auto` falls
  back to default mode on this host — no terminal sandbox — so do not rely
  on auto-mode behaviour).

## What to build

1. **`scripts/agy_run.py` — the recorder/launcher (new).** The standard way
   Félix launches agy from now on. Usage:
   `python3 scripts/agy_run.py --model <id> --mode <mode> --task "<short label>"
   --prompt-file <path> [--log-file <path>]`
   It must:
   - run agy as a subprocess with `--output-format stream-json`, passing the
     prompt file's contents as `-p`, plus the given model/mode and
     `--dangerously-skip-permissions`;
   - stream agy's output through to its own stdout (so a detached nohup log
     still shows the run) while also capturing it;
   - on completion, append one JSON record to
     `data/a7-cost-log/agy-runs.jsonl`:
     `{timestamp, model, task, exit_code, elapsed_s, usage}` where `usage`
     is the parsed object above or `null`;
   - store only a short task label, never the full prompt (prompts can
     contain paths and sensitive context);
   - work detached (no TTY) and exit with agy's exit code.
2. **A7 cost-log integration.** `scripts/a7_cost_log.py`:
   - snapshot mode includes an `agy` summary: number of runs, total
     elapsed_s, total tokens (input/output/thinking split, only over runs
     with usage present), by model;
   - `--report` gains an **"agy usage" section**: a separate cost line —
     runs, total wall time, total tokens by model — explicitly **no dollar
     value** anywhere in it;
   - a `--backfill-agy` helper (or a small documented manual step) to add
     the D7 trial record above.
3. **Tests.** `tests/test_agy_run.py` (or extend `test_a7_cost_log.py`):
   cover usage parsing from a sample stream-json transcript (result event
   present; result missing → sum of step_updates; neither → null), the
   JSONL append (one record per run, no full prompt stored), and the report
   section rendering with a mix of usage-known and usage-null runs.

## Constraints

- Python 3, stdlib + `requests` only (no new dependencies).
- Read-only against LiteLLM (no key updates, no config changes).
- No key values, master key, or full prompts in any output, snapshot,
  report, or JSONL record (grep for `sk-` finds nothing; grep for a prompt
  fragment finds nothing in the JSONL).
- Work on a branch (e.g. `feat/a7-agy-usage`) in an isolated worktree;
  leave `master` untouched. Do not merge — Félix reviews and merges.

## Acceptance (Félix verifies personally, no simulation)

- (a) A probe run through `scripts/agy_run.py` produces a JSONL record
      with the right model, exit 0, elapsed_s > 0, and usage matching the
      run's `result.usage`.
- (b) `python3 scripts/a7_cost_log.py --report` shows the agy section
      with the probe run and the backfilled trial run.
- (c) A run with no usage in its stream records `usage: null` (never
      invented) and still appears in the report.
- (d) The JSONL contains no full prompt text and no `sk-` values.
- (e) The recorder's own test suite passes, and the existing A7 tests
      still pass.
