# Project 26-004(11) — $2, 7–8 min — run log (Mon 2026-11-09, ~15:57 CST start)
Route: VPS bruno-home Firefox 159 / geckodriver, reused 26-115 WebDriver session via /home/felix/survey26/driver.py (cmd.json/state.json protocol).
Link: https://surveys.accelerantresearch.com/s3/938708f40106/i-Lzp61JtEZydgsZpyKy-9135389/?sguid=Lzp61JtEZydgsZpyKy

- Step 0: goto survey URL → Alchemer intro page loaded (7–8 min stated). No CAPTCHA. Clicked Next (el 23).
- Step 1: Clicking Next redirected OUT of survey 938708f40106 to a different Alchemer survey ID — https://surveys.accelerantresearch.com/s3/c1abf7c9b69f?PID=212073 — showing only "Thank you for your time." Terminal page: 15 elements, all hidden (incl. sg_cint_panelist — this invite routes through the Cint panel exchange). NO question was ever presented; zero answers entered.
- Step 2 (single permitted retry): re-goto of the original invite link redirected straight to the same termination page (c1abf7c9b69f?PID=212073) without even showing the intro. Invite is consumed.
- OUTCOME: TERMINATED AT ENTRY — panel-side screen-out/quota termination at the Cint router before Q1. Not a CAPTCHA, not a Navigator wedge, not a submission. No further retry per rules. Firefox session left parked alive on the termination page (harmless).
- Evidence: step0-intro.png (intro), step1-after-next.png / step3-retry-terminated.png (termination page, visually verified: Accelerant header + "Thank you for your time."), state-final-terminated.json.
