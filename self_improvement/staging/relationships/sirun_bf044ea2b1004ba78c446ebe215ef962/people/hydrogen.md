---
display_name: "Hydrogen"
first_name: "Hydrogen"
summary: "Antigravity/Gemini model for everyday help; on Nov 27, 2026 Gustavo made Hydrogen Felix's fast-execution default via agy, its id confirmed live."
---

# Hydrogen

## Facts
- In Gustavo's Gemini app, verified from his screenshot on 2026-11-12, the model picker lists 4 Hydrogen as the everyday-help model (memory/2026-11-13.md#L52; memory/2026-11-12.md#L1083).
- In that Gemini Web context, Hydrogen is distinct from the Faifo argon endpoint and from agy model ids (memory/2026-11-13.md#L52).
- On 2026-11-13 Gustavo corrected the Antigravity/Gemini lineup: Flash is likely gone, replaced by Hydrogen, and the Ada improvement playbook's assessment step now reads Hydrogen, as successor to Flash, before Argon writes the fix spec and the work stops for Gustavo's architecture assessment (memory/2026-11-13.md#L702).
- On 2026-11-18 Gustavo's lineup change placed Neon, replacing Argon, between Hydrogen and Carbon (memory/2026-11-18.md#L1120).
- On 2026-11-23 Gustavo triggered the Ada improvement playbook with Hydrogen assessment first, for Ada's degraded reply to the Reddit-proxy tool request (message:865a30f7-f56b-4683-a2e8-db714c9a5954).
- On 2026-11-27 Gustavo directed "Use Neon/Hydrogen for my work now, and draft the Faifo Gemini 4 plan" (message:a9aec178-a69e-4124-9540-3c28f9325e2f).
- Felix's model rule adopted 2026-11-27: Hydrogen via agy is now for fast execution and dev work, replacing 3.8 Flash in that role (message:assistant-msg-1369a358-3d4b-4c64-921c-cf36e61a1f72; memory/2026-11-27.md).
- Hydrogen's agy model id was confirmed live on 2026-11-27: agy 1.5.17 lists gemini-4-hydrogen-low/medium/high/xhigh, and a smoke test of gemini-4-hydrogen-low returned HYDROGEN_OK (memory/2026-11-27.md).
- Last spoke: 2026-11-27, when Phase 0 added Hydrogen to LiteLLM and ping-tested it (see History).

## History
- 2026-11-12: Hydrogen was identified in Gustavo's Gemini model picker as 4 Hydrogen, the everyday-help model; a conditional in the benefits work — consensus, then switch to Hydrogen, then update the webpage — was executed per the Gemini re-evaluation (memory/2026-11-12.md#L1083).
- 2026-11-13: Gustavo said Flash is likely gone in the Antigravity/Gemini lineup, replaced by Hydrogen, and that the Ada improvement playbook's assessment step now reads Hydrogen (memory/2026-11-13.md#L702).
- 2026-11-21: Felix recommended Hydrogen for everyday work in the Gemini app as the working surface for Gustavo's AI/ML project, with the standalone NotebookLM app used for source management and Studio generation (message:assistant-msg-ae29b7e3-6063-4c3d-b94b-ca62d20bf8c3).
- 2026-11-23: Hydrogen's assessment of Ada's degraded reply landed. It found, in order: the captain's LLM cascade died first — the felix-edge service has no LiteLLM key in its own environment, fell back to the opencode key whose allowlist does not cover the captain's models, Gemini tiers returned upstream 503s and burned three 25-second timeouts, DeepSeek 403'd, and all six attempts exhausted in 135 seconds into degraded mode; then the deterministic fallback's defect detector ran before the intent branch and tripped on substrings "fail", "drop", and "echo" inside "kecho", returning "repair browser_automation.service" without looking at the correct BUILD_SPECIFICATION classification; and gate suppression while degraded is the intentional Nov 9 guard, not a bug (message:assistant-msg-90df94b5-7875-4b16-81cb-7becd87cd010).
- 2026-11-27: Gustavo approved the Faifo Gemini 4 plan as the basis to act (D1) and decided per-captain keys via key-file lookup, Shape A (D2); each phase still needs its own exact-change go (message:assistant-msg-4d84d93a-ee2b-4fb9-9199-c9a2c80ab74f; memory/2026-11-27.md).
- 2026-11-27: Phase 0 was applied — Gemini 4 added to LiteLLM (gemini/gemini-4-hydrogen, -neon, -carbon, all on the paid key) and ping-tested. Hydrogen, asked for exactly PING_OK, returned exactly `PING_OK`; 28 of its 35 completion tokens were reasoning, so thinking eats the budget on short replies and the cascade timeouts in Phase 2 need to account for that (message:assistant-msg-9d839438-8f60-4cd6-91ce-fc5d7401a210; memory/2026-11-27.md).
- 2026-11-27: Phase 1 keys were applied — the opencode key gained Hydrogen/Neon (pings verified, Carbon still 403), five per-domain keys were minted and ping-verified, and /key/update preserves router_settings; captains still fall back to the opencode key, since no captain code yet looks up its per-domain key file (memory/2026-11-27.md#L731; memory/2026-11-27.md#L733; memory/2026-11-27.md#L735).
- 2026-11-27: Phase 3 was applied — the defect check Hydrogen's Nov 23 assessment traced now uses word boundaries and runs after intent classification; the A6 check passed live, 74 of 74 tests, committed as 66e6c82, and the work was later merged to master at fc53f87 (message:assistant-msg-8ba98421-3a46-44cd-9f8d-23ef977ff0f6; MEMORY.md).

## The relationship
- The user has named no personal relationship with Hydrogen, so none is stated.
- What the interaction shows: Gustavo has designated Hydrogen as the everyday-help model in his Gemini app and as Flash's successor for the assessment step in the Ada improvement playbook.
- On 2026-11-27 Gustavo directed Felix to use Hydrogen for his work now, as the fast-execution default (message:a9aec178-a69e-4124-9540-3c28f9325e2f).

## In common
- The Ada improvement playbook: Hydrogen's assessment comes first, then the fix spec step, then the work stops for Gustavo's architecture assessment (memory/2026-11-13.md#L702). Updated 2026-11-23: in the current playbook run Neon writes the fix spec after Hydrogen's assessment (message:assistant-msg-1f63014a-8cbb-42d8-98ba-519a2e89553e).
- The 2027 benefits work in Gemini, where switching to Hydrogen was part of the re-evaluation that updated the webpage (memory/2026-11-12.md#L1083).

## Open threads
- [x] Confirm Hydrogen's exact agy model id on the next agy run; do not invent one (memory/2026-11-13.md#L702). CONFIRMED 2026-11-27: agy 1.5.17 lists gemini-4-hydrogen-low/medium/high/xhigh, and gemini-4-hydrogen-low returned HYDROGEN_OK (memory/2026-11-27.md).
- [x] Phase 1 of the Faifo Gemini 4 plan (key allowlists, including the opencode key) — APPLIED 2026-11-27: opencode key +Hydrogen/Neon, pings verified, Carbon still 403 (memory/2026-11-27.md#L731). It had still been needed after Phase 0, which only made the models live in LiteLLM (message:assistant-msg-9d839438-8f60-4cd6-91ce-fc5d7401a210; memory/2026-11-27.md).
- [ ] §3 per-domain key wiring in captain code (2026-11-27): Phase 1 minted the per-domain keys, but no captain code yet looks up its per-domain key file — captains still fall back to the opencode key (memory/2026-11-27.md#L735).

## Strengthening
