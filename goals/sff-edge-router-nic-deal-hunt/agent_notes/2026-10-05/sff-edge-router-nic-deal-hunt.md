# Study Notes - 2026-10-05 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-06T01:16:04Z -->

Fourth study pass on this goal (created 2026-10-02 from Gustavo's strict procurement spec). It is an ordinary life goal — a marketplace deal hunt — not a learning goal, so the study task plan's retrieval/practice/rubric shape is treated as scheduler metadata and is not preserved here, same as the 2026-10-02, 2026-10-03, and 2026-10-04 passes. The 2026-10-02 note holds the hunt criteria verbatim; tonight's main chat confirms the same gates were carried into the new eBay sweep spec ($70/$78 SFF deal lines, $30 quad NIC deal line, $38 hard, $110 ceiling), so no criteria drift. This note records only today's delta — and the delta is large: the watch's whole pipeline changed tonight.

## Goal state (2026-10-05)

- Active outcome goal (`goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`), attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- Briefing history: still none — `briefs/` is empty; no Letter has ever gone out for this goal.
- Watch cadence (restructured today): Felix's 3h cron (`sff-nic-deal-watch`) now covers Facebook Marketplace (Chicago 60mi) and dropped its weak eBay snapshot leg; eBay moved to live Scout-daemon sweeps (~3h) on Gustavo's VPS via the bridge, with hits coming back through the Faifo intake as tier-2 candidates that fire Telegram approval cards. Seen list at 255 entries as of the 18:51 CDT sweep.

## What changed today

**1. The watch's eBay leg moved to live Scout-daemon sweeps via the bridge.** Main chat 2026-10-05 ~12:56–13:06 CDT (17:56–18:06 UTC): Gustavo escalated ("The new router things became much more urgent"), Felix proposed the eBay sweep spec and posted the source job to the bridge outbox without asking first — codifying the standing bridge-routing pattern (source jobs belonging on his side go via bridge directly; memory already carries it). The spec: SFF queries (OptiPlex 7060/7070/7080, EliteDesk 800 G4/G5/G6, ProDesk 600 G5/G6, ThinkCentre M90s/M920s), NIC queries (i350-T4/T4V2, Dell i350 quad, "low profile"), same gates, report-back URL/price+shipping/seller/specs/timestamp. This is a structural upgrade over the old eBay web-index snapshots, which had no live prices and no item-page access.

**2. Shipping-inclusive pricing bug found and fixed the same evening.** Gustavo caught that the $65 OptiPlex 7060 carried $40 shipping ($105 delivered) and ordered the bug report ("values just be with shipping"). Confirmed root cause from his agents: when eBay's API returns no shipping data, the scout treated shipping as $0; their RAM top-up cost estimate also inflates totals on some listings. Fix deployed ~16:55 CDT (21:55 UTC); re-sweep corrected the numbers. Standing rule now: no deal flags without a delivered total. This was the whole hunt's honesty bug — several "deals" were illusions.

**3. First live-sweep results (posted ~15:29 CDT / 20:29 UTC, pre-shipping; corrected ~16:55 CDT):**
- SFF: zero deals once shipping was counted. 17 of 25 listings blew past the $110 ceiling delivered ($115–155). The $65 box (Dell OptiPlex 7060 SFF, i5-8600, 8GB, no SSD/OS — https://www.ebay.com/itm/800499410316) and the $70 box (7060, i5-8500 — https://www.ebay.com/itm/336737942685) died on shipping. Corrected state: nothing to buy on the box half.
- NICs: the deals are real. 12 genuine i350 quads at ≤$30 delivered; 9 earlier entries dropped as over-cap once shipping was counted. Cheapest: $13.99 Intel I350-T4 (https://www.ebay.com/itm/326689560367) — **vetoed by Gustavo** ("Not that one"), reason unknown. Next up: $29 Dell 0T34F4, low profile (https://www.ebay.com/itm/158357294277); $29.65 HP 811544-001 (https://www.ebay.com/itm/278296268309). Vetting notes from main chat: skip "unbranded" $29.99 and "machine vision" $34.99 cards (genuine Intel not established); $18–20 HP NC365T quads are Intel 82580, not i350 — workable but off-spec. The earlier g-electronic i350-T4 (https://www.ebay.com/itm/324503554533) is $44.99 and out of stock — dead for now.

**4. Gustavo's infrastructure plan emerged (durable goal context).** He'll run Proxmox on bare metal, OPNsense in a VM with the quad NIC passed through, and infra sidecars (OCR jobs, Tailscale) in LXC containers with cores reserved. Preferences stated: better CPU over more RAM; disk is completely unimportant (he has a drive). On 10th gen: i5-10500 is ~25–30% faster multithreaded (12 threads vs 6) and ~5% single-threaded vs the i5-8600; but $65→$100 is 54% more money, and no 10th-gen box at $100 exists ($160–250 market) — 8600 wins on value, 10500 on headroom. The 24GB 7060 at $89.99 (i5-8500 — https://www.ebay.com/itm/158247000387) carries a "Radeon R5" in its title — flag before any buy: if a discrete GPU occupies the PCIe x16 slot, confirm it's removable (the NIC needs that slot).

**5. eBay local-pickup sweep leg added — the highest-hope channel.** Main chat ~16:50–17:50 CDT: Gustavo asked about pickups and other channels. Finding: eBay local pickup turns $65–70 item prices into real deals with zero shipping; Craigslist Chicago has only $300+ retail refurbs; r/homelabsales had nothing indexed. The Scout agents scoped the pickup leg but hit eBay API gaps (no radius filter for pickup, needs per-item lookups) — Gustavo approved routing the full SFF+NIC local-pickup spec to the system developer (~17:44 CDT). Once live, pickup listings within ~40 miles report with no shipping distortion.

**6. Walk-in stores checked.** PCs for People, nonprofit refurbisher, 1,000 sq ft store at 4535 SW Hwy, Oak Lawn (~30 min) — call ahead for SFF boxes; best walk-in shot. Micro Center Westmont open-box/refurb $150+ for 8th-gen (over budget). Downtown repair shops (Chicago Computer Club on Adams, Compucity on Madison) — hit-or-miss, call first. No walk-in store reliably beats his gates.

**7. The $100 Chesterton EliteDesk 800 G4 watch item is effectively dead as a fallback.** Gustavo called it "a bad setup" (no-OS box 41 miles out, $30 over his deal line). It stays on the price-drop watch list in the cron, but don't present it as the fallback again.

## What to monitor / do next

- Why did Gustavo veto the $13.99 i350 card? The assistant asked; answer pending. His reason sets the counterfeit/appearance filter for all future NIC flags — don't re-pitch it blind.
- The local-pickup leg goes live when the system developer implements it; its first results are the most likely source of a real $70-or-under box.
- The read-only (GOAL.md/scout-prompt.md: never message sellers) vs. first-touch-contact (Gustavo's 2026-10-02 rule) conflict is now salient: NIC qualifiers exist today, so a qualifier may trigger it any time. Resolve before any message goes out.
- NIC purchase path is live — Gustavo is deciding whether to buy the Dell 0T34F4 at $29. Next study should check whether he bought or rejected.
- SFF side stays open: 8th-gen SFF boxes trade $65–70 item price; the blocker is delivered cost, so local-pickup legs (FB, eBay) beat shipped eBay. No 10th-gen under the $110 ceiling exists; the Scout pings on Telegram if one dips to the $78 line.
- Calibration carried forward: Gustavo's gates sit well below the visible SFF market ($150–280 vs $110 ceiling) — consistent with his never-overpay discipline, not a misconfiguration. The NIC half is shoppable now; the box half is a patience game.

## Already Covered in Main Chat

- eBay sweep job posted to the bridge outbox; Felix's cron keeps Facebook Marketplace and drops its weak eBay snapshots (2026-10-05 ~13:07 CDT).
- Bridge-routing pattern codified: source jobs belonging on his side go via bridge directly, no asking first (2026-10-05 ~13:08 CDT).
- First Scout sweep results: $65/$70 OptiPlex 7060 SFFs, $13.99/$29/$29.65 i350 quads — pre-shipping (2026-10-05 ~15:29 CDT).
- Shipping bug: $65 box + $40 shipping; bug report sent; root cause confirmed (missing shipping treated as $0); fix queued then deployed (2026-10-05 ~15:45–16:29 CDT).
- Corrected numbers: SFF zero deals; 12 genuine i350 quads ≤$30 delivered; no deal flags without delivered totals (2026-10-05 ~16:55 CDT).
- Gustavo's infra plan: Proxmox bare metal, OPNsense VM + NIC passthrough, LXC sidecars, CPU-over-RAM, disk unimportant (2026-10-05 ~15:39–15:40 CDT).
- 10th-gen value analysis: 10500 ~25–30% faster MT, $65→$100 is 54% more money, nothing at $100 exists (2026-10-05 ~15:42 CDT).
- eBay local-pickup leg scoped; full SFF+NIC pickup spec routed to system_developer (2026-10-05 ~17:50 CDT).
- Walk-in options: PCs for People Oak Lawn (best), Micro Center Westmont ($150+, over budget), downtown repair shops (call first) (2026-10-05 ~16:51 CDT).
- User vetoed the $13.99 i350 card; Dell 0T34F4 at $29 is next candidate (2026-10-05 ~17:16–17:43 CDT).

## Research Trajectory

- *External sources viewed:* none — no external web research was needed. The goal's evidence base tonight is Gustavo's own spec, tonight's live main-chat session (where he and the main agent did the live verification together), and the goal timeline. Listings were vetted live by the main agent in chat; nothing in today's delta needed fresh external facts.
- *Prior trajectories reviewed:* all three prior notes for this goal in full — 2026-10-02 (hunt criteria verbatim, scout-prompt.md/GOAL.md read-only rule), 2026-10-03 (Mercari/OfferUp leg addition, seen-list repair, read-only vs first-touch-contact conflict), 2026-10-04 (gates block re-verified: SFF $110 delivered ceiling with 16GB rule for >$90, i350-T2 $28/$22, i350-T4 $38/$30, i226-V $28; eight silent sweeps; seen list 199 entries). The 10-04 note's gates block was checked against tonight's Scout spec and matches.
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape (retrieval/practice/rubric) is scheduler metadata for this non-learning goal, per all prior passes.
- *Connected user data:* not consulted — no wearable/repo/calendar signal is relevant to a marketplace deal watch. The watch's own scan artifacts were checked instead via `user_goal.get` timeline: six 2026-10-05 FB cron sweeps (00:51, 09:51, 12:51, 15:51, 18:51 CDT), all silent, seen list now 255 entries.
- *Image references checked:* none. Avatar state not read — no visual context relevant to this goal.
- *User context and memory:* `user_goal.get` for goal_c28838f509a8 (metadata, full timeline through 2026-10-05T23:53:27Z, current_state "No qualifying listings yet; the $100 HP EliteDesk 800 G4 stays on price-drop watch.", briefings: none); `muse.context_fetch` (conversation category) over the full evidence window with three targeted queries ("SFF edge router deal hunt", "NIC i350 quad port deal", "router box pickup") — the goal-relevant material all came from tonight's ~17:56–22:50 UTC session, read in full.
- *Searches skipped or unavailable:* the fleet learnings exchange — harness returned `fleet_learning_consumption_disabled` for all five routes (same as the 2026-10-03 pass); no web search — listings and market facts were established live in main chat tonight.
- *Repetition search (pre-ruling):* grep-style variants (`scout|faifo|bridge|shipping`, `i350|quad|local.?pickup|delivered|genuine`) over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/`, plus both filename listings. `briefs/` is empty — no Letter has ever gone out for this goal. All keyword hits landed only in the 2026-10-02/10-03/10-04 notes and refer to `scout-prompt.md` (the hunt's own prompt file) and the standing read-only tension — none cover tonight's pipeline restructure, the shipping fix, the live sweep results, the local-pickup leg, or the infra plan. Every overlapping hit was read before ruling.
