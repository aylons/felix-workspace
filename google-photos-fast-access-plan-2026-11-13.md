# Google Photos fast access for Felix — plan, 2026-11-13
Gustavo prompt: Photos search is the 2nd most impactful efficiency lever for Felix.
Question: API tool? Ada RPC tool? Specialized VPS browser?

## Current route (baseline, verified 2026-11-13 ~09:01 CT)
- No Google Photos connector. Muse cloud browser -> photos.google.com, signed in
  as aylons@gmail.com (saved login; fresh sign-in may still ask authenticator 2FA).
- Every search = LLM-planner browser task: navigate, type, scroll, click each
  photo, download. 2026-11-13 HVAC run: 4 queries (furnace 4 / duct 54 /
  air conditioner 23 / humidifier 3 hits), downloads stamped 09:03–09:06 CT
  for ~13 files after search time. Minutes per query, token-heavy, fragile.

## Finding 1 — Official API is a dead end for this use
- 2025-03-31 Google removed photoslibrary.readonly / photoslibrary /
  photoslibrary.sharing scopes. Library API now reads ONLY media the calling
  app itself created (403 PERMISSION_DENIED otherwise).
- Replacement Picker API = user manually picks photos in a Google UI, per
  session. Opposite of autonomous Felix search. Do NOT build on this.

## Finding 2 — Working unofficial path exists off the shelf
- google-photos-mcp v0.3.3 (benjamin-di, PyPI/GitHub, Linux/Python 3.12+):
  READ-ONLY MCP server speaking the private `batchexecute` RPCs that
  photos.google.com itself uses, authenticated with signed-in browser cookies.
- Tools: photos_search {query<=200, limit 1-50, cursor}, photos_list,
  photos_albums, photos_get {ids<=10, one batchexecute: date, lat/lon, camera,
  dimensions, size, albums}, photos_view {ids<=4, JPEG <=1568px},
  photos_contact_sheet {ids<=24, one numbered JPEG grid}, photos_status,
  photos_canary.
- Safety in the build: no write path; transport refuses RPC ids outside a
  read-only allowlist; hosts limited to Google photo hosts; pacing >=350ms
  between RPCs; daily budgets 3000 RPC / 2000 thumbnails; circuit breaker on
  /sorry|429|captcha (30m -> 2h -> 8h).
- KNOWN LIMIT: images at most 1568px, NO original-download path. Enough for
  vision reads / plate checks in most cases; originals still need the browser
  download route for the few IDs that need full-res cropping.
- Session model: (a) cookies.txt import = stale after 3h, manual re-import;
  (b) DEDICATED browser profile (experimental, schema 2) = sign in by hand
  once, `browser export` refreshes unattended; hourly cron example ships in
  the README. Use (b).
- RISK: session snapshot = FULL authority over the Google account. Store only
  on bruno-home, 0600 in 0700 dir, never copy to Felix VM / chat / git.
  Undocumented RPC can break anytime (schema_changed error) — repair burden.

## Recommendation — phased
### Phase 1 pilot (Felix + Gustavo, no Ada build needed)
1. Install on bruno-home (NOT on Felix VM): uv tool install from GitHub or
   ghcr.io/benjamin-di/google-photos-mcp docker image, localhost-only HTTP
   + bearer token; tailnet-only exposure if Felix VM must reach it.
2. Dedicated profile ~/.photos-mcp/profile in REAL Google Chrome
   (--channel chrome; Playwright Chromium may be refused by Google sign-in),
   under Xvfb / remote viewer. Gustavo signs in ONCE as aylons@gmail.com
   (+ authenticator code if asked). Do NOT reuse the felix-browser profile
   or his main profile.
3. Hourly `photos-mcp-session browser export` cron (flock + xvfb-run).
4. Felix acceptance, live: photos_canary ok; photos_search "furnace" returns
   the same top hits as the 2026-11-13 browser run in <10s; photos_view /
   contact_sheet legible for a plate/label; session still valid after a
   refresh cycle + 24h.
### Phase 2 — Ada hardening (only after pilot passes)
- Spec to Ada Lovelace: browser_automation.photos_search / photos_get
  wrapping the MCP endpoint (not a from-scratch RPC build), with the domain's
  standing conventions: selectable exit (kecho first), {blocked:true} instead
  of guesses, compact JSON, read-only, plus ONE extension the MCP lacks:
  original-resolution download by photo id via the VPS browser.
### Phase 3 (optional, only if RPC proves brittle/blocked)
- Bulk local mirror: Google Takeout export -> bruno-home/NAS -> Immich local
  search. Milliseconds + originals + offline, at the cost of freshness lag
  and storage. Takeout is the only sanctioned bulk path left.

## Rejected as endpoints (useful only as substrate)
- Specialized VPS browser driving the Photos UI via CDP/DOM: persistent
  profile fixes sign-in pain, but per-search DOM scraping stays 10-30s+,
  scroll/pagination-brittle, and planner/token-heavy. It IS the substrate
  for the dedicated session profile above — not the final interface.
- Ada building batchexecute from scratch: duplicates a maintained,
  safety-tested open-source build; Ada's value is wrapping/hardening it.

## Gustavo decisions — RESOLVED 2026-11-13
1. DECIDED: spec it to Ada FIRST, before any pilot install. Submitted
   2026-11-13 ~09:27 CT as browser_automation.consult
   req_154820a30a7c (HTTP 202, QUEUED). Package:
   ~/workspace/agent-bridge/ada_package_google_photos_2026-11-13.txt
   (assessment only: candidate audit, route recommendation, confirmed
   procedure shapes, build estimate — no install, no build, no login).
2. His one sign-in comes only if/when a build is dispatched after he
   reviews Ada's assessment.
3. ALSO DECIDED 2026-11-13: Felix asking Ada for browsing tools is a
   standing pattern, and Felix helps fix that loop until it is fast
   and effective — see ada-tool-request-pattern-2026-11-13.md.
Open unknowns: library size (only matters for Phase 3); whether Google
accepts sign-in from bruno-home's egress for a fresh profile (build phase tests it).
