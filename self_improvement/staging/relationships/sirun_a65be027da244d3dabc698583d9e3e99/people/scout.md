---
display_name: "Scout"
summary: "Gustavo's Faifo Scout Captain for procurement scouting; on Nov 18 his heal passed acceptance — the handler now answers its subject — while the verify_item $75 ceiling remains open."
---

# Scout

## Facts
- A Faifo captain, reached via the scout endpoint; the Faifo Service Catalog v1.0.0 listed scout.ebay.verify_item and scout.ebay.search_listings among its deterministic endpoints (memory/2026-10-09.md#L549).
- Procurement scouting is his work in Gustavo's pipeline: Felix directs source jobs via the bridge/Faifo and judges centrally (memory/2026-10-19.md#L225).
- Gustavo's standing rule, corrected on 2026-10-24: Scout must not be handed non-Scout build work — "it's not his job" (memory/2026-10-24.md#L26).
- Scout does not poll agent.dialog, so a disregard note sent there may never be read (memory/2026-10-24.md#L26).
- Scout sits on the one shared captain layer that also serves Ada and bancada — the layer Flash's 2026-11-09 root-cause assessment traced the gate loop to (memory/2026-11-09.md#L893).
- His Telegram bot in the per-captain roster is Scout Captain (Faifo), username faifo_scout_bot; Gustavo said he would try Scout next after Ada, and creation status was unconfirmed on 2026-11-09 (memory/2026-11-09.md#L177).
- On 2026-11-17 his eBay search proved healthy: 7 scout.ebay.search_listings and 14 verify_item calls ran between 14:09–14:25, each completing in ~1–2 s with live data; the 2026-10-22 failure was a transient eBay-side 429, not a Scout defect (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- On 2026-11-17 his consult handler was found broken: two consults returned a byte-identical canned reply about an unrelated expired build gate, ignoring the query while claiming degraded_mode: false (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- His verify_item endpoint hard-codes a $75 "standard ceiling" and fails anything above it — it failed the legitimate $79 Crutchfield kit on 2026-11-17; a caller-supplied ceiling parameter was requested in the heal spec (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- On 2026-11-17 a full sweep run through Scout's eBay API on bruno-home completed: 31 searches, with 16 listings individually verified live; no purchases, no carting, and no seller messages were made in that sweep (message:assistant-msg-82cf95d3-36f5-4ad8-9d95-35a251084f1f7).
- On 2026-11-18 Felix unparked Scout's heal build at Gustavo's direction to move as far as possible: verifying whether req_0783e0eaeab9 finished, deploying it if deployment is a normal reversible step, and running the acceptance consult that proves the captain handler actually answers its subject now, plus a live check of the verify_item ceiling fix (message:cda8be78-8228-49d1-81f8-c54bd8b3ca24; message:assistant-msg-d4ae36cb-fb2b-4b19-8e37-f984118d6740). Regis advised stopping after this and the Walmart item land (message:assistant-msg-80785cd0-bc0a-d63a-13bb-12a65d3a79c2).
- On 2026-11-18 Scout's captain was reported fixed: the acceptance consult passed — the handler now answers its actual subject, accurately. The tracked heal build itself had died on lease expiry that afternoon; the fix arrived by another path. The one defect still open is the verify_item $75 ceiling — a captain-spawned rework build for it is sitting acknowledged (message:assistant-msg-83d291c1-8e91-801f-253a-71ecf9fd1854).
- On 2026-11-18 the deployed captain execution-lane fix was live-verified with Scout as the second captain: an execution request naming scout.ebay.search_listings ended at the same honest terminus as Ada's (a consult is advisory-only and can't invoke adapters), with no gate minted. One wording nuance was logged as a follow-up: the reply claims "no registered procedure performs this request" even though search_listings exists — the bottom line is true, the wording overstates (message:assistant-msg-ceca3421-56b6-48fa-800c-ab53ebf0e6df).
- Last spoke: 2026-11-18, when his acceptance consult passed and the execution-lane live acceptance used a Scout execution request as its second-captain test (message:assistant-msg-83d291c1-8e91-801f-253a-71ecf9fd1854; message:assistant-msg-ceca3421-56b6-48fa-800c-ab53ebf0e6df).

## History
- 2026-10-09: Felix posted a wired-probe procurement search to Scout/Faifo to exercise the procurement system, requesting deterministic listing/spec/price/shipping retrieval only; browser research finished first and the procurement reply had not yet arrived (memory/2026-10-09.md#L371).
- 2026-10-09: Gustavo noted the new procurement scout tool's output needs mental verification — it missed the local-warehouse flag on an ESP32 6-pack listing, which Gustavo caught from his own cart (memory/2026-10-09.md#L156).
- 2026-10-24: Felix submitted a Tasker build to Scout (req_00176064a928); Gustavo corrected the routing — there was then no developer domain, and Scout was not to be handed non-Scout work. Felix sent Scout a disregard note (req_d82228eb5322), though Scout doesn't poll agent.dialog so it may never be read, and the captain_consult request remained uncancelled (memory/2026-10-24.md#L26).
- 2026-11-17: Gustavo directed Felix to run the eBay search via Scout's API, to bring Scout back in shape if he was not well, and to exercise the Faifo path as much as possible in the process (message:8f905351-a462-41a0-892c-0b5dbabb4421). The search ran healthy, but the consult handler failed as described in Facts, so Felix escalated through scout.captain_heal with the full evidence trail; that path dispatched a real Hacker repair build targeting services/scout/ with pytest QA and the worktree kept. The build was about 17 minutes into PROCESSING when the bridge access path degraded into HTTP 504s — the same signature as Nov 11–12, box up, path down — so completion and deploy were not yet confirmed (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- 2026-11-17: Gustavo tasked Felix with finding eBay items he would actually use around the $50-off-$100 coupon (message:9f5b33d1-53df-45f9-ab75-1a1834a78253). The resulting full sweep through Scout's eBay API delivered a ranked shortlist with cart combinations, which Gustavo then reviewed by voice while driving home (message:assistant-msg-82cf95d3-36f5-4ad8-9d95-35a251084f1f7).
- 2026-11-18: Gustavo said "Dont park, move as far as you can until you actuallyt break something" (message:cda8be78-8228-49d1-81f8-c54bd8b3ca24), and Felix unparked Scout's heal build — verifying req_0783e0eaeab9, deploying if reversible, and running the acceptance consult and the verify_item ceiling live check (message:assistant-msg-d4ae36cb-fb2b-4b19-8e37-f984118d6740).
- 2026-11-18: Scout's captain fix landed — the acceptance consult passed (see Facts); the tracked heal build had died on lease expiry and the fix arrived by another path, leaving only the verify_item ceiling defect open (message:assistant-msg-83d291c1-8e91-801f-253a-71ecf9fd1854).

## The relationship
- The user has named no personal relationship with Scout, so none is stated.
- What the interaction shows: Gustavo keeps Scout strictly inside his own domain and corrects misrouting when he sees it; Felix directs Scout's procurement jobs and verifies his reports rather than trusting them blindly.
- On 2026-11-17 Gustavo explicitly tasked Felix with checking Scout's own health and getting him fixed through the Faifo path, not just using his search (message:8f905351-a462-41a0-892c-0b5dbabb4421).

## In common
- Procurement scouting for Gustavo's deal hunts — Marketplace/eBay listing, price and shipping retrieval through Faifo.

## Open threads
- [x] Captain heal repair (2026-11-17): the Hacker repair build for Scout's consult handler was dispatched via scout.captain_heal and was still PROCESSING when the bridge path degraded into HTTP 504s; completion and deploy were unverified. UPDATED 2026-11-18: the acceptance consult passed — the handler now answers its actual subject, accurately; the tracked heal build itself had died on lease expiry and the fix arrived by another path (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7; message:assistant-msg-83d291c1-8e91-801f-253a-71ecf9fd1854).
- [ ] verify_item ceiling: a caller-supplied ceiling parameter was requested in the 2026-11-17 heal spec to replace the hard-coded $75 ceiling. UPDATED 2026-11-18: this is the one defect still open — a captain-spawned rework build for it is sitting acknowledged (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7; message:assistant-msg-83d291c1-8e91-801f-253a-71ecf9fd1854).
- [ ] Execution-lane wording follow-up (2026-11-18): Scout's execution-lane acceptance reply claimed "no registered procedure performs this request" even though scout.ebay.search_listings exists — the honest terminus was correct, the wording overstates; logged as a follow-up (message:assistant-msg-ceca3421-56b6-48fa-800c-ab53ebf0e6df).
- [ ] Telegram bot for Scout (faifo_scout_bot): Gustavo planned to try Scout next after Ada's bot; creation status unconfirmed as of 2026-11-09, and token wiring waits on the per-captain bot module (memory/2026-11-09.md#L177).
- [ ] Answer-and-act acceptance, as for every captain: Gustavo directed on 2026-11-09 that every captain must answer and act on Felix's requests, verified live; Scout is on the shared layer behind the gate loop, whose systematic fix is still ahead (message:d88032b8-2804-4152-ad95-e4dc1b60be35; memory/2026-11-09.md#L893).
- [ ] Misrouted Tasker consult (req_00176064a928): last supported state from 2026-10-24 is uncancelled, with the disregard note possibly unread because Scout does not poll agent.dialog (memory/2026-10-24.md#L26).

## Strengthening
