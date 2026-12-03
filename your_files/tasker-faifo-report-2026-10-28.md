# Tasker “Speak Felix messages” — full report for prompting an agent directly
Prepared by Felix, Wed 2026-10-28 ~23:20 CDT, for Gustavo Bruno.

## 1. Objective
A functional, importable Tasker project (.prj.xml) for Gustavo's Pixel 11 Pro running
Tasker 6.2.22 that, while he is driving, speaks Muse/Felix chat notifications aloud
with Android TTS:
- Trigger: Notification event, Muse-app notifications only
- Action: Tasker Say (action code 559) speaking the notification title + text,
  i.e. `%evtprm2. %evtprm3`
A third bad file is not acceptable — see history.

## 2. History (Oct 23)
- Felix hand-wrote the Tasker XML twice; BOTH imports failed on the phone:
  - v1 `tasker-speak-felix.xml` → import error: “no Project found”
  - v2 `speak-felix.prj.xml` (with a `<TaskerData tv="6.2.22">` + `<Project>` wrapper)
    → import error: “the import project contained bad data”
  - Files are on Felix's side at `~/workspace/your_files/` (names above).
  - Standing conclusion from Oct 23: hand-guessed Tasker XML does not work; the file
    needs to be built/validated against a genuine Tasker 6.x export structure.
- Routing history: the build was first misrouted to `system_developer` (AXI 422,
  unknown endpoint) and to Scout Captain (req_00176064a928). Gustavo corrected this:
  Android/Tasker was an UNOWNED domain in Faifo, Scout must NOT be handed it
  (“not his job”). The domain question went to Uncle Ho / hoankiem
  (req_0b2c2433af26); Uncle Ho ruled the proposal reasonable, detected the capability
  gap (no local Tasker-XML linting/test harness for external agents), and escalated
  to Gustavo on Telegram (operator ticket req_62fbac266a4c, approval token uycho6).
- Interim workaround in use since Oct 23: Felix sends voice-note audio clips while
  Gustavo drives. That works but is manual per message; the Tasker automation is the
  real fix.

## 3. What changed — the bancada domain now exists (verified Oct 28, live)
`POST /v2/axi/discover {"level":2}` → 200, 50 procedures. A `developer` endpoint
(domain “bancada”, captain: Santos Dumont — per Gustavo) is ONLINE with:
- `developer.tasker_generate` (deterministic) — “Generates validated Android Tasker
  .prj.xml project files with optional Google Drive export.”
  Params: profile_name (required), app_package?, trigger_type? (notification /
  http_request / intent / bt_connected / time), trigger_config?, actions? (list of
  dicts), tts_engine?, tts_pitch?, export_gdrive?
  Returns: status, xml, validation{valid, errors, profiles, tasks, actions},
  profile_name, app_package, gdrive_url
- `developer.android_scaffold` — scaffolds Kotlin/PWA/Tasker projects
  (project_type: tasker_project)
- `developer.captain_consult` — generic consult endpoint for the domain
  (query, caller?, context_refs?, auto_evolve?)
- `developer.execute_task` — agentic engineering task, blocking
  (prompt, workspace_mode?, repo_name?, target_files?, test_cmd?, model_tier?, req_id?)
- `developer.review_code` — static review incl. XML
- `developer.validate_code`, `developer.run_ephemeral`,
  `developer.generate_axi_client` (can generate Tasker HTTP profiles)

## 4. What Felix ran on Oct 28, and the verified results
All via `POST https://ssh.aylons.com/v2/axi/submit`, caller “felix”,
target “developer”.

### 4a. developer.tasker_generate — ran twice, COMPLETED, output NOT functional
- req_9dee1a2a5659 — params: profile_name “Speak Felix Messages”,
  trigger_type “notification”, trigger_config with Muse app/title filters,
  actions [Say %evtprm2. %evtprm3, plus a muse-filter condition]
- req_9bec43fe2499 — params: same profile/trigger, actions
  [{code: 559, name: “Say”, arg0/text: “%evtprm2. %evtprm3”}]
- Both returned status ok and `validation: {valid: true, errors: []}`.
- Verified defects in the actual returned XML (Felix read it, did not just trust
  the validator):
  1. App filter is hardcoded: `<val>com.example.app</val>` in the notification
     event's ConditionList. Caller-supplied app_package / filters are ignored or
     defaulted; result field app_package = “com.example.app”.
  2. Action arguments are dropped. In req_9bec43fe2499 the Say action is emitted as:
     `<Action sr="act559" ve="7"><code>559</code><Img></Img><lbl></lbl></Action>`
     — code 559 survives, but there is NO `<Str sr="arg0">` text argument, so the
     action would say nothing. In req_9dee1a2a5659, actions without an explicit
     code became `<code>0</code>` no-ops with empty Img/lbl.
  3. Structure is a scaffold, not an export: root is a bare
     `<Project sr="" tv="5.15.4">` (note: TV 5.15.4, phone runs 6.2.22), profile
     uses `<tid>` instead of the task-link structure of a real export, dates are 0.
  Conclusion: tasker_generate's “validation” checks well-formedness/counts only.
  Its current output must NOT be presented as a working, importable project.

### 4b. developer.captain_consult (Santos Dumont) — COMPLETED 3×, all deterministic echoes
- req_c78f4842476a — auto_evolve: false. Asked: can tasker_generate produce this
  directly, or is a real export from the phone needed as template, and if so what
  exactly / how to get it.
- req_677c8e324861 — actually an `agent.dialog` to developer carrying the full
  defect report (see 4c for why); it was processed by the same consult handler.
- req_631b0e4750b3 — auto_evolve: TRUE, addressed straight to Santos Dumont,
  naming the echo problem, asking him to dispatch a generator fix / hand-build,
  or rule that a phone export is required (+ steps), plus the filter question.
- ALL THREE returned the identical result shape:
  `status: "ok", domain: "development"` (note: not “bancada”),
  `analysis: "Identified Android Tasker automation request: " + <the caller's
  query, verbatim>`, `recommended_procedure: "developer.tasker_generate"`.
  No question was answered, no defect was engaged with, no dispatch/evolution is
  visible even with auto_evolve: true. This matches the known degraded-captain
  pattern (deterministic fallback consult instead of the live LLM consult) seen
  on Scout's captain in October. As of Oct 28, the bancada captain consult is a
  triage echo that points back at the broken generator — a loop.

### 4c. developer.execute_task — submission UNCONFIRMED / failed
- One submit with the full defect report as the prompt, workspace_mode “scratch”,
  target_files [“speak-felix.prj.xml”] failed 3 attempts in a row:
  “Remote end closed connection without response.” No req_id was ever returned.
  Treat it as NOT submitted (outcome unknown server-side; no request record was
  handed back). This is why the defect report was re-sent via agent.dialog
  (req_677c8e324861, confirmed QUEUED → COMPLETED as an echo, above).

## 5. Acceptance criteria for whoever does this work
A delivered .prj.xml only counts as done if ALL of these hold:
1. It imports cleanly in Tasker 6.2.22 on the Pixel 11 Pro (the real test — Gustavo
   will import it; the Oct 23 errors were “no Project found” / “bad data”).
2. Its Say action actually carries its arguments in the XML: text arg
   (`<Str sr="arg0">%evtprm2. %evtprm3</Str>` or the genuine-export equivalent),
   plus engine/pitch/stream args as a real export writes them.
3. The notification trigger actually filters to the Muse app — no
   `com.example.app` placeholder anywhere in the file.
4. Its structure matches a genuine Tasker 6.x project export (TaskerData/Project/
   Profile/Task linkage as Tasker itself writes it), not a bare scaffold.
5. “Validator says valid” is not evidence of 1–4. Say what the file was checked
   against.

## 6. Open questions the agent must answer
1. Fix path: evolve/fix `developer.tasker_generate` (emit full action args, real
   event structure, configurable app filter) or hand-build the project against a
   genuine export — which one, and where is the resulting file?
2. Template path: is a genuine export from Gustavo's phone required? If yes, give
   the exact minimal steps: what profile/task to create in Tasker's UI, how to
   export it as .prj.xml, where the file lands on the phone, and what Felix should
   send back together with it.
3. Filter question: the Muse app's Android package name is not known to Felix.
   Is the correct filter the notification event's app/title match, or is the
   package name required — and how does Gustavo find the package name on the phone
   if it is?

## 7. Routing rules (do not violate)
- Android/Tasker work belongs to the bancada / developer domain ONLY.
- Do NOT route this to Scout — it is not Scout's domain (Gustavo's explicit rule).
- Do NOT re-run `developer.tasker_generate` and present its current output as the
  deliverable; its defects are documented in §4a.
- Do NOT treat a COMPLETED captain consult as an answer; check whether the
  analysis is substantive or an echo of the query (§4b).

## 8. Copy-paste prompt (if you want a single block to hand one agent)
---
You are working in Faifo's bancada (developer) domain; your captain is Santos
Dumont. Task: produce a FUNCTIONAL, importable Tasker project (.prj.xml) for a
Pixel 11 Pro on Tasker 6.2.22 that speaks Muse/Felix chat notifications aloud
while driving: Notification event (Muse app only) → Say action (code 559)
speaking “%evtprm2. %evtprm3”.

Known state, all verified by Felix on 2026-10-28:
1. developer.tasker_generate is broken for this: its output (req_9dee1a2a5659,
   req_9bec43fe2499) claims validation.valid=true but hardcodes the app filter to
   com.example.app, drops all Say arguments (code 559 with no Str arg0 — it would
   say nothing), turns code-less actions into code 0 no-ops, and emits a bare
   <Project tv="5.15.4"> scaffold instead of a genuine Tasker 6.x export.
2. developer.captain_consult is degraded: three consults (req_c78f4842476a
   auto_evolve:false; req_677c8e324861 via agent.dialog; req_631b0e4750b3
   auto_evolve:true) all COMPLETED with an analysis that only echoes the query
   (“Identified Android Tasker automation request: …”) and recommends
   developer.tasker_generate. No dispatch happened.
3. A developer.execute_task submit failed 3× with “Remote end closed connection
   without response”, no req_id returned — treat as never submitted.
4. History: Felix hand-wrote this XML twice in Oct 23; imports failed with
   “no Project found” and “the import project contained bad data”. A third bad
   file is not acceptable.

Do ONE of these and say which:
(A) Fix/evolve tasker_generate, or hand-build the project, so the file has
    complete Say arguments, the real notification-event structure, and a real
    (configurable) Muse app filter, structured like a genuine Tasker 6.2.22
    export — then show what you validated it against (a bare “valid=true” from
    the current validator is not sufficient); or
(B) Rule that a genuine export from Gustavo's phone is required as a template,
    and give the exact minimal steps for him to create and export it in Tasker
    (what to build in the UI, how to export .prj.xml, where the file lands) plus
    what Felix must send back with it.
Also answer: with the Muse app's Android package name unknown, is the right
filter a notification app/title match or the package name — and how does
Gustavo find the package name on his phone if needed?
Do NOT route any of this to Scout; Android/Tasker is not Scout's domain.
---
