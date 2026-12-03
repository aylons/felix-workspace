# Communications domain — Argon architecture + library brief (2026-11-02)

Prepared by Felix at Gustavo's direction (voice call, 2026-11-02 ~22:55 CST). Submitted to Argon via `argon.consult`.

## Decided by Gustavo (review under these, do not relitigate)

1. **One communications domain on Faifo** hosting messaging channels behind a single uniform RPC-style AXI contract — send and read, channel-parameterized. Channels: **Google Voice** (new), **WhatsApp** (some form exists today), **Telegram** (already in development elsewhere — "in the oven"; the design must reserve it as a first-class channel slot, not build it).
2. **Google Voice has no official API.** The unofficial / internal-web-API approach is explicitly accepted by the owner — his account, his risk call. He knows automating Voice likely violates Google's ToS and wants it anyway.
3. **Cookie keeper:** a small component may use browser automation ONLY to harvest/refresh the session cookies and anti-abuse tokens from the persistent signed-in Chrome profile on bruno-vps. The keeper must **not** live inside the browser-automation domain. Actual sends and reads are API calls, never browser driving.
4. **Consumers:** Felix is the primary caller — sends on Gustavo's instruction and reads threads to answer him. A send counts as "sent" only when verified landed in the thread (standing rule from the 2026-11-01 GV-send spec).
5. **Sign-in/2FA is never automated.** A missing or expired session returns `needs_signin`; the human signs in through the VPS remote viewer (the existing pattern).

## Questions for Argon

1. **Library verdict.** Identify the concrete unofficial Google Voice library/client that targets the current internal web API used by the voice.google.com web client. Name, repo, language, maintenance state (last commit/release, breakage issues), and how it authenticates (which cookies/tokens, how the authorization material is derived). Rank candidates, recommend one, name a fallback. If none is viable today, say so plainly and spec the thinnest in-house client against the internal endpoints instead.
2. **Token/cookie mechanics.** What exactly expires, and at what cadence — session cookies vs anti-abuse tokens? What must the keeper harvest, how often, and what breaks first in practice? Can harvesting run fully headless against the persistent profile, or does it need a periodically headed session?
3. **Domain shape.** Procedure set and payloads for the uniform contract: send, read thread, list/search threads, and a per-channel session/health status. Idempotency (`idempotency_key` dedupe), sync vs async semantics on the AXI bus, and how verified-landed is implemented per channel (for GV: post-send thread poll?).
4. **Keeper placement.** Where the keeper lives (own tiny service on the VPS vs inside the comms domain's GV adapter), its interface to the adapter (session-material file drop? local socket?), and isolation so a keeper failure degrades to `needs_signin` — never silent drops or double-sends.
5. **Relation to existing work.** There is an outstanding bancada build request (2026-11-01, req_9b88d9d777d2) for a narrower GV-send-only procedure against the same VPS profile; its completion status is unverified and visible replies looked like capability echoes. Recommend: supersede it with the comms domain, fold it in as the GV adapter's first milestone, or keep it separate — with reasoning. Also position WhatsApp: Felix already reaches WhatsApp through a connected chat provider outside Faifo — should the comms domain wrap that, replace it, or bridge to it later?
6. **Risks/gaps.** Account-lock and ToS-enforcement patterns for Voice automation, rate limits, MMS and group-message limits of the internal API, and anything that predictably breaks in months rather than years.

## Answer format

Functional-level architecture spec: components, contracts, library verdict with evidence (repo facts and dates), build order. No code requested.
