---
display_name: "Ada Lovelace"
first_name: "Ada"
last_name: "Lovelace"
summary: "Captain of Gustavo's Faifo browser_automation domain; on Nov 11 Gustavo dispatched her AliExpress search and Papa Johns ordering builds, both pending Felix's live acceptance."
---

# Ada Lovelace

## Facts
- Captain of the browser_automation domain in Faifo — a domain Gustavo created as its own on 2026-10-30 (memory/2026-10-30.md#L613), verified via /v2/axi/discover and a consult naming her (memory/2026-11-05.md#L749).
- Not the household cat of the same name (~16, black; see Family). Speech-to-text renders her name as "add a level" / "the level" (memory/2026-11-05.md#L749).
- On 2026-11-02 her domain was reported DEPLOYED_AND_READY with 9 procedures and 3 Tailnet exits; flagged unverified (memory/2026-11-02.md#L848).
- She sits on the shared captain framework (captain.py plus the LiteLLM fallback cascade) that also serves bancada and Scout; Argon shares none of it, which is why Argon's consults kept returning real content while hers degraded (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- Last spoke: 2026-11-11, about the AliExpress search build dispatch (her on-topic feasibility answer arrived 2026-11-10 23:59) and the Papa Johns ordering build dispatch.

## History
- 2026-11-05: Felix dispatched the Navigator-hang / Firefox-clone findings to her (req_4a5698c5d078); reply was deterministic triage only (see Open threads).
- 2026-11-07: Gustavo directed that the callable Chicago Tool Library build should be Ada's, tested against the live site (memory/2026-11-07.md#L296).
- 2026-11-08: Gustavo proposed direct Amazon access via Ada as a standing RPC tool (memory/2026-11-08.md#L110) and ordered all his browser work script-automated with her (message:76d01426-493d-4432-ae7e-a0c61eb7270b). Her runner accepted the Amazon spec, but the consult envelope re-gated it (req_55096087f607), as with CTL (req_b647c3bf8b6b). Gustavo: "Park both the CTL and Amazon builds until the gate loop is fixed" (message:18b9a145-439a-49ed-8e98-170251f88210). Flash found a hardcoded mock Amazon fallback and a ComEd template rule overwriting the real CTL answer (message:assistant-msg-069494dd-bf93-4fc3-948b-3d8db709863e).
- 2026-11-09: Her Telegram bot was created (message:assistant-msg-a5b1de22-52a7-4620-be30-c2054c4aeaac); Felix set the gate-loop defaults and Flash started branch fix/captain-gate-loop (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3). Gustavo's acceptance bar: "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35).
- 2026-11-09: Gemini history ask (req_dc0c8bd01c50): no connector exists; the re-spec around the signed-in felix-browser profile failed — recycled Amazon template, fresh gate (req_cfde8bd362e3), third documented template overwrite; re-spec outstanding (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).
- 2026-11-09: Gustavo ordered a systematic fix for all captains, Argon on architecture (message:42ed9cca-e4ee-4ea9-a587-0b281b739fed). Flash: one shared layer serves Ada, bancada and Scout (Uncle Ho partially), Argon none; hardcoded branches run before the LLM answer; gates expired unclaimed (TTL bug: 30 min, not 24 h) (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1). Argon added prompt contamination, the cascade trap, and envelope drift, converging on the OOB system_override mechanism Gustavo ruled on — template branches fire only out-of-band (memory/2026-11-09.md#L850). Gustavo directed using Argon to improve the other captains, required a branch audit, and said he has to discuss the whole Faifo protocol and architecture (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- 2026-11-10: Gustavo un-parked the Amazon route for live testing, and Felix dispatched the amazon_lookup build via captain_dispatch req_aa3aed965551 (kecho-exit amendment superseding vps_direct), QUEUED 2026-11-10 23:53 CST — build outcome pending (MEMORY.md, AMAZON VIA ADA entry).
- 2026-11-10 23:59: Ada's answer to the aliexpress_search consult arrived on-topic: REQUIRES_HACKER_BUILD, degraded_mode false — Affiliate APIs give no ZIP-level shipping or live variant-SKU mapping, scrapers fail against Akamai, and a real build means Playwright through the kecho residential exit parsing the SKU matrix; gaps: no Temu scan, no license/maintenance evidence (memory/2026-11-11.md, Bridge AXI wake).
- 2026-11-11: Gustavo directed dispatch of the AliExpress search build gate req_0f828e2274e1 (message:a810173e-faa1-4467-871b-ac02555f375d); it completed with a DISPATCH action (dispatch req_f478059cdb19), carrying the two skipped completion conditions — Temu scan and license/maintenance evidence — and the kecho-exit requirement (message:assistant-msg-42c6569e-5311-4dda-95c9-7ecfff2223dd).
- 2026-11-11: Gustavo also directed a Papa Johns ordering capability with Ada, behind a declarative order interface, and dispatched its build gate req_e481725aec57, spawning task req_f28a28c6aa7e — completion and live acceptance pending (memory/2026-11-11.md, Verified extraction 06:05 UTC).

## The relationship
- The user has named no personal relationship with Ada, so none is stated.
- What the interaction shows: Gustavo directs build work to her through Felix over the Faifo bridge; he is the operator dispatch authority, and Felix supplies specs and verifies acceptance before anything counts as built (message:320089ad-09da-4517-9cc6-d36d555a20ea).
- Her consult envelope is unreliable — triage, template bleed, and re-gating have replaced substantive answers — so replies attributed to her need checking against the bridge record (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec). Her 2026-11-10 AliExpress feasibility answer was a documented exception: on-topic and not degraded (memory/2026-11-11.md, Bridge AXI wake).

## In common
- The Faifo browser-automation program: the felix-browser profile on bruno-vps, the bridge consults, and Felix's browser job queue (Amazon, store lookup, ComEd, Chicago Tool Library, Temu).

## Open threads
- [ ] AliExpress search build: DISPATCHED 2026-11-11 by Gustavo (gate req_0f828e2274e1, dispatch req_f478059cdb19), Playwright through the kecho exit, Temu scan and license/maintenance evidence as completion conditions; build outcome and Felix's live acceptance pending (message:assistant-msg-42c6569e-5311-4dda-95c9-7ecfff2223dd).
- [ ] Papa Johns ordering build: gate req_e481725aec57 dispatched 2026-11-11, spawning task req_f28a28c6aa7e; completion and live acceptance (a real prepare-only order) pending (memory/2026-11-11.md, Verified extraction 06:05 UTC).
- [ ] Amazon lookup build: PARKED 2026-11-08; SUPERSEDED in part 2026-11-10 — Gustavo un-parked it for live testing and Felix dispatched the build via req_aa3aed965551, QUEUED 2026-11-10 23:53 CST, outcome pending (MEMORY.md, AMAZON VIA ADA entry).
- [ ] Chicago Tool Library ctl.* build: PARKED 2026-11-08 on the gate loop; acceptance is ctl.loans returning Gustavo's real current loans (message:assistant-msg-e7776a6b-a923-4962-ac1c-f382af6a3fa9).
- [ ] Gate-loop fix and answer-and-act acceptance: Argon's spec is finished and a branch audit is required before implementation; Felix re-runs the three failed cases plus a cross-captain spot check, and only Gustavo un-parks builds (message:assistant-msg-3d5938c3-c219-4a2b-a978-618fd7d3cf14).
- [ ] Faifo protocol and architecture discussion: Gustavo said on 2026-11-09 he has to discuss the whole protocol and architecture — "this is not what I was expecting"; no decision recorded (message:faca79a6-3f5e-466a-8078-8d567455e60a).
- [x] Telegram bot for Ada (username faifo_ada_bot): created 2026-11-09; token wiring follows once the per-captain bot module exists (message:assistant-msg-a5b1de22-52a7-4620-be30-c2054c4aeaac).
- [ ] Navigator / Firefox-clone findings (req_4a5698c5d078, 2026-11-05): last supported state is deterministic triage only (memory/2026-11-06.md#L24). Gustavo's one-time Amazon login in the felix-browser VPS profile is also still pending; the guest-mode build was not gated on it (MEMORY.md, 2026-11-08).
- [ ] Gemini history re-spec: OUTSTANDING as of 2026-11-09 14:35 — gates req_9d8a49c652ce and req_cfde8bd362e3 not dispatched; Felix is not to re-submit via consult (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).

## Strengthening
