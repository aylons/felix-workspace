# Merchant Access Structure — tiers, escalation, ownership

SUPERSEDED in its VPS-browser parts by `proposal-felix-browser.md`
(2026-10-29): one dedicated Felix browser on the VPS now covers both the
merchant path and the survey/offer path. The tier ladder and rules below
still apply.

Set up 2026-10-29 (Gustavo + Felix). Purpose: one standing structure for reaching
bot-aggressive merchants (Amazon first, AliExpress/Temu/Walmart generalize),
cheapest route first, escalating only as needed. Felix's lane: routes,
verification, briefs. VPS-side implementation: Gustavo's agents via the bridge.

## Principles
- HTTP before browser; browser before human. Every tier costs more than the last.
- Sessions persist in browser profiles; nobody re-types credentials per task.
- Credentials never travel in chat or code. Vault for Felix's browser;
  Gustavo types once into each VPS profile himself.
- No money moves without Gustavo's explicit approval on a live total. Ever.
- A hard block is a stop signal, not a retry loop: escalate a tier or stop.

## Tiers

**T0 — Felix's own browser (default).**
Works for eBay, Temu, AliExpress, Walmart and most of the web. Full features:
Secure Vault autofill, purchase-approval cards, user takeover.
Known block: Amazon (AI-agent refusal page, egress-based).

**T1 — HTTP reads via VPS SOCKS5 (default for Amazon reads).**
curl/scripts run ON bruno-vps through its SOCKS5 (127.0.0.1:1080, localhost-bound),
exit = Oracle Cloud Chicago, 207.211.188.207 — an IP Gustavo's accounts already
know (he exits there regularly). Reached via tailnet SSH
(ProxyCommand through the runtime tunnel proxy, port 3130).
VERIFIED 2026-10-29: Amazon search + product pages, no robot/AI-agent block.
No login needed for price/availability reads. Cheapest tier; near-zero RAM.

**T2 — VPS Chrome via CDP (interactive, logged-in work).**
Headless Playwright Chromium on bruno-vps, CDP port 9223, driven by commands
from Felix over the same SSH path. For login-gated reads, cart assembly,
checkout preparation.
VERIFIED 2026-10-29: Felix created a tab, loaded amazon.com
(title "Amazon.com. Spend less. Smile more."), closed it; scout tabs untouched.
Current profile: chrome-fb-scout (shared with the Facebook scouts).
TARGET: a dedicated commerce profile (e.g. chrome-commerce) so merchant
identities never mix with scout identities.

**T3 — Human in the loop (Gustavo).**
Gustavo drives the VPS browser himself through the DevTools frontend
(SSH -L 9223:127.0.0.1:9223, open the target's devtoolsFrontendUrl from
/json/list). For: first-time credential entry per profile, CAPTCHA/OTP assists.
Felix can fetch email/SMS codes (Gmail / Google Voice forwarding) and relay
them to a waiting step.

## Exit selection (cross-cutting)
- Default: VPS direct (Oracle Chicago). Gustavo's Amazon account already
  logs in from this egress regularly.
- Home Chicago exit (homeassistant as the VPS's own exit node, or a future
  home-hosted SOCKS5): reserve for anything that ever looks challenged.
  Felix's own Tailscale client CANNOT select exit nodes (restricted client:
  TCP-to-tailnet-addresses only) — exit choice is set on the VPS side.
- Brazil (bruno-lhc-exit): Brazil-geo tasks only. Never for US accounts.

## Escalation ladder
1. T0 blocked or inadequate → T1.
2. T1 insufficient (JS-heavy page, login-gated content, cart actions) → T2.
3. T2 challenged (login wall, CAPTCHA, OTP) → T3; Felix fetches codes.
4. Repeated T2 detection across tasks → stealth upgrade (Patchright —
   patched Playwright, same API, no automation fingerprint) as an
   agent-side build; Camoufox only if a target fingerprints Chromium itself.
5. Still blocked → report to Gustavo with what was tried; do not improvise
   around a refusal.

## Credentials
- Felix's browser: Secure Vault. Amazon login saved 2026-10-29.
- VPS profiles: Gustavo enters once per profile via T3; session persists.
  Felix never sees, stores, or transmits VPS-side passwords.
- Per-service email aliases: always use the address already used for that
  service; muse.ai@aylons.com only when no address exists for it.

## Reliability guards (lessons of the 2026-10-22 VPS freeze)
- chrome-headless needs a hard memory cap (MemoryMax/MemoryHigh) and an
  OOM-kill alert — recommended Oct 22, still open.
- Prefer T1 over T2 to keep Chrome's footprint small.
- Felix closes every target he creates; one driving writer per profile
  at a time (no target collisions with the scouts).

## Status (2026-10-29)
- T1 Amazon reads: VERIFIED.
- T2 CDP target control: VERIFIED (target-level; page interaction via CDP).
- Amazon login saved in Felix's Secure Vault: DONE.
- Amazon login inside a VPS profile: PENDING Gustavo's one-time T3 entry.
- SOCKS5 reachable directly from Felix's tailnet IP (100.127.51.44):
  PENDING Gustavo's bind/allowlist; SSH-mediated use works today.
- Dedicated commerce profile: OPEN (agent-side build).
- Patchright evaluation: OPEN (agent-side build).
- Chrome memory cap + OOM alert: OPEN (agent-side build, from Oct 22).

## Owners
- Gustavo: T3 entries; SOCKS5 bind/allowlist call; profile-separation call.
- VPS agents (bridge): commerce profile + service, Patchright evaluation,
  Chrome memory cap + alerting, any exit-node policy on the VPS.
  Routing: architecture → lead_engineer; tooling builds → system_developer
  path per the standing bridge guide; bugs → opencode.
- Felix: operate the tiers, verify each route live before relying on it,
  keep this brief current, escalate per the ladder.
