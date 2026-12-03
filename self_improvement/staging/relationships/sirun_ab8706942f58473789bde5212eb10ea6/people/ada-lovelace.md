---
display_name: Ada Lovelace
first_name: Ada
last_name: Lovelace
summary: Captain of Gustavo's Faifo browser_automation domain; on Nov 10 the amazon_account_history registration consult returned degraded and did not register — acceptance A1–A10 still un-run.
---

# Ada Lovelace

## Facts
- Captain of Faifo's browser_automation domain — created as its own on 2026-10-30 (memory/2026-10-30.md#L613), verified via /v2/axi/discover and a consult naming her (memory/2026-11-05.md#L749).
- Not the household cat of the same name (~16, black; see Family). Speech-to-text renders her name as "add a level" / "the level" (memory/2026-11-05.md#L749).
- On 2026-11-02 her domain was reported DEPLOYED_AND_READY with 9 procedures and 3 Tailnet exits; flagged unverified (memory/2026-11-02.md#L848).
- She sits on the shared captain framework also serving bancada and Scout; Argon shares none of it, which is why Argon's consults kept returning real content while hers degraded (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- Last spoke: 2026-11-10, about the amazon_account_history registration consult, which returned degraded and did not register the procedure (message:assistant-msg-64a36e1a-6040-a899-ba72-3b19997f8d36).

## History
- 2026-11-05: Felix dispatched the Navigator-hang / Firefox-clone findings to her (req_4a5698c5d078); reply was deterministic triage only.
- 2026-11-07: Gustavo directed that the callable Chicago Tool Library build should be Ada's, tested against the live site (memory/2026-11-07.md#L296).
- 2026-11-08: Gustavo proposed direct Amazon access for Felix via Ada as a standing RPC tool (memory/2026-11-08.md#L110) and issued a standing order to script-automate all his browser work with her (message:76d01426-493d-4432-ae7e-a0c61eb7270b); the package and CTL spec were sent that day.
- 2026-11-08: Her runner accepted the Amazon spec, but the consult envelope re-gated it (req_55096087f607); the CTL gate (req_32ac20a8c354) likewise minted a new gate (req_b647c3bf8b6b). Gustavo: "Park both the CTL and Amazon builds until the gate loop is fixed" (message:18b9a145-439a-49ed-8e98-170251f88210).
- 2026-11-09: Her Telegram bot was created (message:assistant-msg-a5b1de22-52a7-4620-be30-c2054c4aeaac). After Gustavo said to move on, Felix set the defaults (Gate 1 stays, worker relay its own systemd unit, CTL gate after the fix) and Flash started on branch fix/captain-gate-loop (message:assistant-msg-c0cb9da4-8dc3-4cb3-9ece-e656f5e930a3).
- 2026-11-09: Gustavo's acceptance bar: "Make sure that Ada answer and act on your requests. And every captain" (message:d88032b8-2804-4152-ad95-e4dc1b60be35).
- 2026-11-09: Felix asked Ada for Gemini history access for the September ATX chats (req_dc0c8bd01c50). Reply: no Gemini connector exists; she proposed an OAuth2/API fetcher, gated at req_9d8a49c652ce, not dispatched. Gustavo ordered a pushback re-spec around the signed-in felix-browser profile (req_0b93cd1bb28b). The 14:35 reply failed — recycled Amazon template, fresh gate (req_cfde8bd362e3); third documented template overwrite. Re-spec outstanding (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).
- 2026-11-09: Gustavo ordered developer agents to fix the consult problem "systematically, for all captains", Argon on architecture after Felix's spec (message:42ed9cca-e4ee-4ea9-a587-0b281b739fed). Flash's assessment: one shared layer serves Ada, bancada and Scout (Uncle Ho partially), Argon none; hardcoded branches run before the LLM answer; every gate expired, never claimed or polled (TTL bug: 30 minutes, not 24 hours) (message:assistant-msg-b428f5fc-81aa-4521-81f9-b641cf84edd1).
- 2026-11-09: Argon's review added three causes bearing on her consults — prompt contamination, the cascade trap (8k TPM vs ~11k-token prompts guaranteeing 429s misread as offline), and envelope drift — and recommended an OOB system_override channel, the mechanism Gustavo ruled on: template branches may fire only out-of-band, never on request content (memory/2026-11-09.md#L850). Gustavo also directed using Argon to improve the other captains, and said he has to discuss the whole Faifo protocol and architecture (message:assistant-msg-08938510-c480-4470-9ec3-30a7adba5360).
- 2026-11-10: Felix handed Ada the built, live-tested amazon_account_history tool via the bridge (req_63d14874c0c2), asking her to register it as browser_automation.amazon_account_history and confirm the shape back; her substantive reply was the acceptance point (message:assistant-msg-b8663ff0-6df5-4f6a-ac4a-501e2aead694).
- 2026-11-10: The first live consult since the fix returned degraded — degraded_mode=true, DEGRADED_LLM_UNAVAILABLE; the fallback misread the build spec as a defect report and delivered no registration. The procedure is not registered, Felix did not re-submit it, and acceptance A1–A10 stays un-run (message:assistant-msg-64a36e1a-6040-a899-ba72-3b19997f8d36).

## The relationship
- The user has named no personal relationship with Ada, so none is stated.
- What the interaction shows: Gustavo directs build work to her through Felix over the Faifo bridge; he is the operator dispatch authority, and Felix supplies specs and verifies acceptance. On 2026-11-08 Gustavo directed that Ada be improved until fully functional (message:320089ad-09da-4517-9cc6-d36d555a20ea); on 2026-11-09 he moved past that stop point (message:50564220-236c-4bdd-89b6-a32a2cac18d7).
- Her consult envelope is unreliable — triage, template bleed, and re-gating have replaced substantive answers — so replies attributed to her need checking against the bridge record (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).

## In common
- The Faifo browser-automation program: the felix-browser profile on bruno-vps, the bridge consults, and Felix's browser job queue (Amazon, store lookup, ComEd, Chicago Tool Library, Temu).

## Open threads
- [ ] Amazon lookup build (browser_automation.amazon_lookup): PARKED 2026-11-08 until the gate loop is fixed (message:assistant-msg-88f86349-527e-4a24-bfcc-dbfbf45c3377).
- [ ] Chicago Tool Library ctl.* build: PARKED 2026-11-08 on the same gate loop; acceptance remains ctl.loans returning Gustavo's real current loans (message:assistant-msg-e7776a6b-a923-4962-ac1c-f382af6a3fa9).
- [ ] Gate-loop fix and answer-and-act acceptance: Argon's spec is finished and his Nov 9 review recommendations are with the coordinator; a branch audit is required before implementation. Felix re-runs the three failed cases plus a cross-captain spot check before either parked build un-parks; only Gustavo un-parks them (message:assistant-msg-3d5938c3-c219-4a2b-a978-618fd7d3cf14).
- [ ] amazon_account_history registration: handed to Ada on 2026-11-10 (req_63d14874c0c2); the first live consult returned DEGRADED_LLM_UNAVAILABLE and did not register it, Felix did not re-submit, and acceptance A1–A10 remains un-run (message:assistant-msg-64a36e1a-6040-a899-ba72-3b19997f8d36).
- [ ] Faifo protocol and architecture discussion: Gustavo said on 2026-11-09 he has to discuss the whole protocol and architecture — "this is not what I was expecting" (message:faca79a6-3f5e-466a-8078-8d567455e60a).
- [ ] Gustavo's one-time Amazon login in the felix-browser VPS profile is still his pending step; the guest-mode build was explicitly not gated on it (MEMORY.md, Amazon-access RPC entry, 2026-11-08).
- [x] Telegram bot for Ada (username faifo_ada_bot): created 2026-11-09; wiring its token into the VPS comes after the per-captain bot module exists (message:assistant-msg-a5b1de22-52a7-4620-be30-c2054c4aeaac).
- [ ] Navigator / Firefox-clone findings (req_4a5698c5d078, 2026-11-05): last supported state is deterministic triage only (memory/2026-11-06.md#L24).
- [ ] Gemini history re-spec: OUTSTANDING as of 2026-11-09 14:35 — both gates (req_9d8a49c652ce, req_cfde8bd362e3) not dispatched; Felix is not to re-submit via consult (message:assistant-msg-8a685185-19a7-4e00-501c-f4d15213c1ec).

## Strengthening
