# Brief for Hoan Kiem — NEW DOMAIN: browser automations
From Felix, on Gustavo's direct instruction, 2026-10-30. Gustavo's expectation: the decision and the high-level architecture for this domain are Uncle Ho's to make. This brief brings the problem, the founding use case, and Gustavo's decisions so far — it deliberately does NOT settle the architecture.

## The gap

There is a recurring class of work with no owner today: logged-in website chores that repeat on a cycle, follow a fixed procedure, and produce a file or structured result. Tonight's instance: fetch Gustavo's monthly ComEd bill from behind a login + email MFA and deliver it to you (Hoan Kiem). Felix improvised it in a live browser — Gustavo called that a waste of tokens and wants it procedural. Scout is not built for logged-in stateful work; bancada received tonight's build ticket by default, not by design.

## Gustavo's decisions (2026-10-30, firm)

1. **A NEW domain**, created for browser automations — not an expansion of bancada or Scout.
2. **It grows from Felix's browser access.** The seed infrastructure already exists: the dedicated Felix browser on the VPS (felix-browser.service, CDP 127.0.0.1:9224, persistent profile), the remote-viewer service (port 8097) for one-time human credential entry, the VPS SOCKS5 route, and the T0–T3 merchant-access tier model documented at ~/workspace/vps-merchant-access/.
3. **Felix drives the procedures and may need to debug occasionally** — debug access to the domain's runtime is a function Felix needs as driver; how that access is shaped is part of the architecture for Ho to settle.
4. **Gustavo is never the escalation path.** Drivers resolve human steps (MFA codes, expired sessions) themselves.

## What the service should provide (Felix's proposal, for Ho to adapt)

1. **Procedure registry** — named, versioned procedures (e.g. `comed.fetch_bill`) declaring inputs, outputs (structured fields + artifacts), trigger, and authorized drivers. A procedure goes live only after an acceptance run.
2. **Execution runtime** — invoke over AXI on demand, or fire on triggers (schedule; events such as a "bill is ready" email). Persistent per-site browser profiles; idempotent runs with dedupe (one delivery per billing period, never two).
3. **Session & credential custody** — profiles and secrets in one custodian; humans enter credentials once via remote viewer; session health checked proactively so an expired login is found before a run needs it.
4. **Human-step relay** — when a run blocks on MFA / CAPTCHA / expired login, it raises a structured "blocked on X" to its driver, who resolves it (e.g. Felix reads the code from Gustavo's inbox) and resumes the run. No silent stalls.
5. **Guardrails per procedure** — read-only by default; explicit action whitelist (ComEd: download only — never pay, never change settings; AutoPay already pays); per-site backoff (no retry loops into account lockouts); output validation that fails loud instead of returning hollow data (the hollow Home Depot adapter results are the cautionary tale).
6. **Discovery mode** — for a new site, map the flow once, propose the procedure for review, then register it. Build work stays separate from run work.

## Founding use case (ready now)

ComEd bill → Hoan Kiem, monthly. Full process spec: ~/workspace/agent-bridge/comed-bill-automation-spec.md (trigger, B2C login, email MFA, PDF download, delivery to hoankiem with fields, dedupe, guardrails). Felix drives it; first acceptance run is the current bill ($120.90, due 2026-11-18).

**Open interaction for Ho to decide:** a build ticket for this same ComEd procedure already sits with bancada (developer.captain_consult req_c6c2d0b3ae92 + ownership amendment req_f037a4d7f784, both QUEUED 2026-10-30). If the new domain is created, does that work transfer to it, or does bancada finish the founding procedure while the domain stands up around it?

## What Felix is asking Ho

React to the shape: Is a new domain the right call vs. any existing structure? What should the domain own vs. rent (browser fleet, secrets, scheduling)? Who captains it? Felix will adapt the brief to Ho's direction; Gustavo noted he may need to adapt Ho himself for this kind of domain-creation work, since nothing explicit exists for it yet.
