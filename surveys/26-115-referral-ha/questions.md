# Project 26-115 referral (Hiển Anh) — questions seen in scan-only pass
Run: Tue 2026-11-10 ~10:31 CT, VPS Firefox route; resumed ~10:39 CT after Gustavo passed the gate. **Nothing was submitted (final submit never clicked).**

## Summary
First pass stopped at the page-2 reCAPTCHA gate. Gustavo then clicked the "I'm not a robot" checkbox himself in the live view — checkbox-only, no puzzle, it passed — and the browser advanced past the gate to page 3 (Alchemer page id 40), the contact-information page. On resume, page 3's known fields were pre-filled (first/last name, city, state, zip, SMS consent = No). The page will NOT advance without the 6th textbox, **Preferred Phone#**, which is a NEEDS INPUT item (her phone number is not a known fact and was not guessed). The scan is parked on page 3 with the fills in place; all later screening questions remain unseen until the phone number is supplied.

## Page 1 — Intro (no questions)
Verbatim page text:
- Header: "$270 FOR INTERVIEW" (template header — the referral study itself pays $70 to Hiển Anh if selected, per Gustavo's referral email)
- "Thank you for taking this survey to determine your eligibility for the research study we are conducting. Remember, we are not trying to sell you anything, and we will keep your identity entirely confidential, so please feel free to be completely honest."
- "It is very important that you answer these questions as accurately and truthfully as you can. If your answers qualify you for the study, it will be expected that your responses during the actual study match your survey responses in order for you to receive your full payment."
- "Lastly, we will ask for your contact information, but only to contact you about participating in the study. We will not share it with anyone else."
- "Thank you in advance for your time!"
- "By registering for or participating in this research study, you agree to Accelerant Research's Privacy Policy and Terms of Use."
- Controls: one "Next" button (clicked — the only way forward).
- Screenshot: screenshots/p01-landing.png
- Pre-filled: nothing (no fields on this page).

## Page 2 — reCAPTCHA gate (NOT a screening question) — PASSED BY GUSTAVO
Verbatim page text:
- "Please check the box below."
- Widget: "I'm not a robot" checkbox, reCAPTCHA branding, and the notice "This site is exceeding reCAPTCHA Enterprise free quota."
- First pass: checkbox NOT clicked by Felix, Next NOT clicked (hard stop #1).
- ~10:38 CT: **Gustavo clicked the checkbox himself in the live view — checkbox-only, no puzzle — and it passed**; the browser advanced to page 3. On resume at 10:39 CT the gate page was already gone (Alchemer page id had moved 59 → 40, session id unchanged), confirming the pass.
- DOM evidence (first pass): iframe https://www.google.com/recaptcha/api2/anchor?ar=1&k=6LevkosUAAAAAIXZ5HD7_yT7ArH03t4wFPPFlrAO… (title "reCAPTCHA") and a recaptcha/api2/bframe challenge iframe.
- Screenshots: screenshots/p02-recaptcha-gate.png (full page, box unchecked), screenshots/p02-recaptcha-crop.png (cropped/zoomed view of just the CAPTCHA frame/box region, made for Gustavo's phone use).
- Pre-filled: nothing. Terminated: no.

## Page 3 — Contact information (Alchemer page id 40) — PARKED HERE, NEEDS INPUT
Verbatim page text:
- "Please answer a few screening questions for us. If you qualify for this research study, one of our recruiters will call or email you to schedule your interview and give you any additional details about the study. Can you please provide the following contact information? *" — "This question is required."
- Fields (all textboxes): First Name / Last Name / Preferred Phone# / City / State / Zip
- "May we send you SMS text messages to your mobile phone to let you know about this and other upcoming research studies? *" — "This question is required. Please select one." Options: Yes / No. (A conditional follow-up, hidden unless Yes: "Great. Thank you for agreeing to receive text message updates from us. Please confirm your mobile phone number that you would like to receive them at.")
- Pre-filled on resume (source fact in parentheses):
  - First Name: "Hien Anh" (her given name, from known facts)
  - Last Name: "Bruno" (her married surname)
  - City: "Chicago" (address 4935 N Kenmore Ave, Chicago, IL 60640)
  - State: "IL" (same address)
  - Zip: "60640" (same address)
  - SMS consent: "No" (consistent with no phone number being supplied; choosing Yes would require her mobile number, which is not a known fact)
  - Preferred Phone#: LEFT BLANK — NEEDS INPUT, not guessed.
- Next was clicked once to test advancement. Result — validation error, page did NOT advance: "There was an error on your page. Please correct any required fields and submit again. … You must respond to at least 6 textbox(es). You have only responded to 5 textbox(es)." The missing 6th textbox is Preferred Phone#.
- Screenshots: screenshots/p03-after-gate-contact-info.png (blank form as first seen after the gate), screenshots/p03-contact-info-filled-validation.png (form with the pre-fills above and the validation error).
- Scan stopped here per the NEEDS INPUT rule. Session left parked alive on this page with the fills in place.

## Resume #3 — Tue 2026-11-10 ~10:43–10:48 CT (phone supplied; traversal to page 12)
Phone blocker resolved: Felix supplied +1 (309) 825-7262 (Mobile) from Gustavo's contacts + his Oct 28 confirmation. Filled as "(309) 825-7262"; page 3 then advanced. SMS consent left "No" (question bundles this study + other upcoming studies — broader than this-study contact; flagged below). Pages traversed (all scan-only, nothing submitted):
- **Page 4 (id 78)** — Panel-join interest: "At the end of this survey you may be asked if you would like to take an additional survey to join our panel. Would you be interested in the opportunity to receive additional invitations to participate in paid research studies with Accelerant Research?" → answered **No** (opt-in beyond this study). Shot p04-panel-interest.png.
- **Page 5 (id 60)** — "Please enter the email address you would like to receive your incentive at." + re-enter → **accelerant-ha@aylons.com** both. Shot p05-email.png.
- **Page 6 (id 50)** — "Did anyone refer you to this study?" → **Yes**. Shot p06-referral-q.png.
- **Page 7 (id 51)** — Referrer first/last name → **Gustavo Bruno**; referrer email → **gustavo@aylons.com** (From of the Nov 9 referral email). Shot p07-referrer-details.png.
- **Page 8 (id 75)** — "What is your current age?" → **42** (born 31 Jan 1984). Shot p08-age.png.
- **Page 9 (id 4)** — "Have you participated in a market research discussion group or individual interview in the past 6 months?" → **No**. Sources: people/wife.md (Jul 2024 referral forward is >6 months old; Nov 2 Heart to Heart was an online survey, not a discussion group/interview); Gmail shows no participation by her. Shot p09-prior-participation.png.
- **Page 10 (id 110)** — "Which state do you live in?" → **Illinois**. Shot p10-state.png.
- **Page 11 (id 111)** — "Do you live in or around the Chicago, IL area?" → **Yes**. Shot p11-chicago-area.png.
- **Page 12 (id 109)** — Orland Park willingness (below) — **NOT answered; scan parked here.** Shot p12-orland-travel-parked.png.

## NEEDS INPUT list (updated after resume #3)
- **Orland Park willingness — THE open doubtful item, blocks page 12 (required).** Verbatim: "The interview will take place in person at a major appliance retailer in or near Orland Park, IL (southwest suburbs of Chicago) on one of these dates: Nov 16-20, 2026. Would you be willing and able to travel there for a 60-minute interview?" Options: Yes / No.
  - Candidate **Yes** — source: Gustavo's Nov 9 referral email to her described exactly this study (Orland Park, Nov 16–20, 60 min, $70), so she was invited with full knowledge of the terms. But there is no record she read/agreed, and her Certara work schedule for Nov 16–20 is unknown.
  - Candidate **No** — source: none; nothing in memory, people files, or Gmail suggests unwillingness either.
  - Why neither reaches preponderance: willingness + weekday availability is a personal commitment only she can give; every source (MEMORY.md, ~/memory/people/wife.md, Gmail after Nov 8 — only Gustavo's outbound referral, no reply from her; contacts carry no schedule) is silent on it. Reported with working per Gustavo's rule; do not guess.
- **SMS consent flip? (minor, already answered "No")** — page 3's SMS question covers texts about "this and other upcoming research studies." It was left "No" under the consent rule (this-study recruiter contact = fine; broader opt-in = don't accept). If she actually wants study texts, flip to Yes + confirm the same mobile number — her/Gustavo's call. Does not block anything (recruiter can call/email).
- **Panel-join (already answered "No", reversible note)** — page 4's additional-invitations opt-in was declined under the same consent rule; flagging in case she does want panel invitations.
- Still unseen (behind page 12), known-from-26-115 expectation (reference only): own/rent, employment status/industry, household income, appliance purchase grid, appliance-shopping role, next-3-months purchases. Known facts cover most; her appliance-shopping role will be judged under preponderance if reached.

## Resume #4 — Tue 2026-11-10 (Gustavo's rulings applied; run to the appliance grid, STOPPED there)
Gustavo answered the open items: p12 Orland Park = YES (availability principle), panel-join = YES, SMS = NO confirmed (email only). Executed:
- **Page 4 flip (id 78)**: No→Yes via the survey's own Back navigation (Back chain p12→p11→p10→p9→p8→p7→p6→p5→p4). Every later answer re-verified intact on the way back AND on the forward pass (p5 emails ×2, p6 referred Yes, p7 Gustavo Bruno / gustavo@aylons.com, p8 age 42, p9 No, p10 state = Illinois — verified via eval of the select's selected option text, p11 Yes).
- **Page 12 (id 109)** Orland Park willingness → **Yes**. Shot p12-orland-yes.png.
- **Page 13 (id 107)** Household industries (multi-select) → **Healthcare or pharmaceuticals ONLY**. Judgment call: her employer Certara is a biosimulation company serving pharmaceutical/biotechnology companies (sector: Health Care); Gustavo (Argonne) adds none of the listed categories. Shot p13-industries-healthcare.png.
- **Page 14 (id 118)** Employment → **Employed full time** (Certara). Shot p14.
- **Page 15 (id 105)** Own/rent → **Own** (4935 N Kenmore). Shot p15.
- **Page 16 (id 104)** Role in major-appliance purchase decisions → **"I share decision-making equally with someone else."** Judgment call: married homeowners; her preferences demonstrably gate household purchases in Felix's records; no evidence either spouse is primary/sole decider. Shot p16.
- **Page 17 (id 103)** 2025 household income → **$250,000–$499,999** (Gustavo's standing correction: above the $200–249k bracket, use a higher bracket). Shot p17.
- **Page 18 (id 102)** Appliance purchase-timing grid — **STOPPED; only Dishwasher answered:**
  - **Dishwasher → 13–24 months ago.** Evidence: GE Profile PDP755SYVFS; Hiển Anh forwarded a GE dishwasher offer 2025-09-20; GE's first "review your purchase" email 2025-10-31; Service Protection "Congratulations on your new GE Profile Dishwasher" 2025-11-24 → purchase ≈ Oct 2025, ~13 months before the survey (boundary with the 7–12 bucket; the review-request timing tips it to 13–24).
  - **Other 11 rows UNANSWERED (the run's one genuinely doubtful item):** stand-alone freezer, built-in/under-counter ice maker, range/stove, built-in refrigerator, built-in wall oven, clothes dryer, freestanding refrigerator, built-in cooktop, clothes washer, ventilation/range hood, microwave.
    - Candidate A **"Have not purchased new"** — source: no purchase record for any of these exists anywhere (MEMORY.md, daily notes, people files, 4 Gmail searches); the household moved into 4935 N Kenmore in Dec 2022, so these may simply have come with the home. BUT this is exactly the default Gustavo corrected as WRONG on 26-115 ("lots of the household's major appliances were bought new — do NOT default appliance purchase grids to all 'never purchased'; timeframe matters"), and the 26-115 submitted grid (shot-appliance-grid.png) was all-"never" — the error he flagged.
    - Candidate B **"25–72 months ago"** (bought new around the Dec 2022 move-in) — source: only Gustavo's general statement above; no per-item record ties any specific appliance to a purchase or a date.
    - Why neither reaches preponderance per row: the only evidence is a general correction (supports "some were bought new, sometime") vs total per-item silence (supports "never"). Picking either for all 11 rows would repeat a known error or fabricate dates. Gustavo's one-sentence word per row (or a blanket rule like "everything else came with the house") settles it instantly.
  - NOT submitted. Session parked alive ON the grid page (id 102) with the dishwasher row set and everything upstream intact. Awaiting Gustavo's ruling on the 11 rows; then fill, Next, and finish (expected tail: next-3-months purchases, comments, final contact confirmation, submit).

## Final leg — Tue 2026-11-10 ~13:24 CT (Gustavo's grid ruling applied; SUBMITTED)
Gustavo's ruling ("Think about it, we're married" — joint household purchases; major appliances bought new around the Dec 2022 move-in ≈ 47 months → 25–72-months bucket):
- **Page 18 grid completed:** 25–72 months ago → range/stove, freestanding refrigerator, clothes washer, clothes dryer, microwave, ventilation/range hood. Have not purchased new → stand-alone freezer, built-in/under-counter ice maker, built-in refrigerator, built-in wall oven, built-in cooktop. Dishwasher stayed 13–24 months ago. All 12 rows verified checked as ruled. Shot p19-grid-completed.png.
- **Page 19 (id 101)** "Which of the following, if any, do you expect to purchase or replace for your primary residence in the next 3 months?" (multi-select) → **"None of these"** only (no planned appliance purchases on record). Shot p20-next3months-none.png.
- **Page 20 (id 16) — END SCREEN, screening SUBMITTED.** Verbatim: "Great, your information has been submitted. Based upon your answers, you may be eligible for this study and if so, a recruiter will be in contact with you." The page then invites her to join the Accelerant panel via a redirect to a SEPARATE registration survey ($500 sweepstakes mention) — that Yes/No was left unanswered and the registration survey was NOT entered (different survey; her in-survey panel interest on page 4 is already Yes). Shot p21-end-screen-submitted.png.
- No comments/open-text page and no separate final contact-confirmation page appeared; no CAPTCHA in this leg; no doubtful items in the tail.

## Email rule (Gustavo, confirmed 2026-11-10)
For all of Hiển Anh's Accelerant studies, her email is **accelerant-ha@aylons.com** (created by Gustavo specifically for her studies). Verified live in this screening (Run 4): page 5 incentive email + re-enter both hold accelerant-ha@aylons.com; page 3 has no email field; page 7's email field is the referrer's (gustavo@aylons.com, correct). hienanh@aylons.com is NOT used anywhere in this survey and must not be used for Accelerant fields.
