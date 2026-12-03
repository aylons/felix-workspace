# Study Notes - 2026-10-14 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-15T01:23:50Z -->

Thirteenth study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life goal — a marketplace deal hunt — not a learning goal, so the task plan's retrieval/practice/rubric teaching shape is treated as scheduler metadata and not preserved here (standing choice since the 2026-10-06 pass, per the step instructions for non-learning goals). Today's delta closes the hunt: **both halves of the build are bought and the watch is retired.** Unlike the 2026-10-13 note's staleness complaint, the goal view's `current_state` is now accurate: "Both halves of the build are bought — the HP ProDesk 600 G4 i7-8700 ($98.17 shipped) and the ovolink dual-port i226 ($40) — so the deal watch is done." No brief has ever gone out for this goal (`briefs/` is empty).

## Goal state (2026-10-14, end of day)

- Active outcome goal, status `active`, attention `does_not_need_attention`. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- **Closed inventory:** HP ProDesk 600 G4 SFF, i7-8700 (6C/12T), 16GB, no storage — eBay item 880013498952, $79.99 + $18.18 shipping = $98.17 landed, bought 2026-10-13; ovolink dual-port Intel i226 — eBay item 198436490193, $40, bought 2026-10-14. (MEMORY.md records both; the 2026-10-13 note covers the SFF decision chain and F3-grade read.)
- The 3h `sff-nic-deal-watch` cron is no longer in the enabled-schedules list and the main agent told Gustavo on 2026-10-14 ~12:29 CDT that "I've shut the SFF watch off too, nothing left to hunt" — but the cron *file* is still listed under the goal's associations, so its removal should be verified before any goal closure. Goal write actions are unavailable on this turn; this is flagged, not done.

## What changed today (all times 2026-10-14 CDT)

**1. NIC leg closed: ovolink dual-port i226 bought for $40 (2026-10-14 ~01:18–01:19 CDT).** Gustavo said "Remove the radar for this, it is bought and I didn't want headache with it" and confirmed "I226 for 40 dollars" (messages `ab742ba6-82b5-4f24-97ae-ac3d3f86d66a`, `ff7cf90f-cfee-4f7e-83b1-d00a4ad923db`). The Mercari ipolex i350-T2 at $21.43 delivered — a genuine qualifier logged on the goal timeline at 06:00:59Z — was declined the same morning: it overlapped the already-decided NIC, so it was only cheap-spare territory, and he didn't want the headache. The fenvi cheaper-unit ($41.07 landed, unverified silicon, no returns, Shenzhen) lost on the genuineness read — consistent with the hunt's "genuine low-profile Intel" requirement from the start.

**2. SFF purchase confirmed after the assistant misread it (2026-10-14 12:13–12:29 CDT).** The main agent pinged him that the $79.99 ProDesk listing had "sold yesterday morning" and the box half was back on the hunt. Gustavo corrected: "This listing? https://www.ebay.com/itm/880013498952 Felix, I bought it yesterday." (message `8d3fda59-0b93-4112-a181-8868bcb4df0e`). Assistant owned the miss ("the 'sold' listing was your purchase, not the deal getting away") and confirmed the build fully bought. The $79.99 was item price; $98.17 is the shipped total — the two figures in the record are consistent, not conflicting.

**3. Final sweeps ran before retirement.** The watch kept sweeping through 09:54 CDT (FB leg, zero qualifiers; $85/$90 ProDesk watch items unchanged) — all moot after the closure. No sweep entries on the goal timeline after 2026-10-14T06:00:59Z.

## Build-side work that follows (not this goal's)

- **Arrival test:** the ProDesk is F3 grade — PCIe x16 slot untested; if it's dead, the unit goes back on the seller's 30-day return dime. Test POST + Ethernet + RAM + x16 slot on arrival.
- **Install:** OPNsense + Proxmox headless; onboard GbE = WAN1, i226 port 1 = WAN2, i226 port 2 = LAN trunk; dual-WAN failover; Deco mesh as distributed APs.
- **Later:** managed switch on AliExpress (no managed switch owned yet).
- This goal is now a candidate for closure — the outcome is achieved and the watch is retired. Whether to close it or keep it for the build log is a decision for the goal owner, not this study turn.

## Lessons this hunt banked (standing)

- **Market-landscape snapshot rule** (born here, 2026-10-12, already in MEMORY.md and the shopping profile): every deal watch must report the cheapest ~5 listings regardless of price gate. The stale $28 i226 gate silently hid every $40–41 listing until Gustavo spotted them on eBay himself.
- **Delivered totals only** (2026-10-05 Scout tc-excludes-shipping bug): a low item price with heavy shipping is not a deal. He paid $18.18 shipping on the box — the math only worked because the item price was low enough.
- **F3-grade read for headless boxes:** POST + Ethernet + RAM is the whole requirement for a Proxmox host; 30-day returns are the real backstop, not the seller's test list.
- **Never count a coupon or payout in deal math until it's confirmed in hand** — reinforced twice today: the $25 Capital One gift card never materialized on yesterday's SFF checkout (message `55c6e704-6c4b-4fa3-a3aa-de983b5b89b4`: "Yesterday purchase didn't get the 25 dollars back. Likely something to do with that account." — the assumption the 2026-10-13 note flagged as unverified resolved against him), and the $50-off-$100 did not apply at today's eBay T6 + Apple TV checkout either (MEMORY.md records $129.41 paid with no coupon line; the $50 is only a likely post-purchase Capital One credit, unverified as of 2026-10-14).

## Already Covered in Main Chat

- Gustavo reported buying the ovolink dual-port i226 for $40 and asked to remove the NIC radar (~01:18–01:19 CDT, 2026-10-14); the main agent confirmed the NIC leg is out and the watch is SFF-only.
- The main agent surfaced the Mercari ipolex i350-T2 at $21.43 delivered as a qualifier (~01:02 CDT); Gustavo declined it with the $40 i226 purchase.
- The main agent misread the ProDesk 880013498952 listing as sold to someone else (~17:13 CDT); Gustavo corrected that he bought it yesterday, and the main agent owned the error and confirmed both halves bought with the SFF watch shut off (~17:29 CDT).
- The dual-WAN architecture (onboard = WAN1, i226 = WAN2 + LAN trunk) and deferred managed switch were settled 2026-10-13 and restated in the 2026-10-13 note.

## Research Trajectory

- *External sources viewed:* none — no external research needed; the hunt is closed and all evidence is in the user's own records. Today's daily log was read through the SFF/NIC-relevant entries (00:51/01:00/03:51/06:51/09:52 CDT sweeps, 01:37 CDT NIC retirement, 06:34 CDT scout intake, 06:52–07:02 CDT price-stack verification); remaining bridge-poll noise was not needed.
- *Prior trajectories reviewed:* the full 2026-10-13 study note (SFF decision chain, F3 read, Capital One mechanics, Scout bug); the 2026-10-12 note reached only via its trajectory audit trail (market-snapshot rule, gate reset, ovolink buy case). Earlier notes covered by those audits.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape remains scheduler metadata for this non-learning goal.
- *Connected user data:* not consulted — no wearable/repo/calendar signal relevant to a closed deal watch.
- *Image references checked:* none relevant — avatar state not read; no goal-relevant images.
- *User context and memory:* standing MEMORY.md (SFF edge-router build entry, Capital One gift-card lesson, market-snapshot rule), the nightly alignment synthesis, and the user-visible conversation packet (2026-10-14 main-chat turns, newest message `fc1c5b4d-a515-45f2-94f0-8a640bb1555b`) as the primary evidence base.
- *Searches skipped or unavailable:* web search — nothing to look up; eBay/Scout checks — the hunt is closed and no live market data is needed. `muse.context_fetch` for conversation was folded into the delivered packet.
- *Repetition search (pre-ruling):* grep-style shell search over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` plus both filename listings. Variants: (1) `ovolink|i226.{0,20}(40|\$40)|bought.*(nic|i226)` — hits in the 2026-10-05/06/12/13 notes are all pre-today buy-case discussion (ovollink $44.79 reprice, fenvi $41.07, multi-buy overreach); none records a $40 purchase; (2) `watch.*(retired|closed|shut off|removed)|radar.*(removed|retired)` — zero hits in any prior note; (3) `ipolex|21.43|cheap spare` — zero hits in any prior note. `briefs/` listing is empty: no Letter has ever gone out for this goal. Today's topic is new to the notes, but every element of it — the $40 i226 purchase, the NIC radar retirement, the declined $21.43 spare, and the full closure — was already delivered to Gustavo in main chat 2026-10-14, most of it his own reports handed back. A Letter's center would re-say what he already read.
