---
display_name: "Scout"
summary: "Gustavo's Faifo Scout Captain for procurement scouting; Nov 17 Felix now runs the eBay API himself every 4 hours, bypassing Scout's broken consult layer until Scout is fixed."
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
- Workaround set 2026-11-17 evening: Gustavo directed Felix to use the eBay API himself for regular searches until Scout's problems are fixed — "your rounds, your search, regular searches should also include using the API, yourself for now, until we fix all the problems with Scout" (message:2a5877ae-ded1-4389-90d8-76d01a81c32c). Felix set it up to call the eBay search API himself through the bridge dispatch — the same search_listings calls, not Scout's broken consult layer — every 4 hours, covering the full standing set, diffing each run and staying silent unless new listings under the caps appear, until Scout's captain is properly fixed (message:assistant-msg-5e88494a-9213-4ffe-96f8-c8659970e110).
- Last spoke: 2026-11-17, when Felix ran the eBay search through Scout and escalated the broken consult handler via scout.captain_heal, ran the full eBay sweep through Scout's API, and later that evening was directed to bypass Scout's consult layer and run the API himself (message:8f905351-a462-41a0-892c-0b5dbabb4421; message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7; message:assistant-msg-82cf95d3-36f5-4ad8-9d95-35a251084f1f7; message:assistant-msg-5e88494a-9213-4ffe-96f8-c8659970e110).

## History
- 2026-10-09: Felix posted a wired-probe procurement search to Scout/Faifo to exercise the procurement system, requesting deterministic listing/spec/price/shipping retrieval only; browser research finished first and the procurement reply had not yet arrived (memory/2026-10-09.md#L371).
- 2026-10-09: Gustavo noted the new procurement scout tool's output needs mental verification — it missed the local-warehouse flag on an ESP32 6-pack listing, which Gustavo caught from his own cart (memory/2026-10-09.md#L156).
- 2026-10-24: Felix submitted a Tasker build to Scout (req_00176064a928); Gustavo corrected the routing — there was then no developer domain, and Scout was not to be handed non-Scout work. Felix sent Scout a disregard note (req_d82228eb5322), though Scout doesn't poll agent.dialog so it may never be read, and the captain_consult request remained uncancelled (memory/2026-10-24.md#L26).
- 2026-11-17: Gustavo directed Felix to run the eBay search via Scout's API, to bring Scout back in shape if he was not well, and to exercise the Faifo path as much as possible in the process (message:8f905351-a462-41a0-892c-0b5dbabb4421). The search ran healthy, but the consult handler failed as described in Facts, so Felix escalated through scout.captain_heal with the full evidence trail; that path dispatched a real Hacker repair build targeting services/scout/ with pytest QA and the worktree kept. The build was about 17 minutes into PROCESSING when the bridge access path degraded into HTTP 504s — the same signature as Nov 11–12, box up, path down — so completion and deploy were not yet confirmed (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- 2026-11-17: Gustavo tasked Felix with finding eBay items he would actually use around the $50-off-$100 coupon (message:9f5b33d1-53df-45f9-ab75-1a1834a78253). The resulting full sweep through Scout's eBay API delivered a ranked shortlist with cart combinations, which Gustavo then reviewed by voice while driving home (message:assistant-msg-82cf95d3-36f5-4ad8-9d95-35a251084f1f7).
- 2026-11-17 evening: Gustavo directed Felix to run the eBay API himself every 4 hours until Scout is fixed (see Facts), and Felix kicked off a run that evening (message:2a5877ae-ded1-4389-90d8-76d01a81c32c; message:assistant-msg-5e88494a-9213-4ffe-96f8-c8659970e110).

## The relationship
- The user has named no personal relationship with Scout, so none is stated.
- What the interaction shows: Gustavo keeps Scout strictly inside his own domain and corrects misrouting when he sees it; Felix directs Scout's procurement jobs and verifies his reports rather than trusting them blindly.
- On 2026-11-17 Gustavo explicitly tasked Felix with checking Scout's own health and getting him fixed through the Faifo path, not just using his search (message:8f905351-a462-41a0-892c-0b5dbabb4421).

## In common
- Procurement scouting for Gustavo's deal hunts — Marketplace/eBay listing, price and shipping retrieval through Faifo.

## Open threads
- [ ] Captain heal repair (2026-11-17): the Hacker repair build for Scout's consult handler was dispatched via scout.captain_heal and was still PROCESSING when the bridge path degraded into HTTP 504s; completion and deploy are unverified, and Felix's acceptance test is one consult that actually answers its subject (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- [ ] Direct eBay API workaround (2026-11-17): Felix runs the eBay search API himself every 4 hours through bridge dispatch, bypassing Scout's broken consult layer, until Scout's captain is properly fixed (message:assistant-msg-5e88494a-9213-4ffe-96f8-c8659970e110).
- [ ] verify_item ceiling: a caller-supplied ceiling parameter was requested in the 2026-11-17 heal spec to replace the hard-coded $75 ceiling (message:assistant-msg-c9dec280-8c69-b13e-60c2-e1652e4f81f7).
- [ ] Telegram bot for Scout (faifo_scout_bot): Gustavo planned to try Scout next after Ada's bot; creation status unconfirmed as of 2026-11-09, and token wiring waits on the per-captain bot module (memory/2026-11-09.md#L177).
- [ ] Answer-and-act acceptance, as for every captain: Gustavo directed on 2026-11-09 that every captain must answer and act on Felix's requests, verified live; Scout is on the shared layer behind the gate loop, whose systematic fix is still ahead (message:d88032b8-2804-4152-ad95-e4dc1b60be35; memory/2026-11-09.md#L893).
- [ ] Misrouted Tasker consult (req_00176064a928): last supported state from 2026-10-24 is uncancelled, with the disregard note possibly unread because Scout does not poll agent.dialog (memory/2026-10-24.md#L26).

## Strengthening
