# Consolidated Proposal — One Felix Browser on the VPS

Written 2026-10-29 (Felix, at Gustavo's request). This consolidates two lines of
work that independently converged on the same answer today, and supersedes the
VPS-browser parts of `structure.md` (the tier ladder there still applies and is
summarized in §5).

## 1. The two paths that converged

**Path A — surveys & offers (Oct 28–29).** The Capital One Shopping technique
requires Felix, logged in as Gustavo, to open the wrapped link from an offer
email in the same browser where the C1 Shopping extension is installed and
signed in, then buy inside that session. Accelerant surveys require Felix to
complete survey flows autonomously in a browser, fast (project 26-105 was lost
to a full quota while waiting). Gustavo's stated direction on Oct 28: build a
dedicated Playwright profile on the server so Felix can do this end-to-end.

**Path B — Amazon & bot-aggressive merchants (Oct 29).** Felix's own browser
is refused by Amazon outright. The working route is the VPS: HTTP reads via
the VPS SOCKS5 (verified), and interactive work in the VPS Chrome over CDP
(verified at target level). The only VPS browser today is the Facebook
scouts' shared profile — the wrong home for Felix's logins.

**Same conclusion both times:** Felix needs his own persistent, logged-in
browser on the VPS. Build it once, use it for both.

## 2. The proposal

**A dedicated browser setup for Felix's logins on bruno-vps**, separate from
the scouts' chrome-fb-scout profile:

- **Service:** `felix-browser` (systemd), Playwright Chromium headless to
  start; Patchright swap evaluated as a follow-up (§6).
- **Profile:** its own user-data-dir (e.g. `/home/aylons/.config/chrome-felix`).
  Holds ONLY Felix's authenticated sessions: Amazon, Capital One Shopping,
  Accelerant/survey panels, and other merchants as needed.
- **Port:** its own CDP port (e.g. 9224), localhost-only, like 9223 today.
- **Resource guard:** hard memory cap (MemoryMax/MemoryHigh) and an OOM-kill
  alert on the service — the Oct 22 freeze lesson, applied from day one
  instead of retrofitted.
- **Network:** exits via the VPS's normal egress (Oracle Chicago — the
  address Gustavo's accounts already know). Exit-node policy (home exit)
  remains a later, separate decision on the VPS side.
- **Extensions:** Capital One Shopping extension installed in this profile
  (required for the offer technique).

## 3. Who does what

- **Gustavo (one-time per site):** enters each credential himself through
  the DevTools frontend (SSH -L to the CDP port, open the target's
  devtoolsFrontendUrl). Sessions then persist; nobody re-types anything.
  Amazon first. Felix never sees or stores VPS-side passwords; the Secure
  Vault copy (Amazon saved 2026-10-29) remains the backup for Felix's own
  cloud browser.
- **Felix:** drives the browser over CDP from the tailnet SSH path (pattern
  verified 2026-10-29). Closes every target he creates; one driving writer
  at a time.
- **VPS agents (build, via bridge):** the service, profile, port, memory
  cap + alert, and the extension install. Routing: architecture →
  lead_engineer; the build itself per the standing bridge guide.

## 4. What it unlocks

- **Amazon end-to-end:** logged-in reads with exact delivery dates to 60640,
  cart assembly, checkout preparation — the T2 tier of the merchant ladder,
  now with a proper home.
- **Capital One Shopping technique, end-to-end:** offer email → wrapped
  link opened in this profile (extension active, signed in) → purchase
  inside the session within the offer window, on a simple "buy this"
  instruction — still under the standing rule: live total + explicit
  approval before money moves.
- **Surveys at speed:** a warm, already-logged-in browser Felix can start
  in immediately when a survey alert lands, instead of cold-starting a
  profile per attempt (the 26-105 quota lesson; pairs with the Spark →
  bridge fast-alert plan already discussed).

## 5. Rules carried over unchanged

- Tier ladder still applies per task: Felix's cloud browser where sites
  allow it → HTTP via SOCKS5 for reads → this browser for interactive
  work → Gustavo in the loop for credentials/CAPTCHA/OTP (Felix can fetch
  email/SMS codes and relay them).
- A hard block means escalate a tier or stop — never retry-loop a refusal.
- Survey integrity: Accelerant standing authorization (answer honestly,
  approximate is fine, known-profile facts); NU surveys stay
  summarize-only. This browser changes the tooling, not the ethics rules.
- Per-service email aliases respected everywhere.

## 6. Follow-ups (not blockers)

- Patchright evaluation: same API, no automation fingerprint; swap if
  detection becomes a real problem.
- Profile backup/snapshot cadence (a logged-in profile is an asset; the
  Oct 22 freeze argues for a restorable copy).
- Decide later whether the commerce and survey sessions stay in one
  profile or split (start as one — that's the consolidation Gustavo asked
  for; split only if a concrete conflict appears).

## 7. Decisions for Gustavo

1. Confirm the dedicated Felix browser (his stated lean, 2026-10-29).
2. Escalate the build to lead_engineer / the bridge now, or review first.
3. After the service exists: one DevTools session from Gustavo to enter
   the Amazon login (and C1 Shopping login) into the new profile.
