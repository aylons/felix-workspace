# Study Notes - 2026-10-12 - SFF edge router + NIC deal hunt
<!-- studying-run-start: 2026-10-13T01:18:20Z -->

Eleventh study pass on this goal (created 2026-10-02; `goal_c28838f509a8`, slug `sff-edge-router-nic-deal-hunt`). Ordinary life goal — a marketplace deal hunt — not a learning goal, so the task plan's retrieval/practice/rubric teaching shape is treated as scheduler metadata and not preserved here (standing choice since the 2026-10-06 pass, per the step's instruction for non-learning goals). Today's delta is the biggest single state change in the hunt's history: the i226 price gates were reset, the first verified buy candidate in eleven days landed, and a standing deal-hunt rule was added. All of it happened live in main chat, so the record-keeping is the substance of this note.

## Goal state (2026-10-12, end of day)

- Active outcome goal; attention: does_not_need_attention. Value alignment: powers the always-on home infrastructure gateway without overpaying.
- **Gates REVISED 2026-10-12 evening CDT**, in main chat with Gustavo. i226-V dual-port: $28 → **≤$45** delivered; i226-V single-port **≤$30** delivered. Both `hidden_files/scout-prompt.md` and `GOAL.md` were updated with "revised 2026-10-12" annotations ("the old $28 dual-port gate was a 1G-era number, unrealistic for 2.5G silicon"). The 3h `sff-nic-deal-watch` cron picks the new gates up on its next run. SFF and i350 gates unchanged (SFF ceiling $110, 8th/9th-gen ≤$70, 10th-gen ≤$78; i350-T2 $28/$22, i350-T4 $38/$30).
- The goal view's `current_state` ("No qualifying deals this sweep; watching the $24.85 Fujitsu i350 NIC and the $100 and $90 SFF units for price drops") reflects the automated sweeps, not tonight's main-chat NIC action.

## What changed today — the NIC evening (all times 2026-10-12 CDT)

**1. Gate reset.** Gustavo was considering buying a China-sourced NIC off eBay and said "I have to update my rule I guess. I think I am being unrealistic of were going to go the 2.5gbps route" (~18:51 CDT). The main agent proposed the reset (dual-port ≤$45, single-port ≤$30) as the realistic 2.5G going rate; Gustavo confirmed ("Yes, are you running through faifo?" ~19:04 CDT). Gates updated everywhere immediately. Quote preserved because it shows he initiated the reset, not the agent.

**2. ovolink eBay candidate — first verified buy case of the hunt.** Dual 2.5G PCIe NIC, Intel I226, low profile, eBay item 198436490193. List $44.79 with free shipping; a seller 5%-off email offer brought it to **$42.55 landed** (Scout later confirmed the $42.55 all-in figure). Seller ovolink, 99.8% / 24k feedback, delivery Oct 23–29. Scout verification via the bridge: white-label board with genuine I226 silicon — not an Intel OEM card (expected at this price), not a remarked fake; buy case clean. Gustavo said "I think I'll buy the eBay one then" (~19:32 CDT). Checkout advice given: check the 5%-off offer in his eBay account before paying full price; use his wife's zero-tax account; her login is not saved on the agent side, so the fastest path is a two-tap buy in his eBay app.

**3. Cheaper alternates surfaced by Gustavo's own phone search.** He sent a screenshot (~19:49 CDT) showing dual-port i226 cards at **$40.28**, $40.55 (FENVI, 28 sold), and $41.07, all free delivery — $3–4.50 cheaper than ovolink. Tradeoff stated to him: ovolink is verified, the cheaper ones are unverified (unknown sellers, same counterfeit-chip question). The main agent offered a Scout verification on the $40.28 listing; he did not answer within the window — his next two messages were about the $72 Telegram card and the switches. Treat the $40.28 verification as offered-but-open, not declined.

**4. The stale-gate lesson → new standing deal-hunt rule.** When Gustavo asked "How are we missing so much stuff?", the root cause was named: the Scout only reports listings that pass the gates, so the stale $28 dual-port gate had been silently hiding every $40–41 card — the whole market segment went invisible, and he spotted the cheaper cards himself on his phone. Standing rule added (main agent told him "saved as a standing deal-hunt rule"; Gustavo approved the principle "This should run when I setup any search, actually"): **every deal watch/search must include a periodic market-landscape snapshot — the cheapest ~5 listings regardless of gate — alongside the qualifier reports.** This is cross-goal, not just this hunt. A runonce reminder (`market-snapshot-rule-reminder`, fires 2026-10-13 09:24 CDT) was created so the main agent nudges him about it tomorrow morning, per his request ("But remind of this later").

**5. Fresh Scout sweep and candidate-list request, both pending.** A fresh sweep with the $45 gate was sent ~19:51 CDT; its hits route to his Telegram as Faifo approval cards, not to main chat. A separate candidate-list request (NICs + switches, ~19:12 CDT, via the bridge) had not arrived as of 20:11 CDT. The $72 Telegram NIC he remembered is $27 over the new gate — passed on price alone.

**6. Switches leg.** Gustavo asked "Now, what about those switches?" — still pending the Scout's candidate list; no vetting happened in the window. (Context: the hunt's SFF+NIC spec superseded the original 2026-09-27 "OR a managed switch" alternative, but the user is asking, so treat the switch question as live input, not resolved.)

## Watch state from today's sweeps (unchanged)

- Automated FB Marketplace sweeps (goal updates 02:52, 05:52, 11:58 UTC) were silent; the $100 EliteDesk 800 G4 (Chesterton, $30 over the $70 deal line) and $90 ProDesk 600 G4 (Elk Grove Village) are still on price-drop watch.
- The $24.85 Fujitsu i350 dual-port LP (Mercari) remains under its $28 hard cap but above the $22 deal line — still on watch.
- The pre-reset sweeps logged zero genuine Intel NIC results across the radius; post-reset, the $45 gate reopens that leg.

## What to monitor / do next

- Whether Gustavo buys the ovolink card at $42.55 on his wife's account — buy intent was near-confirmation at 19:32 CDT; checkout is entirely his (her login is not saved).
- The $40.28 verification offer — open, unanswered; do not re-raise it unless the ovolink purchase stalls.
- Scout sweep hits (Telegram cards) and the direct candidate-list report (Faifo/bridge inbox) — both expected; flag him when either lands.
- Switch vetting once the candidate list arrives.
- The 09:24 CDT runonce reminder tomorrow — apply the market-snapshot rule to his other deal watches.
- If the dual-port NIC purchase closes, the hunt's remaining leg is the SFF box itself (8th/9th-gen ≤$70 local pickup) — the quiet long wait resumes there.

## Already Covered in Main Chat

- 2026-10-12 ~18:47–20:11 CDT: Gustavo raised the NIC purchase himself; the gate reset to i226-V dual-port ≤$45 / single-port ≤$30; the ovolink eBay item 198436490193 vetted at $42.55 landed (genuine I226, white-label, not a fake); his own screenshot showing cheaper $40.28 / $40.55 / $41.07 listings; the stale-$28-gate root cause and the new standing market-snapshot rule for every deal watch; the fresh Scout sweep with hits landing on Telegram; the 09:24 CDT reminder set; the $72 Telegram NIC ruled out; switches still pending the Scout's list.

## Research Trajectory

- *External sources viewed:* none — no external web research needed. Evidence base: the full main-chat window (user-visible turns 2026-10-12 18:47–20:11 CDT, plus the 01:05–20:11 window via `muse.context_fetch`), the goal's `scout-prompt.md` and `GOAL.md` (grepped to confirm the gate revision landed with "revised 2026-10-12" annotations), the goal timeline (sweep updates 02:52, 05:52, 11:58 UTC), and the goal workspace `crons/runonce/` listing (confirmed `market-snapshot-rule-reminder` exists for 2026-10-13 09:24 CDT).
- *Prior trajectories reviewed:* the 2026-10-11 note read in full (standing gates, silent sweeps, two watched SFF units, dry NIC leg, eBay-on-Scout split; its audit trail covers the 2026-10-02 through 2026-10-10 notes, so nothing earlier needed reopening).
- *Scaffolds and support tactics:* persisted category `something_else` with no matched scaffold registry tactics; nothing to apply or upgrade. The study task plan's teaching shape is scheduler metadata for this non-learning goal (standing treatment since the 2026-10-06 pass).
- *Connected user data:* not consulted — no wearable/repo/calendar signal relevant to a marketplace deal watch.
- *Image references checked:* the user-sent screenshot of his eBay search results was noted in the conversation (it contained the $40.28 / $40.55 / $41.07 alternates); avatar state not read — no visual context relevant to this goal.
- *User context and memory:* standing MEMORY.md/USER.md context and the nightly alignment synthesis read as background; goal files checked directly to verify state.
- *Searches skipped or unavailable:* web search — no external fact was needed; today's evidence is entirely from the goal's own records and main chat.
- *Repetition search (pre-ruling):* grep-style shell search over `~/workspace/goals/sff-edge-router-nic-deal-hunt/agent_notes/` and `~/workspace/goals/sff-edge-router-nic-deal-hunt/briefs/` plus filename listings, variants: (1) `i226|dual-port|45\$|gate` — every prior note (2026-10-02 through 2026-10-11) matched only the OLD $28 gate; (2) `ovolink|snapshot|telegram|switch|198436490193|42\.55|FENVI` — only incidental "switch" hits (the 2026-10-05 eBay-leg and superseded managed-switch alternative; telegram only as Faifo delivery channel, never a candidate); zero hits on ovolink, $42.55, the item number, FENVI, or the market-snapshot standing rule; (3) `market.snap|l landscape` — zero hits anywhere. `briefs/` is empty — no Letter has ever gone out for this goal. Today's topic is new to the record on all three variants, but every element of it was already delivered to the user in main chat 2026-10-12 18:47–20:11 CDT, so a Letter's center would re-say what he already read.
