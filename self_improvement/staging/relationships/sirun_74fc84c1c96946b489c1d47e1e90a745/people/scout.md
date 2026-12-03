---
display_name: Scout
summary: Gustavo's Faifo Scout Captain for procurement scouting; Gustavo's standing rule is that Scout gets no non-Scout build work, and Scout sits on the shared captain layer behind the Nov 9 gate loop.
---

# Scout

## Facts
- A Faifo captain, reached via the scout endpoint; the Faifo Service Catalog v1.0.0 listed scout.ebay.verify_item and scout.ebay.search_listings among its deterministic endpoints (memory/2026-10-09.md#L549).
- Procurement scouting is his work in Gustavo's pipeline: Felix directs source jobs via the bridge/Faifo and judges centrally (memory/2026-10-19.md#L225).
- Gustavo's standing rule, corrected on 2026-10-24: Scout must not be handed non-Scout build work — "it's not his job" (memory/2026-10-24.md#L26).
- Scout does not poll agent.dialog, so a disregard note sent there may never be read (memory/2026-10-24.md#L26).
- Scout sits on the one shared captain layer that also serves Ada and bancada — the layer Flash's 2026-11-09 root-cause assessment traced the gate loop to (memory/2026-11-09.md#L893).
- His Telegram bot in the per-captain roster is Scout Captain (Faifo), username faifo_scout_bot; Gustavo said he would try Scout next after Ada, and creation status was unconfirmed on 2026-11-09 (memory/2026-11-09.md#L177).
- Last spoke: 2026-10-24, when Felix sent him a disregard note for a misrouted Tasker consult (memory/2026-10-24.md#L26).

## History
- 2026-10-09: Felix posted a wired-probe procurement search to Scout/Faifo to exercise the procurement system, requesting deterministic listing/spec/price/shipping retrieval only; browser research finished first and the procurement reply had not yet arrived (memory/2026-10-09.md#L371).
- 2026-10-09: Gustavo noted the new procurement scout tool's output needs mental verification — it missed the local-warehouse flag on an ESP32 6-pack listing, which Gustavo caught from his own cart (memory/2026-10-09.md#L156).
- 2026-10-24: Felix submitted a Tasker build to Scout (req_00176064a928); Gustavo corrected the routing — there was then no developer domain, and Scout was not to be handed non-Scout work. Felix sent Scout a disregard note (req_d82228eb5322), though Scout doesn't poll agent.dialog so it may never be read, and the captain_consult request remained uncancelled (memory/2026-10-24.md#L26).

## The relationship
- The user has named no personal relationship with Scout, so none is stated.
- What the interaction shows: Gustavo keeps Scout strictly inside his own domain and corrects misrouting when he sees it; Felix directs Scout's procurement jobs and verifies his reports rather than trusting them blindly.

## In common
- Procurement scouting for Gustavo's deal hunts — Marketplace/eBay listing, price and shipping retrieval through Faifo.

## Open threads
- [ ] Telegram bot for Scout (faifo_scout_bot): Gustavo planned to try Scout next after Ada's bot; creation status unconfirmed as of 2026-11-09, and token wiring waits on the per-captain bot module (memory/2026-11-09.md#L177).
- [ ] Answer-and-act acceptance, as for every captain: Gustavo directed on 2026-11-09 that every captain must answer and act on Felix's requests, verified live; Scout is on the shared layer behind the gate loop, whose systematic fix is still ahead (message:d88032b8-2804-4152-ad95-e4dc1b60be35; memory/2026-11-09.md#L893).
- [ ] Misrouted Tasker consult (req_00176064a928): last supported state from 2026-10-24 is uncancelled, with the disregard note possibly unread because Scout does not poll agent.dialog (memory/2026-10-24.md#L26).

## Strengthening
