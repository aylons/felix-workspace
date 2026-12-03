# Browser Automation Backlog — Felix × Ada Lovelace (browser_automation)
**Standing order from Gustavo Bruno, 2026-11-08:** Felix helps Ada Lovelace build
scripts/procedures automating the browser work Felix does for Gustavo.
Priority = largest capability gap × highest usage frequency. Felix remains the
driver day-to-day and verifies every acceptance against live state — simulated
"executed" results never count as done.

Working agreements for every item: compact structured JSON returns (no page
dumps, token economy); read-only by default; any mutation requires an explicit
confirm gate and Gustavo's authorization; a `blocked:true` flag instead of
guesses when a site refuses automation.

## P0 — `browser_automation.amazon_lookup` (DISPATCHED under the standing order)
- Gap: TOTAL. Amazon serves Felix's automation browsers an "unauthorized AI
  agent" refusal; every Amazon price/availability check currently needs
  Gustavo's phone. Highest-frequency merchant in deal work.
- Status entering today: Ada spec'd it (consult req_b0987212158b); build sat
  gated at req_acb996ac8326 AWAITING_OPERATOR_DISPATCH. Gustavo's standing
  order is the dispatch.
- CANONICAL spec (use this one; an earlier duplicate answer carried an
  inconsistent embedded runner_response — faifo_amazon_lookup /
  asin_or_query / us-west-1+eu-central-1 rotation — that version is VOID):
  name `browser_automation.amazon_lookup`; params `{asin}` XOR
  `{search, max_results}`; exit `vps_direct`; persistent felix-browser Chrome
  profile on bruno-vps; returns per product: title, asin, price, seller,
  ships_from, shipping_cost_to_60640, delivery_estimate, stock, rating;
  on block: `{blocked:true}` + cached/API fallback, never a guess; read-only.
- Gustavo-side prerequisite (his step, still pending): one-time manual Amazon
  login in the felix-browser VPS profile. Guest-mode build/acceptance does
  not wait on it.
- Acceptance: ASIN B096X6SG13 (Pinecil V2, PINECIL-BB2) → $39.99, sold by
  Pine64, ships from Amazon, in stock, free non-member delivery Fri
  Nov 13 2026 to 60640. Felix verifies live before calling it done.

## P1 — Store lookups: Home Depot + Menards (`store_lookup` pattern)
- Usage: EVERY store run — Gustavo's standing instruction is that Felix
  proactively returns aisle/bay + stock while he shops.
- Gap: text fetches return no aisle for Menards (no store context) and HD
  sign-in is bot-blocked; each check today costs a bespoke live browser
  session with the store set (Menards Clybourn; HD Elston / North Ave /
  Lincoln Park).
- Shape: params `{store, query|sku}` → `{price, stock_count, aisle, bay,
  store_set}` compact. Guest mode only — no login, no cart.
- Acceptance: spot items verified against Gustavo's phone app in-store.

## P2 — ComEd bill fetch: make the simulated real
- `comed.fetch_bill` exists but its execution is SIMULATED (verified
  2026-11-02); the captain's "delivery complete" claim is unverified and
  Felix has driven no ComEd run. Founding acceptance still open: the
  $120.90 bill due 2026-11-18, delivered to hoankiem (memory vault).
- Ask: real end-to-end run path; Felix drives, handles MFA (login in Secure
  Vault), takes failure reports; Gustavo is never escalation. (Build ticket
  history sits with bancada — Ada coordinates/owns the browser execution.)

## P3 — Chicago Tool Library `ctl.*` suite
- Full spec: `chicago-tool-library-faifo-spec-2026-11-07.md` (submitted to
  Ada as its own build request alongside this backlog). Search/item/loans/
  renew/holds/appointments + the net-new `ctl.watch_*` pattern-learning
  monitor (the site has no watch feature). Confirm gate on all mutations;
  the 2026-11-07 accidental-hold incident shapes the build.

## P4 — Temu order history (`temu.orders`) + return status (`temu.returns_status`)
- Gustavo has an open request for a VPS-side view of his Temu order history
  (standing goal). Shape: compact order list (id, items, total, status,
  delivery estimate) from his signed-in session; read-only.
- EXTENDED 2026-11-29 (Gustavo, after Felix conflated a return-code deadline
  with the purchase window by hand): add `temu.returns_status {order_id}` —
  purchase_window_close and per-return code_dropoff_deadline as SEPARATE
  labelled fields, per-item returnability, second-return terms. Spec +
  ground truth: ada_package_temu_returns_2026-11-29.txt. Submitted to Ada
  via browser_automation.consult: **req_f49d53905252** (QUEUED 2026-11-29).
  Acceptance: live match against order PO-211-17552408371831842 (D03 facts)
  + the order page Felix reads the same day.

## P0b — Google Photos search (`photos_*`) — SUBMITTED 2026-11-13
- Why: Gustavo ranks Photos search the 2nd most impactful Felix efficiency
  lever; Felix's photo-first rule makes it high-frequency, and today's route
  (LLM-driven cloud browser) costs minutes per search.
- Status: ASSESSMENT consult submitted to Ada 2026-11-13 ~09:27 CT —
  req_154820a30a7c, HTTP 202, QUEUED. Package:
  `ada_package_google_photos_2026-11-13.txt`. Gustavo's order: Ada first,
  NO pilot install before her assessment.
- Shape: wrap the existing read-only google-photos-mcp (batchexecute RPC)
  on bruno-home, dedicated aylons@gmail.com profile; procedures
  photos_search / photos_get / photos_view / photos_contact_sheet /
  photos_status, plus photos_download for originals (the candidate's gap).
  Acceptance ground truth: furnace / humidifier / duct filenames from
  Felix's live 2026-11-13 browser run; targets: search <10 s, session
  alive 24 h on unattended refresh.
- Runs under the Ada tool-request pattern (2026-11-13):
  `ada-tool-request-pattern-2026-11-13.md` — reply triage + scoreboard there.

## P5 — Later queue (in Gustavo's usage, lower frequency)
- TicketsAtWork availability/price check (weekly scan exists).
- Google Voice web send — spec exists (`gv-send-automation-spec-2026-11-01.md`);
  blocked on Gustavo signing his Google account into felix-browser.
- Yelp/restaurant booking checks — known hard wall (DataDome hits VPS egress
  too); revisit only if a tier proves it can pass.
- Navigator/Accelerant survey traversal via the Firefox-clone route (brief
  `firefox-clone-route-brief-2026-11-04.md`) — Felix drives; Stage 1
  acceptance (clone renders Navigator questions) pending Gustavo's profile
  copy. NEW: system Firefox now exists on bruno-vps (see Resources).

## Resources update for the domain (installed on bruno-vps 2026-11-08)
Tier 1 tooling Felix installed today, available to the domain's builds:
system Firefox 159.0.1 (/opt/firefox) + geckodriver 0.37.1; Patchright +
Playwright (Python venv /home/felix/tools-venv; Firefox/Chromium builds
installed and smoke-tested); a stable gost SOCKS5 as felix-socks5.service on
127.0.0.1:1081 + tailnet 100.78.234.86:1081 (exit 207.211.188.207, Amazon
200 through it — the old flaky 1080 tunnel is retired as the route; 1080
itself is aylons' working forward, leave it alone); OCR/PDF tools
(tesseract, poppler, ImageMagick), uv, yt-dlp, sqlite3.

## Papa Johns order maker — submitted + dispatched 2026-11-10 ~23:47-23:55 CST
- Gustavo (2026-11-10 23:40 CST): "Work with ada to create a papa jonhs order maker... the important part is to abstract it." Spec: ~/workspace/agent-bridge/ada_package_papajohns_order_maker_2026-11-10.txt — public procedures papajohns_prepare_order / papajohns_place_order / papajohns_order_status behind schema papajohns.order/v1; specialized browser navigator underneath; session pinning, typed blockers, at-most-once submit, placement only on run-specific Gustavo approval.
- FIRST consult req_7fd9ed96ed04 FAILED instantly: `no such column: capability_title` — the shared captain.py:982 prose-branch bug (query contained the word "gate" + substring "ctl" inside "exactly"). Same bug that killed the Amazon un-park consult req_5648d925e4f4.
- WORKAROUND (Felix, same night): resubmitted as v2 (ada_package_papajohns_order_maker_v2_2026-11-10.txt) with the word "gate" removed everywhere -> consult req_7073f11255c1 COMPLETED clean, degraded_mode=false, on-spec: spec_title "Implement Papa Johns Declarative Ordering Adapter and Procedures", target_files adapters/papajohns.py + procedures.py + tests/services/browser_automation/test_papajohns.py, QA = pytest test_papajohns.py, gate req_e481725aec57.
- DISPATCHED via browser_automation.captain_dispatch (req_2ba3bef6f469, structured params via felix_axi_dispatch.py): gate -> COMPLETED, exactly ONE opencode.execute_task req_f28a28c6aa7e spawned, PROCESSING as of ~23:55 CST.
- STILL OWED: build completion, list_procedures/discovery showing the 3 papajohns procedures, Felix live prepare-only acceptance A1-A4. No placement authorized.
