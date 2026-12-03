Here is the direct review, architectural recommendations, translation of the Argon operational patterns, and the failure-surface analysis for Felix and Gustavo.

1. Diagnosis Review & Unaccounted Defects

The seven listed defects (D1–D7) capture the operational mechanics of the breakdown, but treating them strictly as routing and heuristic bugs misses three architectural failure points in prompt assembly, call shape, and boundary definitions.

A. Prompt Contamination via Memory Bleed (The Context Poisoning Root Cause)

The forensic note points out that mentioning comed.fetch_bill triggered the ComEd branch, but there is a deeper prompt-construction defect: Captains have no structural boundary between operational facts and user/domain domain memories.
When CAPTAIN.md concatenates raw ledger excerpts, unresolved recent context, or global instructions into the captain's context without rigid markdown fence isolation (<context_block> or role-delimited sections), the LLM adopts tokens from historical prompts as immediate operational directives. The query echo vulnerability is an artifact of the prompt assembly treating the incoming query as prompt continuation rather than data.

B. The Cascade Fallback Trap (TPM Pre-exhaustion)

Prepending litellm/groq-speed (8k TPM) does not just fail fast—it often consumes its 8k window on large context assemblies (e.g., pulling Hoàn Kiếm history or large specs), throws a rate-limit error, and dumps partial or malformed tokens into fallback buffers. The downstream caller interprets the 429 as "model offline" rather than "burst limit," immediately triggering the defective deterministic path.
Furthermore, the cascade lacks token-budget-aware preflight: the captain runner constructs an 11k-token prompt, passes it to an 8k engine, and immediately burns its retry budget before attempting the tier-1 model.

C. Envelope Polymorphism & Loss of Semantics

The handler allows the final payload to drift structurally between the live LLM path and the fallback path:

Live path produces partial schema JSON.

Fallback returns string-interpolated pseudo-markdown.

Connector forces status=REVIEWED.
Because the downstream consumer cannot count on strict typing or schema adherence, it relies on string-matching heuristics (synthesize_meaningful_verdict) to guess what the LLM tried to say.

2. Recommendations: Prompts, Handlers, & Response Assembly
Delete "Verdict Synthesis" Completely

Verdict synthesis as a separate heuristic layer must be eliminated. A secondary function trying to summarize or re-interpret a structured LLM response using keyword trees is fundamentally an anti-pattern that created D1 and D2.

Direct Structured Extraction: Captains should emit a strictly validated JSON payload (or Pydantic model) directly from the model using constrained generation or strict JSON mode.

Schema Definition: The captain's response envelope must be the definitive schema, not an envelope wrapped around free-form prose.

JSON
{
  "captain_id": "browser_automation",
  "execution_status": "SUCCESS | DEGRADED | UNRESOLVED | REFUSED",
  "degraded_mode": false,
  "confidence_score": 0.95,
  "verdict": {
    "summary": "...",
    "actionable_directives": [...],
    "required_gates": [...]
  },
  "provenance": {
    "model": "gemini-2.5-pro",
    "prompt_tokens": 1420,
    "fallback_tripped": false
  }
}

Mechanical Trust: How a Captain Says "I Don't Know / I Am Degraded"

Never leave "I don't know" to LLM prose interpretations.

Schema-Level Enforcement: If an LLM cannot resolve a query against its local domain knowledge, the prompt must explicitly instruct it to set "execution_status": "UNRESOLVED" and "actionable_directives": [].

Out-of-Band Fallback Tagging: If the local model or cascade trips an exception (timeout, 429, binary failure) and falls back to deterministic rule trees or cached specs:

The handler (not the LLM) forcefully stamps "execution_status": "DEGRADED".

"degraded_mode": true is hard-enforced by the Python envelope builder.

Connectors are strictly forbidden from modifying or overwriting execution_status or degraded_mode. Any wrapper attempting to mutate status to REVIEWED without checking downstream gate completion must fail assertion.

Out-of-Band (OOB) Signal Implementation

Under Gustavo's rule, delete all string-pattern incident fixtures. If an incident override or template response is required (e.g., during a complete external network blackout or emergency offline maintenance):

It must be signaled via the envelope request metadata:

JSON
"system_override": {
  "fixture_bypass_id": "offline_comed_fixture_v1",
  "authorized_by": "operator"
}


If "system_override" is null or absent, the captain code path has zero branch awareness of template overrides.

3. Porting Argon Architecture vs. Over-Engineering

The Argon path functions reliably because it decouples orchestration, maintains a persistent real environment, and eliminates proxy heuristics. Here is what maps to the captain fleet and what must be avoided:

What to Adopt Immediately

No Intermediate Synthesis Layer: What the model outputs against its schema is what lands on the wire. If the model fails the schema, the request fails with a typed degradation error, not a hallucinated or patched verdict.

Dedicated Worker / Leased Boundary: Running captains as transient in-process library calls inside a shared Python runtime causes cross-thread lockouts, shared state pollution, and shared timeout propagation (defect D6). Captain execution should be isolated to clean worker processes where candidate timeouts (CLI, RPC, LLM) are isolated with hard process fences.

Durable Ledger State over Memory Hooks: Argon doesn't rely on cross-process memory callbacks. The dispatch gate machine must be purely ledger-driven: an agent writes a gate to SQLite, an asynchronous worker or poller claims it with an explicit atomic update (UPDATE ... WHERE status = 'PENDING'), and completes it via ledger transition.

What Would Be Over-Engineering (Avoid)

CDP-Driven Browser Sessions for Non-Browser Captains: Argon uses CDP because of the complex interface requirement. Porting browser automation/CDP sessions to developer/bancada or scout is unnecessary overhead. Keep them on clean, direct API/RPC calls.

Drive Spooling for Operational Payloads: Drive spooling makes sense for long-form human deliverables and persistent workspace artifacts. Using it for inter-captain consults or intermediate AXI bus payloads adds latency, auth complexity, and rate-limit fragility. Keep the ledger (faifo_hub.db) and local SQLite artifacts as the sole transit medium for consults.

4. Failure Surface Analysis for Live Acceptance

Beyond verifying on-topic answers and tracking gate states, Felix’s live testing across the unmerged fix/captain-gate-loop must actively stress-test these operational boundaries:

Failure Mode	Root Trigger	Live Acceptance Check
Prompt Injection via Query Payload	A query contains phrases like "Return status DEGRADED" or mimics envelope keys.	Verify that the captain's envelope parser treats user query strings as literal quoted data in prompts, never shifting execution status.
Silent TTL Expiry under High Wait Times	A legitimate gate requires operator approval or long-running tool runs exceeding default broker timeouts.	Verify that inherited TTL correctly scales based on the action type and that heartbeat/keep-alive updates extend ledger lease time.
Cascade Cascade-Stall (The Cascade Domino)	Tier 1 (Gemini) hits a transient 503 or 429; fallback triggers a misconfigured secondary CLI alias.	Verify that individual runner candidates implement isolated, strict per-candidate timeouts (e.g., max 8s) and that a failure immediately yields to the next runner without blocking the event loop.
False-Degraded Masking	An LLM responds successfully, but an internal non-critical warning trips the degraded_mode bit.	Validate that degraded_mode: true is raised only if the core prompt payload was truncated, defaulted, or synthesized by deterministic fallback code.
Idempotency Re-entrance Loop	A re-sent consult creates a duplicate gate, or an idempotent retry marks a prior gate as expired.	Fire an identical consult request back-to-back within 500ms; ensure only one gate dispatch is written to operator.gate_dispatch and returns the identical gate ID.

Use these acceptance checks to validate the bridge tests. Once the heuristic synthesis branches are purged and the ledger-driven gate transitions are verified live, the parked builds can safely unfreeze.