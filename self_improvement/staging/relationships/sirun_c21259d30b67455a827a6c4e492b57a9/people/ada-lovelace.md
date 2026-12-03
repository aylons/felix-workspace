---
display_name: "Ada Lovelace"
first_name: "Ada"
last_name: "Lovelace"
summary: "Captain of Gustavo's Faifo browser_automation domain; capability_title stopgap deployed and accepted Nov 10–11, amazon_lookup dispatched via kecho, re-architecture called for."
---

# Ada Lovelace

## Facts
- Captain of the browser_automation domain in Faifo — a domain Gustavo created as its own on 2026-10-30 (memory/2026-10-30.md#L613), verified via /v2/axi/discover and a consult naming her (memory/2026-11-05.md#L749).
- Not the household cat of the same name (~16, black; see Family). Speech-to-text renders her name as "add a level" / "the level" (memory/2026-11-05.md#L749).
- On 2026-11-02 her domain was reported DEPLOYED_AND_READY with 9 procedures and 3 Tailnet exits; flagged unverified (memory/2026-11-02.md#L848).
- She sits on the shared captain framework (captain.py plus the LiteLLM fallback cascade) that also serves bancada and Scout; Argon shares none of it, which is why Argon's consults kept returning real content while hers degraded (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- Last spoke: 2026-11-11, about the Papa Johns gate dispatch, the AliExpress search consult, and the amazon_lookup dispatch.

## History
- 2026-11-05: Felix dispatched the Navigator-hang / Firefox-clone findings to her (req_4a5698c5d078); reply was deterministic triage only.
- 2026-11-07: Gustavo directed that the callable Chicago Tool Library build should be Ada's, tested against the live site (memory/2026-11-07.md#L296).
- 2026-11-08: Gustavo proposed direct Amazon access via Ada as a standing RPC tool (memory/2026-11-08.md#L110) and issued a standing order to script-automate all his browser work with her (message:76d01426-493d-4432-ae7e-a0c61eb7270b); the Amazon and CTL builds were then parked until the gate loop was fixed (message:18b9a145-439a-49ed-8e98-170251f88210).
- 2026-11-09: Her Telegram bot was created (message:assistant-msg-a5b1de22-52a7-4620-be30-c2054c4aeaac). Flash's assessment traced the gate loop to one shared layer serving Ada, bancada and Scout, with hardcoded template branches running before the LLM answer and every gate expiring unclaimed (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1). Argon's review added prompt contamination, the cascade trap, and envelope drift; Gustavo ruled template branches may fire only out-of-band (memory/2026-11-09.md#L850).
- 2026-11-10 23:33: Gustavo un-parked Amazon via Ada for live testing (MEMORY.md): "use it even if it's not working 100%". Testing found amazon_lookup existed nowhere — Ada's own catalog held only comed.fetch_bill and a Disney+ probe — and her consult path crashed instantly on `no such column: capability_title` (message:assistant-msg-7673ba4c-cc40-2e34-7461-5eedaa199ee3).
- 2026-11-10: Root cause assessed — two SQL lines in shared captain.py (843 + 982) treated capability_title, a key inside params_json, as a column. Fix implemented on branch fix/captain-capability-title, commit 2f70e3f (two json_extract lines + regression test), Felix-verified (MEMORY.md).
- 2026-11-10 23:49–23:52: Gustavo approved deploying the stopgap; master fast-forwarded df078b1 → 2f70e3f, sanity suite 17/17, captain units restarted. Felix's live acceptance passed: the exact payload that crashed was re-submitted as req_a48f0e291a96 and COMPLETED, resolving the original Amazon gate as EXPIRED. The amazon_lookup build was then dispatched (req_aa3aed965551) with the kecho residential exit superseding vps_direct (message:assistant-msg-c3888902-bb82-feb8-f6a7-3f6dfe7eef62).
- 2026-11-10/11: Kecho exit test passed — Amazon fetches via kecho (egress 207.181.230.37) returned the real ZL1 page at $29.99 with no captcha, versus a captcha/503 via the VPS exit (message:assistant-msg-e6567fa5-11e9-a12d-a3d7-5c621921b11f).
- 2026-11-11: Papa Johns order-maker consult (req_7073f11255c1) came back clean and on-spec (three procedures under papajohns.order/v1); its gate req_e481725aec57 was dispatched via captain_dispatch, spawning build task req_f28a28c6aa7e, PROCESSING with a "Lease expired, requeued" note Felix is watching (message:assistant-msg-eaddff79-5285-48c3-8259-bda70a42cf4f).
- 2026-11-11: AliExpress search consult completed — Ada surveyed existing tools (official affiliate APIs need credentialing and lack ZIP shipping/variant data; open-source packages unmaintained and blocked) and recommended a custom browser_automation.aliexpress_search over the kecho exit; a build gate was minted and left undispatched pending Gustavo's last consideration (message:assistant-msg-744f6a43-6391-4261-92dc-b83f0d7a1731).
- 2026-11-11: Gustavo decided the captain system must be re-architected — a structural clash between the deterministic classifier and the LLM (message:68cbf3ef-c01a-46d6-a66a-97186abc7cb3); the stopgap deploy proceeds separately (message:def7a0fc-b3c0-4084-a20b-18bf8564628e).

## The relationship
- The user has named no personal relationship with Ada, so none is stated.
- What the interaction shows: Gustavo directs build work to her through Felix over the Faifo bridge; he is the operator dispatch authority, and Felix supplies specs and verifies acceptance before anything counts as built. On 2026-11-08 Gustavo directed that Ada be improved until fully functional (message:320089ad-09da-4517-9cc6-d36d555a20ea).
- Her consult envelope was unreliable — triage, template bleed, and re-gating replaced substantive answers — but the Nov 10–11 stopgap deploy produced the first clean consults and the first dispatched gate cycle; replies still need checking against the bridge record.

## In common
- The Faifo browser-automation program: the felix-browser profile on bruno-home, the bridge consults, and Felix's browser job queue (Amazon, store lookup, ComEd, Chicago Tool Library, Temu).

## Open threads
- [ ] amazon_lookup build: dispatched 2026-11-10 (req_aa3aed965551, kecho exit) — build outcome pending; Felix verifies live against the $29.99 ZL1 ground truth before counting it.
- [ ] Papa Johns order maker build (req_f28a28c6aa7e): in progress; acceptance is the three procedures registered plus a prepare-only live run — no order placement authorized.
- [ ] AliExpress search build gate: minted, awaiting operator dispatch; Gustavo said he has a last consideration first (message:6fc23295-39de-4733-9cac-1228c3cce6ef).
- [ ] Chicago Tool Library ctl.* build: PARKED 2026-11-08 on the gate loop; acceptance remains ctl.loans returning Gustavo's real current loans.
- [ ] Captain-system re-architecture (Gustavo, 2026-11-11): LLM owns understanding; deterministic code owns only validation/persistence on typed records; gates as first-class typed records; dispatch as explicit procedure call. Awaits Gustavo's assessment before anyone builds.
- [ ] Gemini history re-spec: OUTSTANDING as of 2026-11-09 — gates not dispatched; Felix is not to re-submit via consult (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).
- [x] Telegram bot for Ada (faifo_ada_bot): created 2026-11-09; token wiring follows the per-captain bot module.

## Strengthening
