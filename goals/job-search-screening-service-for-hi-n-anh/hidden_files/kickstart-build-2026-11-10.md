# Kickstart build — 2026-11-10 (night)

Status: **WORKING END-TO-END, smoke-tested live.** Crawler (VPS) → transfer
(saopaulo pull) → CT 105 ingest + bge-m3 embeddings → Stage-1 doctrine gates →
ranked LAN UI with feedback capture.

Process note: the crawler and service code were written directly by the build
agent in the first phase of this session; Gustavo's orchestration steering
(2026-11-10 23:32 — Felix-side agents orchestrate, VPS coding agents write
substantial code) arrived mid-build, after the code existed. From that point
the remaining work was deployment, review, small parser/config fixes, and
personal acceptance verification, all done by the build agent directly.
Future substantial code changes to this service should follow the doctrine:
spec → agy/opencode on bruno-home → review → deploy → verify.

---

## What was built, and where

### 1. Crawler — bruno-home (VPS), user felix
- Path: `~/jobsearch-crawler/` on bruno-home (tailnet 100.78.234.86)
  - `crawl.py` — pure-stdlib Python 3 fetcher/normalizer (no venv, no sudo)
  - `sources.yaml` — watchlist config (flat YAML subset, parsed by crawl.py)
  - `out/batch-*.jsonl` — posting batches; `seen.json` — dedupe state
  - `crawl.log` — append-only run log
- Sources (seeded from her Aug 2026 screen): BridgeBio (Greenhouse API),
  Syner-G BioPharma (Greenhouse API), BioMarin (Jobvite HTML), Insmed
  (Workday CXS), Jazz Pharmaceuticals (Workday CXS), GondolaBio (disabled —
  see limitations), 3 Indeed search templates (best-effort).
- Normalized posting JSON: id (sha1 of company|title|url), title, company,
  company_type, location, remote flag, url, description text, salary_text,
  source, fetched_at. Per-source error tolerance; dedupe by hash across runs.
- First runs (2026-11-11 ~05:28–05:31 UTC): **204 real postings** —
  BridgeBio 82, BioMarin 76, Syner-G 46.

### 2. Transfer — saopaulo host pulls from the VPS
The VPS cannot reach the home LAN (verified: TCP to 192.168.68.x blocked),
so the flow is a **pull from the saopaulo host**:
- Script: `/usr/local/bin/jobsearch-pull.sh` (root, saopaulo host)
- Auth: dedicated keypair `/root/.ssh/jobsearch_pull_ed25519` on saopaulo;
  its public key was appended to `felix@bruno-home`'s `~/.ssh/authorized_keys`
  (backup at `~/.ssh/authorized_keys.bak-20261110` on the VPS). No other
  accounts or hosts were touched.
- Mechanics: scp `felix@100.78.234.86:jobsearch-crawler/out/batch-*.jsonl`
  → host staging `/srv/jobsearch-pull-stage/` → `pct push 105` into
  `/srv/jobsearch/inbox/` → triggers ingest inside CT 105.
- Tonight's pull moved both batches and ingested cleanly (log:
  `/root/jobsearch-pull.log` on saopaulo).

### 3. Post-processing + UI — saopaulo CT 105 "jobsearch"
- New LXC: CT 105, Debian 13, 2 cores, 2048 MB, 16G local-lvm, static
  **192.168.68.25/24**, gw 192.168.68.1, onboot=1, unprivileged, nesting+keyctl
  (mirrors CT 103's shape). No existing CT/VM was modified.
- App: `/srv/jobsearch/app.py` (stdlib-only Python 3.13) + `profile.txt`
  (her profile summary, BioA-first, distilled from
  hidden_files/work-history-database-v1.md §d) + `data/jobsearch.db` (SQLite)
  + `data/feedback.jsonl`.
- systemd unit `jobsearch.service` (enabled, Restart=on-failure) serves
  **http://192.168.68.25:8080/** on the LAN. Nothing is exposed on the VPS
  or publicly; the CT is reachable only on the home LAN by network position.
- Ranking: each posting embedded with bge-m3 via the existing TEI endpoint
  **http://192.168.68.22:7997/embed** (VM 200 aiservices, untouched);
  cosine similarity vs her profile embedding; small boosts for BioA term
  hits and remote. Stage-1 doctrine gates:
  - **Level**: big pharma → Director+; biotech/startup/consultancy →
    Senior Director / VP band (plain Director = below her bar there);
    Associate-level titles always out.
  - **Area**: requires a BioA/CMC/regulatory/quality signal in the title
    or description head.
  - **Location**: remote passes; non-remote big pharma passes flagged
  - "onsite — offer-stage decision"; Chicago-area onsite passes flagged;
    other onsite goes to backlog with the reason shown.
  - **Comp (coarse only)**: rejects only when a posted annual range tops
    out plainly below $200K; no-range postings pass. No LTI/401(k)/fine
    salary math at this stage, per the doctrine.
- UI: top-3 eligible matches as cards (title link, company, location,
  score, "why" bullets, flags), full backlog table with fail reasons, and a
  per-item feedback form (like/dislike + optional reason) that appends to
  `feedback.jsonl` and the SQLite feedback table.

## How to run each piece manually
```bash
# Crawl (on bruno-home, as felix):
~/workspace/agent-bridge/ssh-vps.sh 'cd ~/jobsearch-crawler && python3 crawl.py'
#   -> new batch in ~/jobsearch-crawler/out/, log in crawl.log

# Transfer + ingest (SSH to saopaulo host as root):
/usr/local/bin/jobsearch-pull.sh

# Ingest only (inside CT 105, e.g. after pct push of a batch by hand):
pct exec 105 -- python3 /srv/jobsearch/app.py ingest

# UI service (inside CT 105):
pct exec 105 -- systemctl status|restart jobsearch.service
# Browse: http://192.168.68.25:8080/  (health: /health)

# Embeddings sanity (from any LAN host):
curl -X POST http://192.168.68.22:7997/embed -H 'Content-Type: application/json' \
  -d '{"inputs":["bioanalytical method validation"],"truncate":true}'
```

## Smoke-test evidence (all run live by the build agent, 2026-11-10 night)
- Crawler run summary (crawl.log): `bridgebio-greenhouse: 82 fetched`,
  `synerg-greenhouse: 46 fetched`, `biomarin-jobvite: 76 fetched` →
  batches `batch-20261111-052831.jsonl` (128 postings, 1.2 MB) and
  `batch-20261111-053146.jsonl` (76 postings).
- Pull log: `pushed batch-20261111-052831.jsonl`, `pushed
  batch-20261111-053146.jsonl`, `profile embedded (dim 1024)`,
  `ingested … 128 new postings`, `ingested … 76 new postings`,
  `embedded 204 postings`, `ingest complete: 204 new, 204 total`.
  → (a) embeddings calls from CT 105 to the TEI endpoint succeed.
- UI reachability: `curl http://192.168.68.25:8080/` → **HTTP 200**
  (158,897 bytes) from the saopaulo host, and **HTTP 200** from inside
  CT 101 (independent LAN vantage). `/health` → `ok`. After a
  `systemctl restart jobsearch.service`, HTTP 200 again.
  → (b) LAN UI verified.
- Ranked output (real data, no fabrication): 204 screened, **2 pass all
  Stage-1 gates** tonight:
  1. **Senior Director, Head of Quality & Responsible Person,
     International** — BridgeBio Pharma — "Remote - Netherlands" —
     score 0.658
  2. **Vice President, Quality** — Syner-G BioPharma — Remote —
     score 0.583
  Top fail reasons across the 204: no area signal ×149, no Sr Director/VP
  title ×136, Director-below-bar ×28, onsite ×41 (various), Associate-level
  ×23. Highest raw similarities are sensible near-misses (Director/Sr.
  Director Clinical Pharmacology, Remote-USA, sim 0.664 — held back only
  by the area-signal gate reading; AD/Director Regulatory Affairs CMC,
  Remote, 0.655).
  → (c) top-3 page renders real crawl data with doctrine gates applied.
- Feedback: `POST /feedback` → HTTP 303; record appeared in both
  `feedback.jsonl` and the SQLite feedback table. The test record
  (reason "smoke-test-by-felix") was then deleted from both stores so
  her feedback data starts clean.

## Known limitations (honest list)
- **Insmed + Jazz (Workday CXS) return HTTP 422** from the VPS egress for
  every tenant/site combination tried — likely bot protection on the
  Workday CXS API. Sources stay configured and error-tolerated; they
  contribute 0 postings until a Workday route (different egress or a
  browser-driven fetch) exists. This matters: Insmed was a ×4 repeat
  target in her Aug 2026 screen.
- **Indeed returns 403** from the VPS (datacenter egress), as expected;
  the three Indeed sources are best-effort placeholders until a
  residential-egress or browser route is added.
- **GondolaBio is disabled**: it hires through Paylocity, whose board is
  JavaScript-only (no server-rendered job links, no public API found).
- **"Remote" is coarse**: the BridgeBio "Remote - Netherlands" role
  passed the location gate — v1 does not yet distinguish remote-from-US
  vs remote-from-elsewhere. A US-eligibility refinement is a next step.
- **Area gate is keyword-based** and conservative (149/204 failed it,
  incl. some plausible Clinical Pharmacology roles whose descriptions
  bury the BioA signal past the 1,500-char head window).
- BioMarin descriptions are full text only for level-plausible titles
  (detail-fetch cap 40/run); the rest carry title+location stubs, so
  their embeddings are weaker.
- No scheduling yet: crawl and pull are manual commands (no cron/timer).
- Top-3 is computed across all postings in the DB, not a per-day
  rollover; daily cadence arrives with scheduling.
- Company-quality gate is not yet data-backed: beyond the curated
  watchlist itself, there is no stability/runway check (a spec
  requirement; needs a data source and Gustavo/Hiển Anh's judgment).

## Next build steps (proposed)
1. Scheduling: nightly crawl on the VPS (cron) + a systemd timer on
   saopaulo for jobsearch-pull.sh, so the top-3 is fresh each morning.
2. Workday route for Insmed/Jazz (try the felix-browser profile on the
   VPS, or an alternate egress) and an Indeed route (residential exit).
3. Location refinement: remote-US vs remote-other tagging; hybrid
   detection (her annotations flag hybrid-not-remote).
4. Company-quality data: funding/runway/stability notes per watchlist
   company, refreshed periodically; extend the watchlist itself from
   her feedback (requirement: the service should discover sources).
5. Feedback learning: use feedback.jsonl to adjust boosts/gates
   (v1 only records it), and the WhatsApp nudge from the spec when she
   hasn't reviewed.
6. Per-day top-3 rollover + "new since yesterday" marking; medium
   matches roll into the backlog pile per spec.
7. Later (per Gustavo's topology): inference/ranking improvements and
   possibly fine-tuning on saopaulo using accumulated feedback.
