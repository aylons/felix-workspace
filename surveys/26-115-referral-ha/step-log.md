# Project 26-115 referral (Hiển Anh) screening — SCAN-ONLY pass, step log
Date: Tue 2026-11-10, ~10:31–10:33 CT (16:31–16:33 UTC on VPS)
Task: traverse the whole screening pre-filling only known facts, NEVER submit.
Referral link: https://surveys.accelerantresearch.com/s3/92bfc698d466 (from Gustavo's Nov 9 referral email to accelerant-ha@aylons.com; study = 60-min in-person interview, major appliance retailer, Orland Park IL area, Nov 16–20, $70 to her if selected)

## Environment used
- VPS bruno-home via ~/workspace/agent-bridge/ssh-vps.sh (felix@100.78.234.86).
- Engine: stock Firefox 159.0.1 (/opt/firefox) via geckodriver, headed under Xvfb :99, FRESH geckodriver-managed profile /tmp/rust_mozprofileeonUli (not the parked 26-115 profile).
- New isolated driver stack in /home/felix/survey-ha (copy of the 26-115 driver.py with BASE changed): geckodriver port 4445 (pid 1629121), driver.py pid 1629120, Firefox main pid 1629145, WebDriver session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b. acceptInsecureCerts on (session-scoped), same as 26-115.
- Exit: VPS-direct.
- The parked 26-115 stack (geckodriver :4444, Firefox pid 481588, profile /tmp/rust_mozprofileayPw9C, driver pid 481584) was NOT touched.

## What happened
1. 16:31:25 UTC — Landing/intro page loaded cleanly (no TLS interstitial this time; acceptInsecureCerts was set from session start). Header "$270 FOR INTERVIEW" (Alchemer template header text, verbatim in questions.md). Screenshot: screenshots/p01-landing.png.
2. Clicked Next (the only control on the intro page).
3. 16:31:47 UTC — Page 2 is the reCAPTCHA gate: "Please check the box below." with an "I'm not a robot" checkbox widget and a Next button. Screenshot: screenshots/p02-recaptcha-gate.png. DOM verification (read-only eval): anchor iframe https://www.google.com/recaptcha/api2/anchor?ar=1&k=6LevkosUAAAAAIXZ5HD7_yT7ArH03t4wFPPFlrAO… title "reCAPTCHA", plus a bframe challenge iframe; the widget itself displays "This site is exceeding reCAPTCHA Enterprise free quota."
4. HARD STOP per instructions: checkbox was NOT clicked, no solve attempted, Next on page 2 was NOT clicked. No screening questions were reached, zero answers entered, nothing submitted, no termination/quota page seen.

## State left behind (session parked alive for handoff)
- Browser session ALIVE, parked on page 2 (the reCAPTCHA gate), URL https://surveys.accelerantresearch.com/s3/92bfc698d466.
- Re-attach: on the VPS, the driver watches /home/felix/survey-ha/cmd.json and writes /home/felix/survey-ha/state.json + shot.png after each command (same protocol as 26-115 tools/drive.sh, pointed at survey-ha). WebDriver session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b via geckodriver http://127.0.0.1:4445.
- Live view route from Nov 9 is still running on the same display :99: x11vnc on VPS localhost :5999 (pid 814472) + websockify bound to the tailnet only at http://100.78.234.86:6080/vnc.html (pid 814217). Note: display :99 now holds two Firefox windows (the parked 26-115 window and this new one, opened later/on top) — Felix should bring the survey-ha window forward when handing it over.
- Evidence in this folder: step-log.md, questions.md, screenshots/p01-landing.png, screenshots/p02-recaptcha-gate.png, driver.log, driver.py, state.json (final parked state).

## Outcome
BLOCKED at the reCAPTCHA gate on page 2 — identical position to Gustavo's own 26-115 attempt on Nov 8. The referral invite does not appear burned: page 2 was never submitted and the only navigation was intro → gate. Next step is Gustavo's standing CAPTCHA rule: hand him the live session to solve it himself, then re-attach and continue the scan.

## Resume — Tue 2026-11-10 ~10:39–10:41 CT (16:39–16:41 UTC on VPS)
5. ~10:38 CT — Gustavo clicked the "I'm not a robot" checkbox himself in the live view: checkbox-only, no puzzle, passed. The browser advanced past the gate on its own (no driver command sent the gate-page Next; re-attach found the survey already on the next page).
6. 16:39:32 UTC — Re-attached WITHOUT reloading via the same cmd.json/state.json protocol (driver pid 1629120, geckodriver :4445, Firefox pid 1629145, session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b — all verified alive). Fresh dump confirms: no reCAPTCHA anywhere on the current page; Alchemer page id 40 (gate was 59), sg_sessionid unchanged (1794328279_6af346d7b96e54.96646200), interaction level origin-2. Current page = contact information (First Name / Last Name / Preferred Phone# / City / State / Zip + SMS consent Yes/No). Full screenshot saved: screenshots/p03-after-gate-contact-info.png. Also saved the phone-friendly cropped CAPTCHA-region view Gustavo asked for (from the gate screenshot): screenshots/p02-recaptcha-crop.png.
7. Pre-filled page 3 from known facts only: First Name "Hien Anh", Last Name "Bruno", City "Chicago", State "IL", Zip "60640", SMS consent "No" (no phone number known; Yes would require her mobile). Preferred Phone# deliberately left blank — NEEDS INPUT.
8. Clicked Next once (the gate-pass/next-page advance Gustavo authorized; NOT a final submit). Validation error, page did not advance: "You must respond to at least 6 textbox(es). You have only responded to 5 textbox(es)." — the phone field is mandatory. Screenshot: screenshots/p03-contact-info-filled-validation.png.
9. STOPPED per the NEEDS INPUT rule. No further pages seen; no other CAPTCHA encountered; no termination/quota/screen-out page; final submit never clicked; nothing submitted.

## State left behind (resume #2)
- Session ALIVE and parked on page 3 (contact information, Alchemer page id 40), URL unchanged, with the five pre-fills + SMS=No in place in the live form.
- Same re-attach protocol: /home/felix/survey-ha/cmd.json → state.json + shot.png; WebDriver session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b via geckodriver http://127.0.0.1:4445 (VPS-local). Parked 26-115 stack (:4444) still untouched.
- To continue: get Hiển Anh's preferred phone number from Gustavo/her, fill field i=20, click Next, and keep traversing scan-only.

## Steer applied — Tue 2026-11-10 ~10:42 CT (16:42 UTC)
10. Gustavo steer for this run: pre-fill bar = preponderance of the evidence (more likely than not → fill and move on); flag NEEDS INPUT only where evidence is genuinely doubtful or the item is a no-basis personal detail. Re-checked state at 16:42:09 UTC: session unchanged, parked on page 3 with the validation error showing, all five pre-fills + SMS=No intact, phone field still blank, stack alive (driver 1629120 / geckodriver :4445 / Firefox 1629145).
11. Re-assessment under the new bar: every fill made (first/last name, city, state, zip, SMS=No) meets preponderance comfortably — no fill changes. The Preferred Phone# remains the sole doubtful item (purely personal detail, no basis — the steer's own example), and it hard-blocks page 3 (6/6 textboxes required), so no further traversal is possible this run until it's supplied. Items previously noted as "expected NEEDS INPUT" (appliance-shopping role, Nov 16–20 availability) were not reached; availability stays doubtful per the steer, shopping role will be judged under preponderance if reached. Final submit remains off-limits; doubtful items go to Gustavo first.

## Resume #3 — Tue 2026-11-10 ~10:43–10:48 CT (16:43–16:48 UTC on VPS)
Phone supplied by Felix (parent): +1 (309) 825-7262 (Mobile), verified from Gustavo's contacts + his Oct 28 confirmation.
12. 16:43:53 UTC — Re-verified parked state via a no-op command: page 3 (id 40), all five pre-fills + SMS=No intact, phone blank, stack alive (driver 1629120 / geckodriver :4445 / Firefox 1629145 / session 198fe3d3-…).
13. Filled Preferred Phone# (field i=20) with "(309) 825-7262". SMS consent left at "No": the SMS question bundles texts about this study AND other upcoming studies — broader than this-study recruiter contact — so per the consent rule it was not accepted; flagged for Gustavo/her (recruiter can still call/email about this study per the page text). Screenshot: screenshots/p03-contact-filled-phone.png.
14. Clicked Next — advanced. Traversal continued scan-only, preponderance bar, sources exhausted before any doubt flag (new standing rule mid-run):
    - Page 4 (id 78): panel-join interest ("additional invitations to participate in paid research studies") → "No" (opt-in beyond this study, declined per consent rule; flagged). Shot p04.
    - Page 5 (id 60): incentive email ×2 → accelerant-ha@aylons.com (the address Gustavo sent her referral to). Shot p05.
    - Page 6 (id 50): "Did anyone refer you?" → Yes. Shot p06.
    - Page 7 (id 51): referrer name "Gustavo Bruno", referrer email "gustavo@aylons.com" (the From of the Nov 9 referral email). Shot p07.
    - Page 8 (id 75): current age → 42 (DOB 31 Jan 1984). Shot p08.
    - Page 9 (id 4): participated in a market research discussion group / individual interview in past 6 months → "No". Sources checked: wife.md (only a Jul 2024 referral-incentive forward — outside 6 months — and the Nov 2 Heart to Heart online survey, not a discussion group/interview); Gmail (no Accelerant participation by her). Shot p09.
    - Page 10 (id 110): state → Illinois. Shot p10.
    - Page 11 (id 111): live in/around Chicago → Yes. Shot p11.
15. Page 12 (id 109): "The interview will take place in person at a major appliance retailer in or near Orland Park, IL … Nov 16-20, 2026. Would you be willing and able to travel there for a 60-minute interview?" — REQUIRED, and exactly the pre-flagged doubtful item (her willingness/availability). NOT answered. Sources exhausted per rule: MEMORY.md + wife.md (no schedule/willingness record), Gmail after Nov 8 (only Gustavo's outbound referral email; no reply from her), contacts (n/a for willingness). Neither Yes nor No reaches preponderance. STOPPED here per instructions.
16. Final state: session ALIVE, parked on page 12 (Alchemer page id 109), all fills intact, last verified 16:48:43 UTC. No CAPTCHA after the gate, no termination/quota/screen-out page, final submit never clicked, nothing submitted. Parked 26-115 stack (:4444) untouched throughout. Screenshots p03–p12 copied to this folder's screenshots/; final parked shot: screenshots/p12-orland-travel-parked.png.
Next: Gustavo/her supplies Yes or No on Orland Park willingness → fill it in the parked session and continue the scan (remaining known-from-26-115 territory: own/rent, employment, industries, income, appliance grid/role, next-3-months purchases, etc.).

## Run 3 — Tue 2026-11-10 ~16:51–17:00 UTC (subagent: corrections + completion attempt; stopped at appliance grid)
Parent tasking: (1) answer p12 = YES per Gustavo's availability ruling; (2) flip p4 panel-join No→Yes via survey Back navigation, verifying all later answers after; SMS stays No/email-only; (3) continue to the end under preponderance + exhaust-sources rules; submit only if everything clears.
1. Re-attached via /home/felix/survey-ha (driver 1629120, geckodriver :4445, session 198fe3d3-999f-4bd7-9cfb-ca9f1d79f21b), parked state confirmed on page 12 (id 109). Parked 26-115 stack (:4444) untouched.
2. Back chain p12→p4 executed with per-page verification (all intact): p11 Chicago Yes; p10 state select val 11354 (option text "Illinois" confirmed later by eval); p9 participation No; p8 age 42; p7 referrer Gustavo Bruno / gustavo@aylons.com; p6 referred Yes; p5 incentive email accelerant-ha@aylons.com ×2. NOTE: driver quirk — the first Next click on a freshly-shown page sometimes doesn't navigate; advancement verified by page-id change, extra clicks only while page id unchanged (pages block on validation, so no skip risk).
3. Page 4 (id 78): clicked Yes → verified checked=True, No unchecked. Screenshot p04-panel-interest-flipped-yes.png. Forward pass re-verified p5–p11 (all intact) and p12 reached clean.
4. Page 12 (id 109): clicked Yes → verified. Screenshot p12-orland-yes.png. Advanced.
5. Page 13 (id 107) industries: checked "Healthcare or pharmaceuticals" ONLY (Certara = biosimulation for pharma/biotech; sector Health Care). Screenshot p13-industries-healthcare.png.
6. Page 14 (id 118): Employed full time. Screenshot p14-employment-fulltime.png.
7. Page 15 (id 105): Own. Screenshot p15-own-rent-own.png.
8. Page 16 (id 104): appliance role = "I share decision-making equally with someone else" (judgment call, reasoning in questions.md). Screenshot p16-appliance-role-shared.png.
9. Page 17 (id 103): income $250,000–$499,999 (Gustavo's standing correction). Screenshot p17-income-250-499.png.
10. Page 18 (id 102) appliance purchase grid: source exhaustion run BEFORE answering — MEMORY.md + daily notes + people files (no purchase records), 4 Gmail searches (dishwasher thread fully identified: GE Profile PDP755SYVFS, purchase ≈ Oct 2025 from GE review-request 2025-10-31 + protection-plan congratulations 2025-11-24 + her 2025-09-20 offer forward; no records for any other appliance), 26-115 records (its grid was submitted all-"Have not purchased new" — the exact default Gustavo corrected as wrong; only income + dishwasher were flagged, but the correction statement says "lots of the household's major appliances were bought new… timeframe matters").
    - Dishwasher row → 13–24 months ago (el 92), verified checked. Screenshot p18-appliance-grid-dishwasher-only.png.
    - Other 11 rows: deliberately NOT answered — genuinely doubtful (candidates + sources in questions.md Resume #4). STOPPED before Next; NO submit.
11. Final state: session ALIVE, parked on page id 102 (appliance grid), dishwasher row set, all upstream answers intact, last verified ~17:00 UTC. No CAPTCHA, no termination/quota page encountered. Awaiting Gustavo's ruling on the 11 grid rows.

## Run 4 — Tue 2026-11-10 (subagent: Gustavo's email confirmation verified live)
Gustavo confirmed: for Hiển Anh's Accelerant studies the email is accelerant-ha@aylons.com — an address he created specifically for her studies so Felix can help her; use it in every email field of this screening; NEVER hienanh@aylons.com for Accelerant fields. (Parent also recorded it in MEMORY.md.)
Verification executed live in the parked session:
1. Email-field inventory from records: page 3 (contact) has NO email field (name/phone/city/state/zip + SMS only); page 5 (id 60) = her incentive email ×2; page 7 (id 51) = the REFERRER's email field (Gustavo's own gustavo@aylons.com — correct, not her field).
2. Back-navigated 102→60 with per-page checks, all intact (grid dishwasher, income, role, own, employment, industries, p12 Yes, p11 Yes, state Illinois, p9 No, age 42, referrer details, p6 Yes). At page 5: BOTH fields read accelerant-ha@aylons.com — confirmed, no hienanh@aylons.com anywhere in the survey.
3. Forward pass back to 102 (an earlier forward attempt was interrupted by a service restart mid-pass at page 111; state was re-fetched fresh from the VPS before resuming — no double-advance). Final verified state: parked on page 102, Dishwasher = 13–24 months ago, all upstream answers intact. Still NOT submitted; the 11 unanswered grid rows still await Gustavo's ruling.

## Run 5 (FINAL) — Tue 2026-11-10 ~13:24–13:30 CT (19:24–19:30 UTC) — grid ruled, survey SUBMITTED
Gustavo ruled on the 11 grid rows ("Think about it, we're married" — the couple's joint household purchases; major appliances bought new around the Dec 2022 move-in, ~47 months ago → 25–72-months bucket; specialty/duplicate-configuration built-ins never purchased new).
1. Re-attached to the parked session (driver 1629120 / geckodriver :4445 / Firefox 1629145 / session 198fe3d3-…), confirmed parked on page id 102 with Dishwasher (el 92) still checked = 13–24 months ago. No reload. Parked 26-115 stack (:4444) untouched.
2. Filled the 11 rows exactly as ruled, verified by checked-state dump (all 12 rows set, nothing else checked):
   - 25–72 months ago: Range/stove (el 45), Clothes dryer (69), Freestanding refrigerator (77), Clothes washer (101), Ventilation/range hood (109), Microwave (117).
   - Have not purchased new: Stand-alone freezer (31), Built-in/under-counter ice maker (39), Built-in refrigerator (55), Built-in wall oven (63), Built-in cooktop (87).
   Screenshot: p19-grid-completed.png.
3. Advanced. Page id 101: "Which of the following, if any, do you expect to purchase or replace for your primary residence in the next 3 months?" (multi-select, required) → checked **"None of these"** only (no planned appliance purchases on record; preponderance per tasking). Screenshot: p20-next3months-none.png. Advanced.
4. Page id 16 = END SCREEN — the screening is SUBMITTED. Verbatim text: "Great, your information has been submitted. Based upon your answers, you may be eligible for this study and if so, a recruiter will be in contact with you." The remainder of the page is a panel-join invitation that redirects to a SEPARATE Accelerant registration survey (with a $500 sweepstakes mention); that question was deliberately left unanswered and the registration survey was NOT entered — it is a different survey, outside this screening, and her in-survey panel interest (page 4) is already recorded as Yes. Screenshot: p21-end-screen-submitted.png.
5. No CAPTCHA encountered at any point in this leg; no doubtful items arose in the tail; no termination/quota page. Session left open on the end screen.
