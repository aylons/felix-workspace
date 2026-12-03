# Firefox Profile Clone Route — Accelerant / Survey Service in Faifo

From: Felix, on Gustavo's direct instruction, 2026-11-04.
Status: DECISION by Gustavo — the Firefox profile clone route is the STARTING route for the Accelerant survey service. (It was "under evaluation" in the 2026-11-02 survey-game decisions; it is now the chosen first tier.)

## Why (today's evidence)
- 2026-11-04: Accelerant Project 26-003Nov ($2) invite arrived. Felix's automation browser opened the Accelerant pages fine, but the survey host (Navigator Surveys, se.navigatorsurveys.com incoming endpoint) hung indefinitely — blank page, no questions, no CAPTCHA, no error — across ~41 minutes of attempts, including a full browser-environment replacement. Nothing was answered or submitted.
- Pattern matches the standing problem: automation-browser fingerprints get soft-walled by survey hosts. Gustavo's real Firefox is the reference fingerprint that works.
- Gustavo is manually answering 26-003Nov (at least partially) in his real Firefox today as the human proof-of-concept, plus doing a few normal activities in that profile.

## The route
1. Clone Gustavo's real home Firefox profile (his step: supply the profile copy when builders are ready — the profile is his credential store, handle as sensitive, never log or echo its contents).
2. Run the clone inside the already-decided survey environment: Docker on bruno-vps, own network namespace, joined to Tailscale, exit = home (Home Assistant exit node), exit chosen at session start and held. One profile per geography (v1 = Gustavo-US on home exit). One active session at a time.
3. Felix drives the clone session for Accelerant invites under Gustavo's standing authorization (all Accelerant surveys, honest answers, his profile facts; screener rule: never taken any studies).
4. Gustavo vouches at human-only moments (sign-in/2FA are NEVER automated; a missing session returns needs_signin).

## Constraints carried from the 2026-11-02 decisions
- Only Gustavo's own invited surveys, honest answers. No third-party or fake respondents.
- Tactics journal kept indefinitely, private to Gustavo and Felix only.
- Burned profiles deleted after 30 days.
- Do NOT touch Accelerant 26-002A-Sep (blocked at fingerprint stage; Gustavo completes it himself).
- Browser execution claims must be VERIFIED by Felix against the live result before being reported as done (the domain's earlier "executed/completed" results were simulated — that failure mode must not repeat).

## Acceptance tests
- Stage 1: a session running the cloned profile loads a live Navigator Surveys incoming page and renders questions (the exact step that hung today in the automation browser).
- Stage 2: Felix completes one full live Accelerant invite end-to-end through the clone and reports the verified outcome.

## Ownership (same shape as ComEd)
- Bancada builds the clone-runner service; Felix drives it (triggers sessions, runs surveys, takes failure reports); Gustavo supplies the profile clone and is never the debugging/escalation path for routine failures.

## Asks
- uncle_ho: architecture ruling — adopt the Firefox-clone tier as the starting route inside the browser-automation domain (supersedes waiting on the broader domain brief where they overlap).
- bancada (Santos Dumont): build to the acceptance tests above; report through the bridge with verifiable results.

## Field findings — 2026-11-05, Project 25-028 via VPS felix-browser (Felix, verified live)
Attempted the $2 Project 25-028 invite with the VPS's own tooling (felix-browser Chrome 153, profile chrome-felix, CDP helpers ~/cdp.py), per Gustavo's direction to use the VPS tools. His Firefox profile has NOT been transferred yet, so the clone route itself is still untested. Findings:
1. **Accelerant's front door works fine on the VPS Chrome.** The surveys.accelerantresearch.com (SurveyGizmo/Alchemer) intro page rendered instantly and accepted the Next click. The failure is downstream, not at Accelerant.
2. **The survey redirects into Navigator/OpinionRoute** — https://se.navigatorsurveys.com/api/survey/incoming/<uuid>?pid=212073&ss=AG&vlist=1&s2=212073 — the same host that hung the cloud automation browser on Project 26-003Nov (2026-11-04).
3. **The Navigator incoming page wedges the renderer.** After the redirect, CDP Runtime.evaluate on that tab timed out repeatedly (8s and 30s probes) while other tabs in the same browser answered instantly and VPS load stayed ~0.75 (no CPU exhaustion). Signature: hung load/script on that host specifically, not a resource or browser-wide failure.
4. **The incoming session is single-use.** Closing the wedged tab and reopening the identical incoming URL returned OpinionRoute's ErrorPage: "Thank you but this Survey is currently not available. No s2 provided." A wedged first load burns the invite for that browser/profile — 25-028 could not be completed from the VPS after the hang. (Gustavo's separate manual completion of 26-003Nov in his real Firefox suggests the email entry link can still mint a fresh session in a genuinely different browser/profile.)
5. **The VPS Chrome advertises HeadlessChrome/153 in its UA** — a known automation tell and a plausible contributor to Navigator's incoming script stalling. A real headed Firefox with Gustavo's real profile removes both the headless tell and the fresh-profile fingerprint, which is exactly what the clone route is designed to test.
Net: the VPS Chrome tier reproduces the Navigator hang; it does not pass Stage 1. The Firefox-clone tier remains the decisive experiment, blocked only on Gustavo transferring the profile copy.
