# Hiển Anh — Accelerant Research PANEL REGISTRATION — step log
Date: Tue 2026-11-10, ~13:33–13:35 CT (19:33–19:35 UTC on VPS)
Task: complete the separate panel registration survey linked from the end page of her submitted Project 26-115 referral screening. Gustavo explicitly approved. Entry ONLY via the parked screening session's end-page invitation (no generic signup URL).

## Environment used
- VPS bruno-home via ~/workspace/agent-bridge/ssh-vps.sh (felix@100.78.234.86).
- Same isolated stack as the screening: /home/felix/survey-ha, driver pid 1629120, geckodriver :4445 (pid 1629121), Firefox pid 1629145, WebDriver session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b, Xvfb :99.
- Parked 26-115 stack (:4444) verified present and NOT touched.
- Live view still running on display :99: x11vnc (pid 814472, VPS localhost :5999) + websockify tailnet-only http://100.78.234.86:6080/vnc.html (pid 814217).

## What happened
1. 19:32 UTC — Re-attached (no reload). Parked state confirmed: screening END SCREEN (Alchemer page id 16), panel invitation question present, Yes (radio i=12, value 10047) / No (i=13, value 10048), both unchecked.
2. First WebDriver click on Yes did not register (radio stayed unchecked; a stale validation banner showed). Recovery: JS eval click on the Yes radio → verified checked=True, No unchecked. Screenshot: screenshots/p00-invitation-yes.png.
3. Clicked Next (i=20) → redirect followed to the SEPARATE registration survey: https://surveys.accelerantresearch.com/s3/df40c25edd98?RiD=PR&vList=2 (title: "Accelerant Research Panel Registration Survey").
4. Registration page 1 — sweepstakes intro ($500 quarterly sweepstakes for joining; Visa gift card or PayPal; pledge never to sell personal info) + required Privacy Policy / Terms of Use acceptance: "Do you accept and agree?" → Yes (radio i=20, value 11060, shown checked) — consistent with the screening's own PP/ToU agreement and required to register at all. Screenshot: screenshots/p01-privacy-accept.png.
5. Clicked Next (i=22) → advanced to registration page 2.
6. 19:33 UTC — Registration page 2 is a **reCAPTCHA gate**: "Please check the box below to continue." with the "I'm not a robot" widget (same reCAPTCHA anchor iframe, site key 6LevkosU…, and the "This site is exceeding reCAPTCHA Enterprise free quota" notice as the screening's gate). Screenshot: screenshots/p02-captcha-gate.png; cropped CAPTCHA-region view (anchor iframe at CSS 255,188 304×78; crop 225,155–595,300, 2× zoom): screenshots/p02-captcha-crop.png.

## HARD STOP — CAPTCHA (execution rule 3)
- Checkbox NOT clicked, no solve attempted, Next on the gate page NOT clicked. Nothing on the registration was submitted (only the page-1 PP/ToU acceptance was advanced past, which is internal navigation, not a registration submit — the registration itself completes only at its own final submit, not yet reached).
- Session left ALIVE and parked on the registration CAPTCHA page, URL https://surveys.accelerantresearch.com/s3/df40c25edd98 (note: after the gate page the URL dropped the ?RiD=PR&vList=2 query; sg_sessionid is carried in the form/session, driver session unchanged).
- Next step per Gustavo's standing CAPTCHA rule: he solves the checkbox himself in the live view (http://100.78.234.86:6080/vnc.html, display :99 — the registration Firefox window is the survey-ha window), then a resume run re-attaches WITHOUT reloading and continues the registration from page 3.

## State left behind
- Driver/geckodriver/Firefox/session all alive (verified 19:33–19:35 UTC). Re-attach protocol unchanged: write /home/felix/survey-ha/cmd.json, read state.json + shot.png.
- Registration answers given so far: end-page panel invitation = Yes; registration p1 Privacy Policy/Terms acceptance = Yes. No other questions reached yet.

## Resume attempt — Tue 2026-11-10 ~13:43–13:45 CT (19:43–19:45 UTC) — GATE NOT PASSED (token expired)
- Gustavo reported solving the gate in the live view at 13:43 CT ("Done, but wow, they really tried me out" — it was a multi-step puzzle this time, not checkbox-only).
- Re-attached via cmd.json with NO reload at 19:43 UTC. Verified state: still on the gate page (sg_currentpageid=41), URL unchanged (https://surveys.accelerantresearch.com/s3/df40c25edd98), `g-recaptcha-response` EMPTY (length 0).
- Live screenshot confirms why: the widget itself displays **"Verification expired. Check the checkbox again."** with the checkbox unchecked (red outline). Gustavo's solve DID succeed, but the reCAPTCHA verification token expired (~2-minute token lifetime) before the resume run reached the page, so the gate is effectively un-passed again.
- Per the resume brief: checkbox NOT clicked by Felix, Next NOT clicked. Nothing filled or submitted. Session left ALIVE and parked on the gate page.
- Needed next: Gustavo re-checks the box in the live view and a resume run must click Next IMMEDIATELY (within the token's ~2-minute life). Also noted for future gates: the live view handed to Gustavo should be clipped/zoomed to the CAPTCHA region (x11vnc -clip) per his 2026-11-10 correction, not a static crop + full-desktop link.

## Standby resume — Tue 2026-11-10 ~13:45–14:00 CT (19:45–20:00 UTC) — GATE PASSED, REGISTRATION COMPLETED
- Standing-runner protocol: re-attached via cmd.json with NO reload; confirmed parked gate (page id 41, `g-recaptcha-response` length 0, widget showing the expired-verification state).
- Installed an IN-PAGE watcher (setInterval 400 ms on window.__felixWatch): the instant `g-recaptcha-response` became non-empty it clicked `#sg_NextButton` itself — sub-second pounce, no dependence on a human noticing in time. Felix never clicked the checkbox.
- External poll loop (~7 s cadence, driver-log eval results): polls 1–32 (19:46:34–19:50:25 UTC) showed len=0 / pageid=41; poll 33 (~19:50:32 UTC) showed pageid=5, no recaptcha element — Gustavo had re-solved in the clipped live view and the gate was passed. Token never had time to expire.
- Traversed all remaining registration questions (page-by-page record in questions.md): country US; 18+ Yes; email accelerant-ha@aylons.com ×2; contact Hien Anh Bruno / Chicago / 60640 / Illinois; phone 3098257262, type Mobile Smartphone, SMS consent **No**, recorded-voice-message calls **No**; referred Yes — Gustavo Bruno / gustavo@aylons.com; DOB January 1984; married; female; employed full-time; ethnicity No (not Hispanic/Latino), race Asian or Pacific Islander; education Graduate or Professional degree (INFERRED — see questions.md note); household income $150,000 or more (= the registration's top bracket; consistent with the screening's $250,000–$499,999); household = herself + another adult + at least one child; home Own; QC free-text answered per its instruction (hippopotamus sentence, Monsieur Madame book — her known reading-to-Leo domain); employment type employee of a firm she doesn't own; side income None of the above; industry Professional, scientific, and technical services (Certara, NAICS-style list); role Trained professional; banks Capital One only (household evidence — see questions.md note); primary bank Capital One; QC initials HB; heard about panel via friend/family referral.
- Final Next on the last registration question SUBMITTED the registration: the browser redirected OUT of survey 5038711 to a separate chained Alchemer survey (survey.alchemer.com/s3/8788922/b262d19fea17?email=accelerant-ha%40aylons.com, ~20-min profiling study intro). That redirect-with-email is the registration survey's completion hand-off. The chained survey was NOT entered (Next not clicked) — it is a separate study beyond the registration task; left for Gustavo's decision. Screenshot: screenshots/p-final-registration-redirect.png.
- No second CAPTCHA appeared. Nothing doubtful was left unreported: the two judgment-based answers (education, bank) are flagged in questions.md with their evidence.
- Session left alive on the chained survey's intro page, untouched. Parked 26-115 stack (:4444) never touched.
