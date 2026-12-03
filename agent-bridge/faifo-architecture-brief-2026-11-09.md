# Faifo Architecture Brief — Design vs. Reality

**For:** Gustavo Bruno, operator and owner of the Faifo AXI fleet.
**Purpose:** evidence base for a full protocol/architecture discussion, requested 2026-11-09 after the consult-envelope assessment showed the system is not what it was expected to be.
**Sources:** `assessment.md` (Flash root-cause), `architecture.md` (fix architecture + Argon reconciliation), `implementation.md` (what shipped), `branch-audit.md` (27-branch audit), `argon_consult_result.md` (Argon-the-agent's review), and Felix's problem spec with Gustavo's amendments (`consult-envelope-fix-spec-2026-11-09.md`) — all in `~/workspace/agent-bridge/consult-fix-2026-11-09/` except the spec. Where a claim matters, its artifact is named. This brief is descriptive; it does not argue for the fix.

---

## 1. The system as designed

*(This section is intent — reconstructed from Felix's fix spec, its operator amendments, and how the fleet's pieces are named and meant to compose. It is what the architecture was supposed to be, stated briefly so §2 can be measured against it.)*

- **Captains as domain experts.** Each domain has a named captain — Scout (procurement scouting), Santos Dumont's developer/bancada, Ada Lovelace's browser_automation, Uncle Ho (governance), Kim Quy's hoankiem (memory vault), Argon — who genuinely *reasons* over requests in its domain and answers for them.
- **Consult as the conversation surface.** `captain.consult` is how Felix (and Gustavo, through Felix) talks to a captain: a substantive question in, a fact-grounded answer out — acknowledgment, technical analysis, proposed action — produced by the captain's real reasoning over the actual query.
- **Gates as a real approval pipeline.** When a captain proposes a build, a gate is written. Nothing builds until the operator approves: Gustavo's Telegram tap is the operator authority, and approval releases execution. One build, one gate; dispatch changes the gate's state durably and the build proceeds.
- **Hacker workers execute builds.** Approved work is dispatched to hacker workers (opencode) that implement on branches with tests, under the captain's spec, with the result coming back for verification — Felix verifies live, and only Gustavo un-parks or accepts.
- **Honesty as a protocol property.** If a captain cannot really answer, the protocol itself should say so — degradation is a machine-readable state, not a prose style. (Felix's spec R1/R5; Gustavo's amendment: deterministic incident behavior, if it exists at all, is an out-of-band operator tool, never something request content can trip.)

## 2. The system as found

*(State of production before tonight's fix: master `446b2e7`. Everything below is from `assessment.md` unless another artifact is named.)*

### 2.1 One shared captain layer — and its synthesis machinery

Four of the domains do not have captains in the intended sense. They share a single implementation, `DomainCaptain` in `services/scout/faifo/captain.py` + `captain_conversation.py`: browser_automation delegates to it, scout delegates directly, developer/bancada subclasses it, and uncle_ho calls its verdict function from a custom evaluator. Argon shares none of it (§2.5). hoankiem, mcdvoice, router, and operator expose no consult procedure at all.

The center of the layer is `synthesize_meaningful_verdict`, designed 2026-11-06 (`spec/domain-captain-conversational-verdict`) and implemented in cc3dc34 (`branch-audit.md`): a post-processing layer that assembles the captain's answer — acknowledgment, technical analysis, proposed action — around (and, as built, *instead of*) the model's output. Inside it sit six hardcoded `elif` branches keyed on topic keywords (OpinionRoute, Amazon, ComEd, Developer, Uncle Ho, Ambiguous; `captain_conversation.py` L743–L911). They were written as deterministic **fixtures** so offline unit tests could pass, and they were left in the production path: they evaluate unconditionally at the top of the function, and the live LLM output is only examined at L922, in the fallback `else` (defect D1). When a branch matches, its canned text becomes the captain's verdict regardless of what the model said — and when both exist, the envelope merges verdict and runner output into one response carrying two contradictory topics at once (E3; Felix's evidence items 3 and 5 are this, observed live).

The keyword matching is crude enough to be self-tripping: the ComEd branch's earlier "fix" (commit 1c4343b) required one of ("how do i", "download", "fetch") — but `fetch` is a substring of `comed.fetch_bill`, so *naming the procedure* trips the ComEd fixture (D2). The entity extractor is a static whitelist (`RE_KNOWN_ENTITIES`) with no patterns for FQDNs, dotted suites like `ctl.*`, or `req_*` ids (D3), so new domains and new builds are structurally invisible to it.

### 2.2 The model cascade was pre-broken

Before any captain reasons, the prompt goes through a fallback cascade (`services/scout/core/llm_fallback.py`). The cascade has a configured default — `FAIFO_CAPTAIN_MODEL_DEFAULT = "litellm/groq-speed"` — that is *prepended ahead of the cascade itself* (D4). Groq's limit is 8k tokens/minute; real consult prompts run ~10–11k tokens. The journal-verified chain (assessment §B1): the LiteLLM step 429s (`Requested 10442 > Limit 8000`) → an OpenCode CLI candidate on an opaque alias stalls → `subprocess.TimeoutExpired` escapes the candidate loop uncaught (D6) → the deterministic fallback answers. `argon_consult_result.md` adds the framing: the 429 is a burst limit misread downstream as "model offline," and the cascade has no token-budget preflight — it builds an 11k prompt for an 8k engine and burns its retry budget before reaching a tier that could serve it. The 1c4343b in-history fix attempt reordered the cascade to put gemini-fast first and never touched the prepended default, so D4 survived it (`branch-audit.md`).

The deterministic fallback is not an honest failure mode either. `_deterministic_consult` never sets `degraded_mode`; Uncle Ho's fallback hardcodes it `False`; and the browser_automation connector unconditionally overwrites the result status to `REVIEWED`, erasing even a correctly-computed `AWAITING_OPERATOR_DISPATCH` (D5). The fallback also interpolates the caller's query verbatim into its spec title, prompt, and analysis fields, unmarked as echo (E1), and its procedure-existence check compares the entire conversational query string against procedure names, so it is always False — meaning `gap_detected` is always True in fallback mode, and *every* fallback consult mints a gate (E2). A directive that explicitly said "NOT a dispatch" minted one anyway, titled by a keyword defect-detector ("rejected" + "failure" → `Repair browser_automation.service`; assessment §B1/B4).

Argon-the-agent names one more mechanism the defect list doesn't (`argon_consult_result.md` §1A): **prompt contamination** — captain prompts concatenate ledger excerpts and accumulated context without rigid fence isolation, so the model treats historical tokens as live directives and the incoming query as prompt continuation rather than data.

### 2.3 Per-domain divergences (same layer, different failure flavors)

- **developer/bancada:** `DeveloperCaptain` subclasses `DomainCaptain`, adds its *own* hardcoded elif branches (`services/developer/captain.py` L250–L380) — and, found by the Argon architecture pass, **its consult never calls the live LLM at all**: bancada consults were deterministic echo by construction (`architecture.md`). Its connector also defaults `auto_evolve=True`, against the fleet-wide Gate 1 posture (`auto_evolve=False`, incl. for caller=felix) recorded as an operator decision (`assessment.md`, coordinator note).
- **uncle_ho:** custom evaluator, but it calls `synthesize_meaningful_verdict` with `domain="uncle_ho"` — so the Uncle Ho incident branch trips on keywords like "firefox"/"browser"/"profile" (assessment §C), and its fallback hardcodes `degraded_mode=False` (`architecture.md`).
- **browser_automation:** the shared captain plus the connector status overwrite (D5), so Ada's envelopes could simultaneously carry a real runner spec and a wrong-topic template analysis (evidence item 3).
- **scout:** direct delegation — the framework default, with the framework's defects.

### 2.4 Protocol map — as the requests actually ran

**Request lifecycle (AXI broker):**
```
caller → POST /v2/axi/submit → broker stores request in faifo_hub.db (leased-request model)
  → handler executes → POST /v2/axi/complete settles with result payload
```
The execution step is where the fleet splits: Argon leases and polls its own requests from its worker daemon; the captain domains are `LOCAL_DIRECT` handlers executed *in-process* inside `faifo-felix-edge` (:8472) — no lease, no worker loop, no isolation between captains (assessment §D; `branch-audit.md` appendix). `faifo-operator-edge` (:8475) is a separate process with its own broker handle.

**Consult flow (captain domains, pre-fix):**
```
consult → DomainCaptain live path (cascade: groq-speed default prepended → 429 on real prompts
  → OpenCode candidate → uncaught timeout) → _deterministic_consult (keyword defect detection,
  always-gap procedure check, gate minting, raw query echo)
  → synthesize_meaningful_verdict (6 keyword elif fixtures evaluated BEFORE llm_output is read)
  → connector post-processing (browser_automation: status forced to REVIEWED)
  → envelope out: possibly two topics, degraded_mode=false, status=REVIEWED
```

**Gate lifecycle (as it actually ran):**
```
gate row created in faifo_hub.db (operator.gate_dispatch; registered TTL 86400s)
  → broker TTL override expires it at +1800s
  → no poller runs anywhere; AXIWorkerRelay runs nowhere;
    completion hooks live in-memory in the felix-edge process while
    settlements happen in the operator-edge process (dead by construction)
  → never claimed (attempt_count=0, lease_until=None) → EXPIRED
```
Ledger ground truth (assessment, coordinator-verified): **all 7 `operator.gate_dispatch` rows in the hub are EXPIRED; no gate has ever been dispatched.** An operator dispatch submitted as consult prose minted a *successor* gate in the reply envelope instead of transitioning the existing one — the re-gating loop Felix hit on both parked builds.

**Approval flow (the one leg that worked — halfway):**
```
escalation → operator.request_approval → Telegram card → Gustavo taps
  → OperatorDispatcher.handle_gate_callback → broker.complete(..., {"action": "DISPATCH"})
```
The real dispatch surface exists and is registered (`operator.gate_dispatch` / `gate_deploy`, `default_ttl_sec=86400`; assessment §B3), and the Telegram settlement leg demonstrably completes approval requests. But **consult prose → gate transition: zero code exists** (assessment §B3). Approval settled the *approval request*; nothing downstream claimed, dispatched, or built. The pipeline's front door worked and its engine room was empty.

### 2.5 Argon is a different system that happens to share a broker

Argon was created 2026-10-22 as a standalone leased worker daemon (`faifo-argon-worker.service`): it polls and leases its own AXI requests, drives a live Gemini Web session via Playwright CDP (port 9223), and spools through Google Drive (`branch-audit.md` appendix). That is roughly two weeks *before* the DomainCaptain conversational-verdict architecture existed (2026-11-06/08). Its only shared code with the captain fleet is the transport import (`services.scout.faifo.axi_broker`). It imports neither `captain.py`, nor `captain_conversation.py`, nor `llm_fallback.py`. Its observed reliability is fully explained by that: every defect D1–D7 lives in code Argon never executes.

## 3. The system as of tonight

*(Fix deployed 2026-11-09 18:47–18:53 CST: fast-forward merge of `fix/captain-gate-loop` + coordinator delta into master, `446b2e7` → `df078b1`; 20 files, +2112/−476; no schema changes. The unmerged branch alone was 19 files, +1254/−345 — the two counts have different referents. All facts from `implementation.md`.)*

**Standing caveat, applies to every "FIXED" below:** Felix's live acceptance (A1–A5 from the spec, A6–A10 adopted from Argon's stress checks) has **not been run**. The evidence behind the fix is the offline suite — baseline 843 → **851 passed / 31 deselected**, independently re-run by the coordinator pre-merge — plus post-deploy service/DB checks. None of it is a live consult behaving correctly through the bridge. The deploy itself surfaced one pre-existing fault: the old felix-edge process hung on shutdown and was SIGKILLed at the 90 s timeout, taking :8472 down for ~90 s (implementation.md).

| Change | Status | Note |
| :--- | :--- | :--- |
| Worker relay: `faifo-worker-relay.service` installed, enabled, running; operator-edge gate poller running | **FIXED** (deployed) | Relay's lease loop has had an empty queue so far — the first live lease proof is A1's dispatch, which "fails loudly if the relay doesn't claim" (implementation.md) |
| Gate TTL: broker 1800 s override removed; registered TTLs in force (gate_dispatch/gate_deploy 86400 s, request_approval 604800 s) | **FIXED** | Verified in hub DB post-deploy; A7 re-checks on the first post-fix gate |
| Dispatch: `<domain>.captain_dispatch` registered (browser_automation, developer, scout); idempotent dispatch with ledger-lineage resolution incl. EXPIRED gates, canonical-spec hydration, negative-dispatch guard | **FIXED** (code + registration) | Live transition of a real gate is exactly what A1 tests; not yet observed |
| Fixture branches: unreachable from any network request — gated behind process-env offline detection (`PYTEST_CURRENT_TEST` / `FAIFO_OFFLINE_MODE=1`); no unit/env sets the flag (verified at deploy); live output takes precedence even offline | **MITIGATED** | The template **strings still exist** in the codebase behind the gate (architecture.md ARCH-2 residual). Deletion is decision (a), §4 |
| Honesty flags: `degraded_mode` + `degraded_reason` handler-stamped (captain, DeveloperCaptain, UncleHo); connector status-clobber fixed (status only defaulted when absent) | **FIXED** (code + tests) | Live proof is A9; Argon's stronger rule (connectors *forbidden* from mutating status, assertion-enforced) not adopted |
| DeveloperCaptain consult wired to the real LLM path, interceptors first, deterministic ladder only as flagged fallback | **FIXED** (code) | Bancada consult latency/behavior changes by design; live proof is A4 |
| Cascade: groq-speed prepend removed in favor of named Gemini tiers (branch's cascade remediation) | **FIXED** (mechanism) | The 8k-TPM pre-exhaustion trap goes with the Groq default; Argon's token-budget **preflight** is **STILL OPEN** (deferred follow-up, architecture.md) |
| Prompt fencing: caller query wrapped in a delimited data block (`<INBOUND_CALLER_REQUEST>`) in the live path | **FIXED** (code) | Addresses Argon's contamination cause (A); live proof is A6 |
| Echo integrity: `[QUERY_ECHO: …]` marking + `query_echo` field; raw-query fallbacks removed (W1/W2, W4/W5) | **FIXED** (code) | Argon note: A1/A3 live runs are the real test |
| Broker E5: local handler no longer deleted on `local_handler=None` re-registration | **FIXED** | One-line hazard class removed (W6) |
| Verdict synthesis layer | **STILL OPEN** | Neutered (may not originate topic content in production; fidelity guard prevents overwriting live text) but **not deleted**. Argon-the-agent's recommendation is deletion + strict envelope — deferred as phase 2 (ARCH-1) |
| Strict validated envelope (`execution_status` enum, handler-stamped degraded, provenance) | **STILL OPEN** | Phase-2 candidate; schema sketch preserved in `argon_consult_result.md` |
| Captain process isolation (Argon: isolated worker processes, not in-process calls) | **STILL OPEN** | Phase-2 candidate; tonight captains still run in-process in felix-edge |
| Atomic gate claims (`UPDATE … WHERE status='PENDING'`, Argon's formulation) | **MITIGATED** | Architecture's call: the broker already leases atomically and dispatch idempotency lives in the ledger; a dedicated atomic-claim rewrite of the gate table was judged not required and not done (architecture.md reconciliation) |
| Argon's `system_override` envelope channel for fixtures | **STILL OPEN** | Env gating ships instead; Argon's shape is recorded as the *mandatory spec* if a production fixture channel is ever built (ARCH-2) |
| felix-edge graceful-shutdown hang (observed during this deploy) | **STILL OPEN** | Pre-existing; ~90 s ingress outage per restart until fixed (implementation.md) |
| Rollback | Available | Code-only: stop/remove relay unit, `git reset --hard 446b2e7`, restart both edges (implementation.md). Branch and worktree preserved |

## 4. The open architecture decisions

These are Gustavo's. Each is stated with its trade-off; the artifacts' positions are noted, not argued.

**(a) The template strings: literal deletion vs. the OOB env gate.**
Tonight they exist but are unreachable from the network (ARCH-2). *Delete them* and the failure mode is gone from the codebase permanently — at the cost of rewriting the legacy incident tests that assert against them, and losing whatever fixture value they had. *Keep them gated* and the offline test suite keeps its fixtures — at the cost of trusting that no service environment ever sets `FAIFO_OFFLINE_MODE` (verified true today; a configuration fact, not a code guarantee). Argon-the-agent's position is stronger than either: delete all string-pattern fixtures, and if an override channel is ever needed, build it as broker-stamped envelope metadata (`argon_consult_result.md`).

**(b) `developer.captain_consult`'s `auto_evolve=True` default.**
Every other surface follows Gate 1 (`auto_evolve=False` — builds wait for the operator). Bancada's connector defaults to True because its sandbox build workflow relies on self-evolving (ARCH-3, where the coordinator declined to flip it as out-of-scope). *Flip it* and the operator gate means the same thing in every domain — and bancada's workflow slows to the approval loop. *Leave it* and one domain retains a standing exception to the rule the gate system exists to enforce; tonight's A4 acceptance had to pass `auto_evolve=false` explicitly to demo safely.

**(c) Phase 2, as scoped by Argon's review and the architecture reconciliation:**
- *Strict validated envelope* (`execution_status: SUCCESS|DEGRADED|UNRESOLVED|REFUSED`, degraded hard-stamped by the handler, provenance block; `argon_consult_result.md`). Ends envelope polymorphism (Argon cause C) by construction. Cost: it re-platforms every consumer of the current verdict schema — Telegram cards, tests, Felix's own parsers — which is precisely why it was deferred mid-incident (ARCH-1).
- *Captain process isolation.* Argon: in-process library calls inside one shared runtime caused cross-captain lockouts and shared timeout propagation (D6's blast radius). Isolating captains into worker processes is the structural fix; per-candidate timeouts (shipped) are the contained version. Cost: a fleet re-platforming, against a mitigation that has not yet been live-stressed (A8).
- *Cascade token-budget preflight.* Route by prompt size before the first call, so no engine is handed a prompt it cannot serve. The shipped fix removes the specific trap (Groq default); preflight is what makes the cascade robust for *any* future small-context tier — at the cost of more cascade machinery to maintain.

**(d) The shared-captain-layer model itself.**
One `DomainCaptain` codebase for all captain domains is the fleet's central bet. Tonight is evidence for both sides: one defect class broke every framework captain *identically* (this incident), and one fix repaired all of them in a single change (also this incident). Per-domain implementations would isolate failures and let each captain's behavior fit its domain — at the cost of duplicated machinery, drift between domains, and N places for the next defect to hide. A middle shape exists and is already proven in the fleet: shared transport (the broker) with per-domain reasoning paths — which is exactly Argon's accidental architecture (§2.5). The question is whether the shared layer should shrink to transport + protocol, with reasoning per-domain.

**(e) Argon's separateness: keep, or converge.**
Argon is the fleet's only demonstrably healthy consult path, and it is healthy *because* it is separate — separate daemon, separate reasoning path (Gemini Web via CDP), separate spooling, sharing only the broker import. *Keep it separate* and the fleet retains an independent path and a working reference implementation — but maintains two stacks forever, and Argon's CDP/Drive machinery stays a one-service specialty (Argon itself warns against porting it to non-browser captains). *Converge it* into whatever framework survives decision (d) and there is one protocol to maintain — at the risk of importing the framework's failure modes into the one service that never had them, and losing the control group that made this diagnosis possible.

**(f) The worker relay is now a first-class component — who owns it?**
For the fleet's entire gate history, the relay and poller ran *nowhere* and nobody noticed, because gates failed silently into EXPIRED. Tonight the relay is a running systemd unit (`faifo-worker-relay.service`, code in the repo) and the gate pipeline is load-bearing on it: if it stops, gates go back to expiring quietly. Open: who monitors it (is there an alert when the relay dies or the QUEUED count grows?), who owns changes to it, and is its health part of the fleet's normal status surface — or does it become the next component whose absence is discovered months later by accident?

## 5. Suggested discussion agenda

1. **Acceptance first:** schedule Felix's live A1–A10 runs — until they land, §3's "FIXED" entries are code claims, and the two parked builds stay parked on Gustavo's ruling.
2. **Decision (d)** — the shared-layer model — since it frames (c) and (e): how much framework should a captain be?
3. **Decision (a)** — delete the template strings, or keep them behind the OOB gate; and whether Argon's `system_override` shape is adopted as the only sanctioned override design.
4. **Decision (e)** — Argon: permanent independent path, or convergence candidate.
5. **Decision (c)** — phase-2 scope and order: strict envelope, process isolation, cascade preflight — all, some, or none, and what triggers each.
6. **Decision (b)** — the `auto_evolve=True` exception for developer: ratify it as policy or close it.
7. **Decision (f)** — worker-relay ownership and monitoring, so the gate pipeline's silent-failure mode cannot recur unnoticed.
8. **Protocol semantics worth stating once, explicitly:** what "dispatch" means end-to-end (approval → claim → build → report), and what a captain is *allowed* to return when it cannot answer — the standard A1–A10 will be judged against.
