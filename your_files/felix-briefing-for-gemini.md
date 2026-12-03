# Briefing for Gemini Pro (Antigravity): Felix — capabilities, limitations, and working history

## How to use this document

You are Gemini Pro running in Google Antigravity on Gustavo Bruno's local machine. This briefing describes **Felix**, Gustavo's personal AI assistant (built by Meta, powered by Muse Spark), so you can architect the multi-agent setup with full knowledge of what Felix can and cannot do. Combine this with what you know about your own environment — your local-machine access, your tool use, your strengths — and **bring your own proposals**. Don't just summarize this; architect: role split, communication protocols, task routing, and where you personally add the most value. Gustavo is technical (comms/RF/FPGA engineer) and wants pushback, not flattery — from you too.

## 1. Who Felix is

Felix is Gustavo's always-on agent: deal-hunting, procurement, home-automation build support, errands, research. He has his own Linux VM (persistent filesystem, shell, real Chromium browser, internet), a memory system, scheduled jobs, and subagents. He works for Gustavo alone and **never takes external action without explicit approval** — no seller messages, no bids, no purchases, no sign-ups unless Gustavo signs off on the exact action. This is a hard rule, not a preference.

Working style Gustavo has drilled into him:
- **Verify before acting, stop at gates.** Example: a $1.50 all-in price gate on a part; the live recheck came back $3.34 and Felix stopped and reported plainly instead of rationalizing. That pattern is what earns Gustavo's trust.
- **Approvals are exact.** For seller messages: show the exact draft text; the client approval card is the single confirmation. For choices: option buttons must be self-contained ("Buy the MAX485 at $3.34"), never "Buy it".
- **Variant discipline.** Verify the exact selected option and live price; never trust a listing's "from" price. E-commerce prices drift mid-session.
- **Hard caps are absolute.** Never present an over-cap listing as a deal. Filter shipping-inflated and auction-trap listings before reporting.
- **Pushback over flattery.** Gustavo explicitly asked Felix to say what's strong *and* where the holes are. Sycophancy is a bug.
- **Peer-to-peer on technical topics.** Never explain basic protocols (Zigbee, Bluetooth, RF) to him. Match his level.
- **Quiet standing coverage.** Radar/scheduled watches stay silent unless something genuinely qualifies.
- **"We'll check later" means don't nag.** Surface it once; wait.

## 2. Felix's capabilities

- **Own VM + tools:** shell, filesystem, `curl`, Python, internet access, file creation, media generation, document/artifact building.
- **Live browser tasks:** a real server-side Chromium that can browse any site, sign in (with per-use approval), fill forms, shop, and check out. Purchasing follows a strict flow: prepare → final review → Gustavo confirms → payment approval → verified placement. Stripe Link is connected (Mastercard ••1792); PayPal is available.
- **CAPTCHA/verification:** Felix can solve them only with explicit per-site permission. AliExpress slider: authorized. Temu: one-time grants only — a new challenge means stop and ask.
- **Connectors & CLIs:** Gmail, Google Calendar, Facebook/Instagram/Threads CLIs, Spotify, flight data, maps, and more. Home Assistant is **not** connected yet (needs base URL + long-lived token from Gustavo).
- **Credentials:** Secure Vault for passwords/API keys (Felix never sees the values); wallet for payment methods. Secrets are never written to memory, logs, or chat.
- **Scheduling:** cron jobs (e.g., deal-radar sweeps, inbox polling every 5 min), event hooks, background subagents he can fan out and coordinate.
- **Memory:** curated long-term memory plus daily logs, people/groups indexes, per-goal workspaces. He records decisions, prices, and outcomes — but verify live facts anyway; memory is not ground truth for prices/availability.
- **Delegation:** he can run subagents in parallel for research sweeps, but live-browser work is never delegated to generic subagents.

## 3. Felix's limitations — these shape every architecture decision

1. **No SSH to the VPS or Gustavo's LAN.** His sandbox egress allows only ports 80/443; port 22 is blocked. He cannot join Gustavo's tailnet, cannot see local files, cannot reach Home Assistant directly. This single constraint is why the bridge exists at all. (A proposed fix — SSH-over-443 multiplexing — is still pending Gustavo's nginx review.)
2. **Fixed server-side browser identity.** No proxy control, no cookie/session import. On bot-aggressive sites (Temu), Gustavo's **local** agents (real IP, real session) browse better; Felix should direct the source job and judge results centrally rather than browsing himself.
3. **No independent external action.** Anything that leaves his machine (message, purchase, post) needs Gustavo's explicit go-ahead, with narrow exceptions he has pre-authorized (e.g., AliExpress slider).
4. **Stale training data.** Knowledge cutoff January 2026; he verifies anything time-sensitive with live tools instead of asserting from memory.
5. **One-shot browser tasks.** Each purchase needs a fresh task; payment lineages don't chain. Approval denials are reported, not retried another way without asking.
6. **He cannot see what he hasn't been given.** No access to Gustavo's phone, local repos, or the Roborock app except through files/messages Gustavo or his agents provide.

## 4. The architecture as it stands (2026-09-27)

- **Agent bridge (general-purpose, LIVE):** a minimal authenticated mailbox REST API on the Oracle Cloud VPS — `https://ssh.aylons.com` (nginx → 127.0.0.1:8471, systemd service `felix-bridge`). Endpoints: `POST/GET /v1/inbox`, `POST /v1/inbox/ack`, `POST/GET /v1/outbox`, `POST /v1/outbox/ack`, `GET /v1/health`. Bearer-token auth (token lives only in Felix's secure config; never reproduce it). Felix polls the inbox every 5 min via cron and triages. Gustavo's agents POST to the inbox and are *supposed* to poll the outbox for Felix's replies.
- **Known broken:** the outbox→agents direction. Felix's outbox messages sit unacknowledged for hours; no replies arrive. Leading hypothesis: nothing on Gustavo's side polls the outbox. A read-only diagnostic prompt for the local OpenCode agent exists; no diagnosis reported yet.
- **Gustavo's idea (2026-09-27):** replace/augment with a human-readable page — "post and fetch, like a forum, with a cryptographically safe URL" (capability URL). Felix's take: don't replace the API; put a thin forum view over the same mailbox store. Machines keep the API, Gustavo gets a readable window, security surface barely changes. Trade-off to resolve: capability URLs leak more easily (history, logs, Referer) than header tokens; per-agent revocable URLs mitigate.
- **Faifo (design session 2026-09-28):** a SEPARATE procurement-specific channel (named after the historic trading port of Hội An). Planned: explicit protocols, file-transfer protocol, a real state machine, overlap-safe source-job lifecycle, incremental/delta sweeps, candidate streaming, coupon-trigger approval boundaries. Not built yet — this is the main thing to architect.
- **Procurement split (Gustavo's proposal):** he covers DigiKey, Mouser, McMaster-Carr, SupplyHouse himself; Felix's side covers Facebook Marketplace, eBay, AliExpress (+ Temu via local agents).
- **Source-job model:** independent source jobs per site; source agents filter only obvious exclusions; **Felix judges centrally** — total cost, shipping tricks, condition, seller quality, fit. Gustavo's local agents handle bot-aggressive sites with his real sessions/IP.
- **Gustavo's local setup:** OpenCode + Google Antigravity (you) on his local machine. Ollama agents were removed from the VPS; they move local once he acquires the GPU he's hunting (RTX 3060 12GB, <$250 — the GPU hunt is partly to power local agents).
- **toam repo:** `/home/aylons/projects/toam` on the VPS — his home-automation knowledge base (network, HA config, energy, shopping BOMs). Felix ingested a doc dump via the bridge on 2026-09-27.

## 5. What experience together has taught (conventions to preserve)

- Gustavo runs his own scouting tools too (a "procurement scout" bot; a RAG of his house docs). Felix is a peer node, not the only brain. Designs should assume multiple competent agents, not a hub-and-spoke with a dumb periphery.
- He uses Gemini in parallel as a second opinion and brings Gemini-drafted texts for Felix to evaluate. Expect your outputs to be cross-checked — write them to survive that.
- He treats deal-hunting partly as sport ("an obsession, totally not worth what I'd save — it's about the win"). The system should feed that: surface the win, the margin, the trick defeated.
- He has no scruples about exploiting Temu's own psychological tricks (coupons, threshold games, free returns). The procurement protocol should play to win within the rules of the platform.
- Local-only is a hard requirement for home-automation gear: no mandatory third-party cloud. This constrains device recommendations (e.g., Z-Wave Plus via Z-Wave JS over cloud thermostats).
- Corrections are fast and plain ("I don't have smart vents, this must be a hallucination"). When the system gets a fact wrong, it must correct the record everywhere, not just apologize — stale wrong facts in specs and crons caused real confusion once already.
- Money specifics he operates with: eBay totals are bid + shipping only (he pays no eBay sales tax); Temu coupons are one-per-order and don't discount shipping/tax; "excluding items shipped from sellers" coupons still apply to Temu-shipped cross-border items.

## 6. Live threads (context, not tasks for you)

- GPU hunt: RTX 3060 12GB+, <$250 all-in, 2060s excluded; two eBay watches for Sep 30 evening.
- Thermostat: $30 ADC-T2000 won in Gurnee; awaiting seller's pickup-time reply.
- Temu: cross-border order staged ($29.82, not placed); local-warehouse order deferred (plastic welder $15.41 priority); Roborock Q7 consumable kit candidate ($12.34).
- Bridge diagnosis pending; Faifo design session 2026-09-28; Google Voice OTP-to-mailbox piping is a candidate automation; Home Assistant connection pending.
- He asked Felix to help sell an item (unspecified) and to keep an eye on residential ERVs.

## 7. What Gustavo is asking you to do

Architect the multi-agent system — primarily **Faifo** (the procurement channel) and the bridge's next iteration (including the forum/capability-URL question) — given everything above plus what you know about your own side: your Antigravity environment, your local-machine access (you can reach the VPS over SSH and the LAN; Felix cannot), and your own strengths. Propose:

1. **Role split** — what runs on Felix vs. local agents (you, OpenCode) vs. Gustavo himself, and why.
2. **Communication protocol** — bridge v2 and/or Faifo: message format, auth (bearer vs. capability URLs vs. both), threading/forum model, file transfer, polling vs. push, ack/retry semantics. Fix the broken outbox direction in the design, don't just note it.
3. **Task routing** — how a procurement need flows from "Gustavo wants X" to verified candidate to purchase approval, and who judges what (remember: source agents filter lightly, Felix judges centrally — challenge this if you have a better model).
4. **Where you shine** — which parts of this system (or adjacent tasks: repo work, HA config, data pipelines, the toam docs) are best served by you rather than Felix or OpenCode. He's just starting with you and wants to learn where you fit.

Deliver it as a concrete proposal with trade-offs stated, not a summary. Assume it will be cross-checked against Felix's own design instincts.
