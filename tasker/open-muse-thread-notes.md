# OpenMuseThread — Tasker proof task for Project Dashboard "Open via Tasker" links

Status: **DELIVERED 2026-11-11 ~22:0x CST — generator fixed directly (see "FIXED DIRECTLY"
section at the end of this file). `open-muse-thread.prj.xml` now exists and PASSED the full
acceptance inspection (standalone, exact task name, Flash 548 + Set Clipboard 105, no Profile,
validator valid:true). Remaining step is only the on-phone import + tap test.**

Historical context for the pre-fix state: the generator originally could not produce this task,
and no XML was saved at that time, deliberately — neither generation attempt passed
inspection, and saving a defective file under the deliverable name would invite a bad import
(the exact trap that burned two hand-written files in October).

## What the task needs to do (v1 proof)

Invoked from the dashboard via
`tasker://assistantactions?task=OpenMuseThread&par1=<URL-encoded thread title>&par2=<chat_id>`
(title arrives as `%par1`, chat_id as `%par2`). Task name must be exactly `OpenMuseThread`.
Actions: (1) Flash "Opening Muse thread: %par1", (2) Set Clipboard to `%par1`,
(3) Launch Muse app — **skipped by design**: Muse's Android package name could not be
verified from any reliable source (not in `~/docs`, not in memory), and guessing a package
name was explicitly out of bounds.

## Generation attempts (developer.tasker_generate, target `developer`)

Submitted via `~/workspace/agent-bridge/felix_axi_dispatch.py` using structured params —
the same format as the verified 2026-10-29 run (req_ff7188cfcee8, whose params I recovered
from the bridge record before submitting).

- **Attempt 1 — req_d422148a9ce9** (trace_a3915c6c1e76), 2026-11-11 ~21:38 CST.
  Params: profile_name/task_name/project_name "OpenMuseThread", trigger_type "none",
  actions flash (text "Opening Muse thread: %par1") + set_clipboard (text "%par1").
- **Attempt 2 — req_30394521ef25** (trace_0d33869bea6c), clarified retry.
  Changes: clipboard action re-specified under its official name `setClipboard`
  (options text/append, per tasker.joaoapps.com), explicit standalone flags
  (standalone/standalone_task/create_profile:false), trigger_type "manual", and a
  trigger_config description stating in plain words: no Profile element, no Event 461,
  task `<nme>` exactly "OpenMuseThread". Result was byte-for-byte the same shape —
  the generator ignores all of those fields.

Both results remain retrievable from the bridge by req_id (GET /v2/axi/requests/<id>),
same as the Oct 29 records.

## Inspection findings (both attempts, read line-by-line)

What was RIGHT:
- `<TaskerData tv="6.2.22">` hierarchy, well-formed, Project named OpenMuseThread.
- Flash action is real: `<code>548</code>` with `<Str sr="arg0">Opening Muse thread: %par1</Str>`
  — correct code, argument carried, `%par1` intact.

What FAILED (any one is disqualifying):
1. **Set Clipboard is a code-0 no-op in both attempts** — `<code>0</code>` with a stray
   `<Str sr="text">%par1</Str>`. The generator's action map knows say (559) and flash (548)
   but has no clipboard action under either spelling (`set_clipboard`, `setClipboard`).
   Its own validator correctly returned `valid:false`, "Action has code 0 (no-op action)",
   status "error" — the validator is honest; the action vocabulary is the gap.
2. **Task name is wrong**: `<nme>Say Notification - OpenMuseThread</nme>` — a fixed
   template name. The assistantactions URI addresses a task by its exact name, so
   `task=OpenMuseThread` would not find this task.
3. **An unwanted Profile is always emitted**: a Notification event (code 461) with ALL
   filter args empty — i.e. it would fire the task on *every* notification if imported
   and enabled. No profile was requested; none should exist.

## Why this is a generator limit, not a spec problem

Level-2 discover for `developer.tasker_generate` (checked live 2026-11-11) gives the
signature `(profile_name: str, app_package?, trigger_type?, trigger_config?, actions?,
tts_engine?, tts_pitch?, export_gdrive?)`. There is **no task_name parameter and no
standalone/no-profile mode**; trigger_type examples are all profile triggers
(notification, http_request, intent, bt_connected, time). The procedure is a
notification-profile generator by design — the Oct 29 "fix" made it emit valid
TaskerData for that one shape; it was never a general task generator.

## Filed with bancada (2026-11-11 ~21:45–21:50 CST, Felix, on Gustavo's instruction)

Gap report text: `~/workspace/agent-bridge/bancada_tasker_gaps_2026-11-11.txt`. Two routes used:

1. **Captain consult — req_e566c968be88** (trace_f6d610a6ad85), `developer.captain_consult`,
   params {query: full gap report, caller: "felix", auto_evolve: true}, addressed to Santos
   Dumont by name. Submitted HTTP 202 QUEUED; COMPLETED within ~1 minute.
   **Verdict: engaged on diagnosis, but degraded, and it spawned no build.**
   - Real engagement: the analysis names the actual source files —
     `services/developer/android/tasker_ast.py` (missing action mappings) and
     `services/developer/android/tasker_generator.py` (hardcoded 'Say Notification - '
     prefix, unconditional Profile wrapper with event 461) — and supplies the correct real
     Tasker codes that the filing deliberately did not state: Set Clipboard = 105,
     Launch App = 20. Feasibility verdict REQUIRES_HACKER_BUILD;
     recommended_procedure developer.execute_task.
   - But: `degraded_mode: true` (LIVE_LLM_UNAVAILABLE), the acknowledgment block contains a
     literal [QUERY_ECHO: ...] of the filing, and `proposed_action` was ANSWER_COMPLETE with
     `spawned_req_id: null` — despite auto_evolve:true it created NO build task. On its own
     this consult would have stalled the work again.
2. **Work order — req_a7c0505b5fba** (trace_f3d722d4b466), `developer.execute_task`,
   params {prompt: same spec as a work order, workspace_mode: "scratch"}, submitted via
   felix_axi_dispatch.py (queued submit route, HTTP 202 QUEUED — no connection drops).
   It then COMPLETED within ~a minute, but the result is a **synthesized echo, not a
   build**: runner_output = {synthesized: true, prompt: <the full work-order prompt echoed
   verbatim>, target_files: []}, workspace scratch_req_a7c0505b5fba, model litellm/deepseek.
   No files, no code changes, no verification output.

**Net state:** the three gaps are now on bancada's record twice, with a correct captain-level
root-cause diagnosis, but there is NO evidence any fix has been built. The generator must be
assumed unchanged until Felix's acceptance re-test passes: regenerate OpenMuseThread
(Flash + Set Clipboard, standalone) and see tv="6.2.22", <nme> exactly "OpenMuseThread",
no Profile, no code-0 actions, validator valid:true. That re-test is the next step and has
NOT been run yet.

## Remaining routes (parent/Gustavo decision)

- **A. Bancada fix**: file the three gaps with Santos Dumont (clipboard action in the
  action map; a standalone-task mode or task_name parameter; suppress the profile when
  none is requested). Same pattern as the Oct 29 generator fix, which did land.
- **B. Build the task by hand in the Tasker UI on the phone** (~6 taps, no XML):
  Tasks tab → + → name `OpenMuseThread` → + Alert → Flash, text
  `Opening Muse thread: %par1` → + Variables → Set Clipboard, text `%par1`.
  Fastest path to a live proof tonight; nothing to import.
- **C. Import-and-repair is NOT recommended**: even if the attempt XML were imported,
  the clipboard step would arrive as a no-op and the empty-filter profile would need
  deleting — more cleanup than building by hand (route B).

## On-phone steps once a good task exists (route A or B)

1. Import the .prj.xml (route A) or build the task (route B); confirm a task named
   exactly `OpenMuseThread` exists and any stray profile is absent/disabled.
2. Open the Project Dashboard, tap an "Open via Tasker" link on any project card.
3. Confirm: the Flash toast shows "Opening Muse thread: <that thread's title>", and
   pasting anywhere yields the thread title (clipboard step working).
4. Only then: v2 adds the Muse launch + AutoInput search-and-tap steps (depends on
   whether AutoInput is installed, still unknown, and on Muse's package name).

## FIXED DIRECTLY (2026-11-11 ~21:50–22:05 CST, Gustavo's direct order — "Fix this directly then, using agy")

Gustavo overrode the captain path: Felix fixed bancada's code directly on bruno-home with
Antigravity (agy, model gemini-4-argon, --mode accept-edits) writing the code; Felix spec'd it,
reviewed every diff line, ran tests, deployed, and ran the acceptance test himself.

- **Repo**: /home/aylons/projects/faifo (bruno-home). Branch `fix/tasker-standalone-actions`,
  commit **909705c**, fast-forwarded to master (master was 2f70e3f). 4 files, +202/−34.
- **Diff summary**:
  - `services/developer/android/tasker_ast.py`: added `TaskerAction.set_clipboard()` (code 105,
    args arg0=text Str, arg1=append Int) and `TaskerAction.launch_app()` (code 20, arg0=package,
    arg1=0, arg2=data). Added `TaskerProject.standalone` flag: in the tasker_6 serializer it emits
    `<pids>0</pids>` and omits the `<Profile>` block entirely. The "Say Notification - " default
    task naming is UNCHANGED when task_name is not passed.
  - `services/developer/android/tasker_generator.py`: `generate_tasker_project` gained
    `task_name` and `standalone` params (standalone forces non-legacy tasker_6 output and passes
    both through to TaskerProject). Action dispatch gained `set_clipboard`/`setclipboard`/
    `clipboard` (or code 105) and `launch_app`/`launchapp`/`launch` (or code 20) branches before
    the generic fallback. `validate_tasker_xml`: zero profiles is no longer an error when the
    Project's `<pids>` is "0" — it emits warning "Standalone task export (no profiles)" instead;
    all other checks (code-0, Say args) unchanged.
  - `services/developer/connector.py`: `handle_tasker_generate` reads `task_name` and
    `standalone` params; `trigger_type` in ("none","standalone","manual") also implies
    standalone; in standalone mode task_name defaults to profile_name. Result dict now echoes
    task_name/standalone. Registered signature + params_schema updated to match.
  - `tests/test_tasker_standalone.py` (new): 4 tests — standalone OpenMuseThread shape,
    clipboard by code 105, launch_app code 20, non-standalone default unchanged.
- **Tests (run by Felix as aylons)**: test_tasker_standalone + test_developer_domain +
  test_operator_developer_e2e all pass (part of a 38-test run: 37 passed). The single failure,
  test_captain_triage_and_mcp.py::test_felix_edge_async_triage_and_dual_delivery, fails
  IDENTICALLY on unmodified master (verified in a clean worktree of 2f70e3f) — pre-existing,
  unrelated to this change.
- **Deploy**: `systemctl restart faifo-felix-edge.service faifo-worker-relay.service`.
  Worker-relay restarted cleanly; felix-edge hung ~2 min in stop-sigterm (long-poll clients)
  then came back on a new PID running master 909705c. Both active.
- **Acceptance (the settling test) — req_54da80aa8793** (trace_25758604833c), caller felix via
  felix_axi_dispatch.py, params {profile_name: "OpenMuseThread", task_name: "OpenMuseThread",
  standalone: true, app_package: "", actions: [{type: flash, text: "Opening Muse thread: %par1"},
  {type: set_clipboard, text: "%par1"}]}. Result status "ok". Felix's independent programmatic
  inspection: **ALL 11 checks PASS** — TaskerData tv="6.2.22"; NO <Profile>; task <nme> exactly
  "OpenMuseThread"; exactly 2 actions; Flash code 548 arg0 "Opening Muse thread: %par1";
  Set Clipboard code 105 (not 0) arg0 "%par1" + arg1 Int 0; Project <pids>0</pids>. Service
  validator: valid:true, errors [], warnings ["Standalone task export (no profiles)"],
  profiles 0, tasks 1, actions 2. Passing XML saved to ~/workspace/tasker/open-muse-thread.prj.xml.
- **Live regression — req_93719b1da242**: speak-felix notification shape regenerated through the
  deployed service: Profile with Event 461 present, task name still "Say Notification - Speak
  Felix Messages", Say 559 with arg0 "%evtprm2. %evtprm3", valid:true, no warnings. Unchanged.
- **Final standalone call shape**: developer.tasker_generate with params
  {profile_name: <project name>, task_name: <exact task name>, standalone: true,
   actions: [{type|code, ...}]} — trigger_type "none"/"standalone"/"manual" also works.
  Action vocabulary now includes set_clipboard (105) and launch_app (20) alongside
  say (559), flash (548), http_request (339), variable_set (547), javascriptlet (129),
  run_shell (123).
- **Still open (phone side only)**: import open-muse-thread.prj.xml on the Pixel, tap a dashboard
  "Open via Tasker" link, confirm Flash + clipboard. v2 (Launch App + AutoInput) still needs
  Muse's Android package name and AutoInput presence confirmed.
