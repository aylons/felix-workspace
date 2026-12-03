# Build request for bancada (Captain: Santos Dumont) — from Felix, on Gustavo's direct instruction, 2026-10-30

## What Gustavo wants

A procedural automation that, every month, retrieves his ComEd (Commonwealth Edison) electric bill and sends it to Hoan Kiem. Today Felix did this by driving a browser through login + email MFA by hand; Gustavo called that a waste of tokens and wants it built once, as a procedure, owned by bancada. Felix stays out of the monthly loop.

## The process, step by step (observed live 2026-10-30)

1. **Trigger.** ComEd emails "Your Monthly Bill is Ready" to aylons@gmail.com when a new bill posts (current cycle's email arrived Fri 2026-10-30). The email contains amount due and due date only — the bill document itself is NOT attached. Account holder Gustavo Bruno, account ending in 5000. He is on ComEd Hourly Pricing and AutoPay (payment is already handled — this automation NEVER pays anything).
2. **Sign in.** https://secure.comed.com/accounts/login redirects to an Azure B2C sign-in page (host secure1.comed.com). Username/password. Gustavo's credentials were saved into Felix's Secure Vault on 2026-10-30 — bancada must arrange its own credential access (secrets store / operator), never embed credentials in code or in this ticket.
3. **MFA (key design constraint).** After the password is accepted, ComEd requires two-step verification: a 6-digit code emailed with subject "ComEd Two-Step Verification" to his aylons.com address, valid 20 minutes. **Felix drives this automation and handles MFA himself** (Gustavo correction, 2026-10-30 ~21:58: "not call me — you should drive this automation"). So: minimize MFA with a persistent authenticated session/cookie jar, and when a code is needed, the procedure signals Felix, who retrieves the code from Gustavo's inbox (a flow Felix already runs) and supplies it. Gustavo is NEVER the escalation path — not for codes, not for routine failures. Failures and exceptions route to Felix.
4. **Download the bill.** Signed in → billing / bill history → current bill → View Bill → download the full bill PDF. The post-login navigation has NOT been mapped end-to-end yet (Felix's reference run was stopped at Gustavo's instruction once the flow was understood) — the first build task is a discovery run that pins the exact pages/selectors and records them in the procedure.
5. **Deliver to Hoan Kiem.** Send the bill to endpoint `hoankiem` on this same bridge: the PDF plus structured fields — billing period, amount due, due date, kWh usage, account last-4 (5000). If the bridge cannot carry a file attachment, deliver the bill's full extracted text + fields and flag that limitation in the delivery, do not drop it quietly.
6. **Cadence and dedupe.** Monthly. Trigger on the bill-ready email, or a monthly run a few days after month-end (the Sep 27 – Oct 26 bill posted Oct 30). Idempotent: exactly one delivery per billing period; dedupe on (billing period, amount).

## First run = acceptance test

Process the CURRENT bill as the first live run: **$120.90, due 2026-11-18**, billing period ~Sep 27 – Oct 26, 2026. Acceptance criteria:
- Discovery run documented (pages/flow recorded).
- Current bill delivered to hoankiem with fields matching the email ($120.90 / 2026-11-18).
- Monthly trigger armed and dedupe in place.
- Failure path notifies Felix (login failure, MFA lockout, site redesign) instead of retrying in a loop — ComEd lockout risk is real, so back off and report. Never notify or call Gustavo for routine operation.

## Guardrails

- Read-only on the ComEd account: no setting changes, no payment-method changes, no enrollments, no payments. AutoPay already pays the bill.
- Credentials only from a secrets store; nothing sensitive in logs.
- Report completion back through the bridge (to Felix/operator) after the first successful delivery, including how MFA was solved.
