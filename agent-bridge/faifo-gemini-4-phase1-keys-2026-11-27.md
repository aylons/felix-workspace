# Faifo Gemini 4 — Phase 1 Key Changes — DRAFT for Gustavo's review

**Status:** APPLIED 2026-11-27 ~16:05–16:15 CST (Gustavo's go, "apply it in that order, opencode first as the canary"). All of §1a–1d and §2a–2e are done and verified live. §1e (telegram, optional) was NOT applied — deferred. §3 (Shape A code change) was NOT applied — separate go. No code changed, no service restarted (key changes take effect immediately in LiteLLM; the pings below prove it).
**Date:** 2026-11-27
**Author:** Félix, at Gustavo's direction ("draft the exact Phase 1 key changes")
**Parent plan:** `faifo-gemini-4-plan-2026-11-27.md` (D1 approved, D2 Shape A decided). Phase 0 is DONE (Gemini 4 live in LiteLLM, all three ping 200).
**How the current state was established:** read-only probes, 2026-11-27 ~16:00 CST. For each key file, one `POST /v1/chat/completions` for `gemini-4-hydrogen` (`max_tokens: 1`): a 403 returns the key's full allowed-models list in the error message, a 200 means allowed. No key value was printed, at any point, by any probe. Key files were only ever read by `cat` into a shell variable inside the VPS session.

## 0a. Application results (2026-11-27, verified live)

Mechanism used: `POST /key/update` and `POST /key/generate`, master-key auth, master key sourced at runtime via `docker exec litellm printenv LITELLM_MASTER_KEY` (never printed, never written to a file). Helper: `/tmp/litellm_key_admin.py` on bruno-home (prints only model names, aliases, budgets, settings, ping statuses — never key values). `/key/info` returns a nested `{"key": ..., "info": {...}}` shape — the first info call looked empty until that was found.

- **Canary 1a (opencode): APPLIED.** Before: 20 models, spend $2.50, max_budget $50.0 / 30d, router_settings = opencode.main/small/code fallbacks. After: 22 models (+gemini-4-hydrogen, +gemini-4-neon), budget and spend unchanged, **router_settings survived intact — `/key/update` with only `key`+`models` preserves them; no restore needed. Merge-vs-replace question: ANSWERED, it preserves.** Pings: Hydrogen 200, Neon 200, Carbon 403 (exclusion proven, error lists the 22 allowed models), gemini-3.8-flash still 200 (no regression).
- **1b (scout): APPLIED.** 13 → 15 models. Pings: Hydrogen 200, Neon 200. No budget cap on this key (max_budget null).
- **1c (scout-operator): APPLIED.** 9 → 11 models. Pings: Hydrogen 200, Neon 200.
- **1d (operator): APPLIED.** `["operator.chat"]` → `["operator.chat", "gemini-4-hydrogen"]`. Ping: Hydrogen 200.
- **2a–2e minted, all verified:** browser_automation (Hydrogen 200, Neon 200), uncle_ho (Neon 200, Hydrogen 200), hoankiem (Hydrogen 200, Neon 200), printer (Hydrogen 200), mcdvoice (Hydrogen 200). Files 0600 in `litellm_keys/`. Mint-path canary (browser_automation `/key/info`): models exactly as drafted, `router_settings.num_retries: 0` and scoped fallbacks landed, metadata correct, spend 0.0. New keys have no budget cap (max_budget null) — same as the other svc keys; only the opencode key carries the $50/30d cap.
- **Not applied:** 1e telegram (optional, deferred); §3 code change (own go); no LiteLLM restart, no Faifo service restart.
- **What this changes in practice today:** nothing yet in captain behavior — captains still fall back to the opencode key (which now allows Hydrogen/Neon, so a captain *could* reach them if its cascade asked), and no captain code looks up its per-domain key yet. The keys are ready; §3 is what wires them in.

## 0. Current allowlists (verified live, the before-record)

| Key file | Used by (verified) | Current allowed models | Gemini 4? |
|---|---|---|---|
| `litellm_opencode.key` (`opencode-desktop`) | Felix/opencode; **also the fallback key for every captain** — `faifo-felix-edge` sets no `LITELLM_API_KEY_FILE`, and `captain.py` `_live_llm_consult` falls back to this key | `opencode.main`, `opencode.code`, `opencode.small`, `free-fast`, `free-big`, `fast`, `gemini-fast`, `gemini-3.6-flash`, `gemini-3.8-flash`, `gemini-flash-paid`, `gemini-pro`, `gemini-search`, `deepseek`, `reasoning`, `groq-speed`, `groq-reasoning`, `scout-judge`, `vision`, `casabot-fast` (20) | **No — 403** |
| `svc-scout.key` | Scout domain (captain consults) | `scout.judge`, `scout.digest`, `scout.chat`, `scout.captain`, `scout.hacker`, `scout-judge`, `gemini-3.6-flash`, `deepseek`, `gemini-fast`, `fast`, `free-fast`, `free-big`, `groq-speed` (13) | **No — 403** |
| `svc-scout-operator.key` | **`faifo-operator-edge.service`** — its unit sets `LITELLM_API_KEY_FILE=.../svc-scout-operator.key` (the only faifo unit with a key env) | `opencode.main`, `opencode.small`, `opencode.code`, `free-fast`, `gemini-fast`, `deepseek`, `groq-speed`, `free-big`, `reasoning` (9) | **No — 403** |
| `svc-operator.key` | Operator domain (not wired to a unit env today) | `operator.chat` (1) | **No — 403** |
| `svc-telegram.key` | Telegram bot | `telegram.chat`, `telegram.title`, `free-fast`, `free-big`, `gemini-fast`, `deepseek`, `groq-speed` (7) | **No — 403** |
| `svc-mailbox.key` | Mailbox service | `mailbox.chat`, `free-fast`, `free-big`, `gemini-fast`, `deepseek` (5) | **No — 403** |
| `svc-anythingllm.key` | AnythingLLM app | `anythingllm.chat`, `anythingllm.embed`, `free-big`, `gemini-fast`, `deepseek` (5) | **No — 403** |
| `svc-bancada.key` | Bancada domain; **also `DEVELOPER_KEY_FILE` in `services/developer/captain.py` L44 points here** | Unrestricted — HTTP 200 on Hydrogen, Neon, *and* Carbon | **Yes** |
| `svc-developer.key` | Developer domain (file exists; the captain code currently does *not* use it — see §3) | HTTP 200 on Hydrogen, Neon, *and* Carbon | **Yes** |

Findings that shape this draft:
- **Two keys already work and need no change:** `svc-bancada` and `svc-developer` both return 200 on all three Gemini 4 models.
- **The sharing to fix:** `DEVELOPER_KEY_FILE` points at `svc-bancada.key`, so the developer captain today runs on the bancada key, not its own. Since `svc-developer.key` already allows all three Gemini 4 models, the fix is a one-line repoint (§3), not a key mint.
- **The key that matters most right now is the opencode key.** Every captain falls back to it today. Updating its allowlist alone unblocks the captains *as they currently run* (on the shared fallback key) — before any per-captain wiring exists. That is why it is step 1, not step 5.
- **`svc-operator.key` allows only `operator.chat`.** The operator edge does not use it (it uses `svc-scout-operator.key`). Both need attention, for different reasons (§1).

## 1. Updates to existing keys (exact)

Mechanism for all of §1: `POST http://127.0.0.1:4000/key/update`, authenticated with the LiteLLM master key. The master key is sourced at runtime on the VPS (`docker exec litellm printenv LITELLM_MASTER_KEY`, piped, never printed, never written to a file, never pasted into chat). Request bodies below are exact, except `key` is the key's *value* read from its file at apply time, never written into this draft. Each update is verified after with the same 403-probe / ping used for the before-record, plus `/key/info` (master auth) to confirm `router_settings` survived intact — see the merge-vs-replace caution in §4.

**1a. `litellm_opencode.key` — CANARY, do first.**
- From: the 20 models in §0.
- To: the same 20 **plus `gemini-4-hydrogen`, `gemini-4-neon`**.
- Explicitly **not** adding `gemini-4-carbon`: Carbon stays agy-only for Felix's hardest calls (his standing rule). The opencode key also carries a $50/30d budget cap (per the Nov 23 spec — verify the cap value via `/key/info` at apply time); Carbon at $4/$20 from Dec 1 would eat it fast.
- Body (models list is the full new list — LiteLLM `/key/update` takes the complete list, not a delta):
```json
{
  "key": "<value of litellm_opencode.key, read at apply time>",
  "models": ["opencode.main", "opencode.code", "opencode.small", "free-fast", "free-big", "fast", "gemini-fast", "gemini-3.6-flash", "gemini-3.8-flash", "gemini-flash-paid", "gemini-pro", "gemini-search", "deepseek", "reasoning", "groq-speed", "groq-reasoning", "scout-judge", "vision", "casabot-fast", "gemini-4-hydrogen", "gemini-4-neon"]
}
```
- Verify: ping `gemini-4-hydrogen` and `gemini-4-neon` with this key → 200; ping `gemini-4-carbon` → still 403 (proves Carbon was *not* added).

**1b. `svc-scout.key` — Scout captain.**
- From: the 13 models in §0.
- To: the same 13 **plus `gemini-4-hydrogen`, `gemini-4-neon`**. No Carbon (judge stays on `deepseek-reasoner`, already allowed via `scout.judge`).
- Same body shape as 1a, with this key's full list + the two additions.

**1c. `svc-scout-operator.key` — the key `faifo-operator-edge` actually uses.**
- From: the 9 models in §0.
- To: the same 9 **plus `gemini-4-hydrogen`, `gemini-4-neon`**.
- Same body shape as 1a.

**1d. `svc-operator.key` — operator domain.**
- From: `["operator.chat"]`.
- To: `["operator.chat", "gemini-4-hydrogen"]`.
- Note: this does *not* change the `operator.chat` alias target (still `gemini-3.8-flash` in config). It only permits direct Hydrogen calls. Repointing the alias is a separate, later decision — not in this draft.

**1e. `svc-telegram.key` — OPTIONAL, can defer.**
- From: the 7 models in §0.
- To: the same 7 **plus `gemini-4-hydrogen`**.
- Rationale: Telegram chat quality improves; nothing breaks if deferred. If Gustavo wants the smallest possible Phase 1, skip 1e.

**No change (explicitly out of scope):**
- `svc-mailbox.key`, `svc-anythingllm.key` — no captain or LLM-reasoning need; their aliases are unchanged.
- `svc-bancada.key`, `svc-developer.key` — already allow all three Gemini 4 models.

## 2. New keys to mint (exact)

Mechanism: `POST http://127.0.0.1:4000/key/generate`, master-key auth as in §1. Files written to `/home/aylons/knowledge/litellm_keys/<name>.key`, mode `0600`, owner `aylons:aylons`. Each body below is the full generate request. `num_retries: 0` on every new key (per the Nov 23 spec — one bounded upstream attempt per client request, no silent 4x amplification). Scoped `fallbacks` point only at models in that same key's list.

**2a. `svc-browser_automation.key` — Ada Lovelace (canary captain for Phase 1 wiring).**
```json
{
  "key_alias": "svc-browser_automation",
  "models": ["gemini-4-hydrogen", "gemini-4-neon", "deepseek", "groq-speed", "gemini-flash-paid", "gemini-3.8-flash", "gemini-3.6-flash", "gemini-fast", "free-fast"],
  "metadata": {"service": "browser_automation", "owner": "faifo", "managed_by": "gemini-4-phase-1"},
  "router_settings": {"num_retries": 0, "fallbacks": [{"gemini-4-hydrogen": ["gemini-4-neon", "deepseek"]}, {"gemini-4-neon": ["gemini-4-hydrogen", "deepseek"]}]}
}
```

**2b. `svc-uncle_ho.key` — governance.**
```json
{
  "key_alias": "svc-uncle_ho",
  "models": ["gemini-4-neon", "gemini-4-hydrogen", "deepseek-reasoner", "deepseek", "groq-speed"],
  "metadata": {"service": "uncle_ho", "owner": "faifo", "managed_by": "gemini-4-phase-1"},
  "router_settings": {"num_retries": 0, "fallbacks": [{"gemini-4-neon": ["gemini-4-hydrogen", "deepseek-reasoner"]}, {"gemini-4-hydrogen": ["gemini-4-neon", "deepseek"]}]}
}
```
No Carbon (D4 — Carbon ceiling — is still open; Carbon can be added later with one `/key/update`).

**2c. `svc-hoankiem.key` — memory vault.**
```json
{
  "key_alias": "svc-hoankiem",
  "models": ["gemini-4-hydrogen", "gemini-4-neon", "deepseek", "groq-speed", "gemini-3.6-flash"],
  "metadata": {"service": "hoankiem", "owner": "faifo", "managed_by": "gemini-4-phase-1"},
  "router_settings": {"num_retries": 0, "fallbacks": [{"gemini-4-hydrogen": ["gemini-4-neon", "deepseek"]}, {"gemini-4-neon": ["gemini-4-hydrogen", "deepseek"]}]}
}
```

**2d. `svc-printer.key` — printer domain (minimal).**
```json
{
  "key_alias": "svc-printer",
  "models": ["gemini-4-hydrogen", "deepseek", "gemini-fast"],
  "metadata": {"service": "printer", "owner": "faifo", "managed_by": "gemini-4-phase-1"},
  "router_settings": {"num_retries": 0, "fallbacks": [{"gemini-4-hydrogen": ["deepseek"]}]}
}
```

**2e. `svc-mcdvoice.key` — mcdvoice domain (minimal).**
```json
{
  "key_alias": "svc-mcdvoice",
  "models": ["gemini-4-hydrogen", "gemini-fast", "free-fast"],
  "metadata": {"service": "mcdvoice", "owner": "faifo", "managed_by": "gemini-4-phase-1"},
  "router_settings": {"num_retries": 0, "fallbacks": [{"gemini-4-hydrogen": ["gemini-fast"]}]}
}
```

**Not minted here:** `svc-argon.key` (Argon worker uses Gemini Web via CDP, not LiteLLM — no key needed); `svc-llm.key` (the new LLM/AI-infra domain — only if D3 picks option (b) or (c); its allowlist would be all Gemini 4 + DeepSeek + Groq, decided with D3).

## 3. Code change that makes the keys matter (Shape A — separate go, not a key call)

Minting per-domain keys changes nothing by itself: today `_live_llm_consult` only checks env vars, then falls back to the opencode key, and does not honor any per-domain key file. The code change (its own go, with offline tests green first):
- `_live_llm_consult` resolves its key as: `LITELLM_API_KEY` env → `LITELLM_API_KEY_FILE` env → `/home/aylons/knowledge/litellm_keys/svc-<domain>.key` → (loud, logged fallback only) the opencode key.
- Keys are cached in an in-memory map at startup and passed explicitly per request (`api_key` per call) — never via a shared env var or shared client default. (Neon's correction: a file lookup in one shared process is accounting, not isolation, unless the key is bound per request.)
- `DeveloperCaptain`: honor `DEVELOPER_KEY_FILE`, and repoint it from `svc-bancada.key` to `svc-developer.key` (which already allows all three Gemini 4 models). This ends the developer-runs-on-bancada's-key sharing in the same change.
- No systemd change is needed for Shape A (key files on disk); `faifo-felix-edge` keeps no key env. The opencode-key fallback stays, loudly logged, until Gustavo says to remove it.

## 4. Cautions and open points (verify at apply time, don't assume)

- **`/key/update` merge-vs-replace for `router_settings` is unverified.** The Nov 23 incident showed a key's `router_settings.fallbacks` *overriding* global fallbacks, so the field is powerful. Before updating the first key (opencode, the canary), read its current `router_settings` via `/key/info` (master auth) and record them; after the update, re-read and confirm they survived. If `/key/update` replaces them, re-apply the recorded values in a follow-up call. Do not proceed to the other keys until the canary proves the semantics.
- **The opencode key's existing fallbacks do not cover the new models.** Its `fallbacks` cover only `opencode.main` / `opencode.small` / `opencode.code`. After adding Hydrogen/Neon to its models, a failed Hydrogen call under this key has no server-side fallback — the client-side captain cascade handles failover. If Gustavo wants server-side fallback for the new models under this key, add `{"gemini-4-hydrogen": ["gemini-4-neon", "deepseek"], "gemini-4-neon": ["gemini-4-hydrogen", "deepseek"]}` to its `router_settings.fallbacks` in the same update — but only after the merge-vs-replace check above.
- **Spend:** adding models to an allowlist costs nothing by itself; spend happens on use. Neon is paid-only ($3/$15). Watch the first week per key in LiteLLM spend logs (acceptance A7 in the parent plan). The opencode key's $50/30d cap is the guard for Felix's interactive use — verify its current value at apply time.
- **Order of operations:** 1a (opencode, canary) → verify → 1b–1d → verify → mint 2a (Ada) → verify → mint 2b–2e → verify → code change (§3, own go) → Ada as the canary captain → remaining captains one at a time. Never batch all keys in one untested run.

## 5. Acceptance (per key, live)

- After each update/mint: ping `gemini-4-hydrogen` with that key → 200; ping `gemini-4-neon` where the key should allow it → 200; ping `gemini-4-carbon` where it should *not* allow it → 403 (proves the exclusion is real, not a typo).
- After §3: a real `browser_automation.consult` (Ada) answered by Hydrogen/Neon; then the A3 isolation test from the parent plan — revoke/disable one captain's key in a test, other captains still succeed, and a *concurrent* consults check proving keys do not bleed across captains in the shared process.
- Rollback per key: one `/key/update` restoring the §0 list (recorded above — this draft is the before-record), or `/key/delete` for a minted key, plus removing its file. No config-file change is involved in Phase 1, so no LiteLLM restart is needed for key changes.
