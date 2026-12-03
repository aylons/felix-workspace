# FINAL claim packets — Amazon Return Policy Litigation, Subclass B (DSAR-verified)

Built 2026-11-25 from both spouses' Amazon DSAR exports (downloaded 2026-11-25),
cross-checked against the Nov 16 deep-run packets (Packets 1–25), the master
candidate list, and the 2026-11-23 attestations.
**Deadline: Tuesday, December 1, 2026, ReturnSettlement.com.**
Class window (purchase/receipt): **Sep 5, 2017 – Feb 12, 2026**.

DSAR sources (on bruno-home, `/home/felix/amazon-dsar/<acct>/extracted/`):
- `Your Amazon Orders/Order History.csv` — per-item prices (Gustavo 1,257 rows; Hiển Anh 2,216)
- `Your Returns & Refunds/Refund Details.csv` — refund events (293 / 1,150)
- `Your Returns & Refunds/Returns Status.csv` — return contracts, receivable state, charge status (496 / 2,819)
- `Your Returns & Refunds/Replacement Orders.csv`, `Return Requests.csv`
- `Additional Data/Your Orders.Returns.1/Your Orders.Returns.1.csv`

**Method caveats (read before transcribing):**
1. The DSAR export duplicates rows — the same refund/return appears as a grid of
   date/state permutations. All amounts below were deduplicated to distinct
   values per order. Where DSAR cannot count events (e.g. how many re-charges),
   the count is taken from the Gmail record and says so.
2. Re-charge evidence in DSAR = Returns Status `Charge Status = ChargeSuccess`
   with `Return Receivable State = Expired` on an advance-refund return.
   (Refund Details' "Reversal" columns describe the refund record itself, not
   a charge-back.)
3. **Control test PASSED.** The method detects known refunds exactly:
   C202 $27.17 (Dec 28, 2025), SMOTURE vacuum $156.54 (Mar 4, 2026) and
   TILLYOU pillowcase $7.70 (Feb 23, 2026) all appear in Hiển Anh's Refund
   Details at the exact amounts verified in the Nov 16 Transactions test.
   "No Refund Details row for the order" is therefore reliable evidence that
   no refund was issued.

---

# PART I — GUSTAVO'S FORM (Notice ID AMZC106992716 — UNFILED)

## Part 1 — Refunded, then re-charged (3 items, $106.88) — ALL DSAR-CONFIRMED

### G-1. Redi Shade No Tools Original pleated shade — re-charge $49.60
- **Order #:** **112-0974136-3846667** (DSAR Order History — settles the Nov 16 "missing order #")
- **Purchase:** Jun 1, 2023 — two units (Blackout Black 6-pack; Room Darkening Gray 6-pack), each $44.99 + $4.61 tax = **$49.60**
- **Returns initiated:** Jun 6, 2023 (two authorizations); advance refund $49.60 issued Jun 9, 2023 (Refund Details + Gmail msg `1889d7c2f7aeee1e`)
- **Re-charge:** **$49.60 on Jul 10, 2023** (Gmail msg `1893d7d7825ae982`). DSAR corroboration: Returns Status shows an **Expired receivable + ChargeSuccess at $49.60** for this order; the other unit's receivable Closed (received — matches the Jun 20, 2023 "return received / complete" mail); a replacement order (113-9738094-7692231, $0) was also issued.
- **Attestation:** returned (Gustavo, 2026-11-09). **Claim: $49.60.**

### G-2. Echo Show 5 (3rd Gen) — re-charge $48.59
- **Order #:** **112-6420317-1494618 — on GUSTAVO'S OWN account** (DSAR Order History). This settles the attribution wrinkle: the order in Hiển Anh's pull (114-4352334-7009833) is not needed; his own account holds the re-charged unit's order. (Attribution to his form was already decided 2026-11-23.)
- **Purchase:** Jul 6, 2023 — Echo Show 5 (3rd Gen, Charcoal), qty 3 at $89.99 with −$135 promo; per-unit refund value $48.59 ($44.99 promo price + $3.60 tax)
- **Refunds:** $48.59 advance refund Jul 27, 2023; $48.59 again Aug 15, 2023 on receipt (Refund Details + Gmail msgs `18998c677c9154ed`, `189f86cda78acd7a`)
- **Re-charge:** **$48.59 on Sep 3, 2023** (Gmail msg `18a5ce8f8db1aef0`). DSAR corroboration: Returns Status shows **Expired receivable(s) + ChargeSuccess at $48.59** for this order. (DSAR's duplicated rows cannot count charges; Gmail shows exactly one $48.59 charge.)
- **Attestation:** returned (Gustavo, 2026-11-09). **Claim: $48.59.**

### G-3. Fisher-Price Stacking Toy (Baby's First Blocks) — re-charge $8.69
- **Order #:** **113-3322923-3571426** (DSAR Order History)
- **Purchase:** Sep 4, 2024 — $7.88 + $0.81 tax = **$8.69**
- **Return initiated:** Sep 7, 2024; advance refund $8.69 Sep 18, 2024 (Refund Details + Gmail msg `19202a0ff45c12e0`)
- **Re-charge:** **$8.69 on Oct 15, 2024** (Gmail msg `1928de8499130a65`; Amazon claimed "different item sent" — Gustavo rebuts). DSAR corroboration: the order's single Returns Status row is **Expired + ChargeSuccess, $8.69**, auth D44YWgG7RRMA; Refund Details carries the Oct 15, 2024 "Account adjustment" leg.
- **Claim: $8.69.**

## Part 2 — Returned, no refund ever issued (3 items, $34.48) — DSAR-CONFIRMED, attested 2026-11-23

### G-4. Rixmie Short USB-C Cable — $9.91
- **Order #:** 111-6404703-0759461 · **Purchase:** Jun 29, 2023 · $8.99 + $0.92 tax = **$9.91**
- **Return:** created Jul 10, 2023 (Returns Status, auth DQGrWsr5RRMA, amount "No Refund"). **No Refund Details row exists for this order** — no refund was ever issued.
- **Attestation:** RETURNED (Gustavo, 2026-11-23). **Claim: $9.91.**

### G-5. Car Sun Shade with Storage Pouch (A1 Sunshades) — $16.86
- **Order #:** 112-7447141-5461863 · **Purchase:** Jul 26, 2023 · item $15.77 + $1.57 tax − $0.48 discount = **$16.86** (the Britax shades in the same order are not part of this packet)
- **Return:** Aug 13, 2023 (Returns Status, amount "No Refund"). **No Refund Details rows exist for this order** — no refund was ever issued.
- **Attestation:** RETURNED (Gustavo, 2026-11-23). **Claim: $16.86.**

### G-6. Charger Cable for Google Pixel Watch 2 — $7.71 (likelihood attestation)
- **Order #:** 112-8554984-5686642 · **Purchase:** Jul 26, 2024 · $6.99 + $0.72 tax = **$7.71** — exactly the estimated refund in Amazon's Aug 2024 return email, which identifies this as the attested "charger cable" item
- **Return:** created Aug 1, 2024 (Returns Status, auth DxJ7x8GyRRMA, amount "No Refund"). **No Refund Details row exists for this order.**
- **Attestation:** returned on Gustavo's instruction, likelihood basis (2026-11-23). **Claim: $7.71.**

## Gustavo — NEW candidates from the DSAR (not in the Nov 16 packets; no item-specific attestation)

### G-7/G-8. NeoTech Care Pregnancy Support Maternity Belt ×2 — $26.55 + $24.51 = $51.06
- Orders **111-3773409-1049825** ($26.55) and **114-6689526-3042612** ($24.51), both purchased **Feb 9, 2023**; returns initiated Feb 2023 (Returns Status, amount "No Refund"); **no Refund Details rows for either order**.
- Gustavo has not judged these two by name. His standing principle (2026-11-23) is to claim "returned" for his own items he has not directly judged, absent evidence otherwise. **Include only with his confirmation at the filing session.**

## Gustavo — REMOVED by the DSAR (do NOT claim; with reasons)

- **Skechers GO Walk (Nov 16 Packet 4) — was an EXCHANGE, not a refund return.**
  Order **111-9377431-0450637** (purchased Nov 8, 2024; item $35.99 + $3.69 = **$39.68** — the TBD amount is now settled). Returns Status shows the Nov 9, 2024 return processed as **ExchangeOrder** ("Too large"), and Replacement Orders names the replacement: order **113-4378500-4953811** (same shoe, size 8, $39.59), which has no return or refund rows — it was kept. No refund was ever due, so there is no missing-refund claim. The Dec 2024 dropoff/"return received" mail was the exchange return. *Reopens only if Gustavo states the replacement was also sent back — no DSAR evidence supports that.*
- **Utopia Bedding Waterproof (Packet 8) — REFUNDED, and purchased after the window.**
  Order **111-2257402-3593052**, purchased **Feb 16, 2026** (after the Feb 12, 2026 window end). Refund Details: **$18.73 refund Completed, refund date Feb 23, 2026** (created Feb 22) — the refund the Nov 16 run could not find in email WAS issued. Returns Status: receivable Closed, no charge. Not a claim on either ground.
- **KMOUK computer speakers (Packet 5) — REFUNDED in full.** Order 112-7996575-9702643 (purchased Aug 19, 2021): Refund Details shows **$40.93 Completed Sep 3, 2021** — the full order total, matching the Return Summary estimate. No re-charge. Not a claim.
- **FirstPower Roomba battery — REFUNDED IN FULL.** Order 112-7174272-5104248 (purchased Nov 16, 2023): **$22.04 Completed Dec 7, 2023** = full item price ($19.99 + $2.05). Passes Gustavo's full-refund standard (2026-11-23). Not a claim.
- **Chamberlain myQ group (Packet 6) — refunded; $0.10 arithmetic gap only.** Refund Details (order 111-7901944-1322640): **$53.85 on Jan 30, 2023**. The returned items' totals are hub $31.96 (order 111-7901944-1322640) + G0402 sensor $21.99 (order 111-7829277-8255440) = $53.95. The $0.10 difference is unexplained but de minimis; treated as cleared, not claimed.
- **Excluded trio — DSAR consistent with the NOT-returned attestations.** Flame King heater (order 114-2688070-8115401, $125.96), First Aid Only kit (order 114-6091602-8997850, $16.72), Nanit swaddle (order 111-4183628-7725048, $26.99): each shows a return initiated with "No Refund" and no refund/receivable activity — consistent with items never sent back. Stay excluded. (The $33.02 refund on the Nanit order was for the Happiest Baby Sleepea swaddle in the same order.)
- **Also cleared by DSAR:** 20pcs Rotary Bits (order 114-8357382-2929823 — refunded $13.88 in full); First Alert Z-Wave smoke/CO (order 112-1398627-9093827 — refunded $111.78 in full); GEARit tripod (order 112-3148275-9309069 — refunded $17.68 in full, despite the "never returned" belief); Oteymart screen (order 113-3267341-2656234 — $16.54 account-adjustment credit Aug 15, 2023 for carrier damage; item kept per attestation; not a claim).
- **Dr. Elsey's Precious Cat Ultra** (order 111-8595715-9593856, purchased Mar 3, 2023, $29.07): DSAR confirms a Mar 10, 2023 return initiation and **no refund** — but Gustavo is unsure the litter was actually returned. Still attestation-blocked; not in the totals.

## Gustavo totals
| Section | Amount |
|---|---|
| Part 1 re-charges (G-1…G-3) | **$106.88** |
| Part 2 no-refund, attested (G-4…G-6) | **$34.48** |
| **Claim-ready total** | **$141.36** |
| Optional, pending his confirmation at filing (G-7/G-8 NeoTech) | +$51.06 → $192.42 |

---

# PART II — HIỂN ANH'S AMENDMENT (Notice ID AMZC101027094 — filed Oct 3, 2026; this amends it)

## Part 1 — Re-charges
No claim-ready re-charge on her account. DSAR-flagged possible re-charges are
listed under "New candidates" below — they cannot be dated or counted from
DSAR alone and she has not attested them, so they are **not** in the totals.

## Part 2 — Returned, no refund ever issued (attested by Hiển Anh 2026-11-23; DSAR-verified)

### Confirmed — no refund anywhere in DSAR, per-item price from Order History

| # | Item | Order # | Purchased | Return initiated | Amount |
|---|---|---|---|---|---|
| H-1 | Mendini MBR-30 baritone (Packet 14) | 114-1986877-1055446 | May 29, 2019 | Jun 13, 2019 (UPS return request, CR-DEFECTIVE) | **$414.36** |
| H-2 | Lansen accent arm chair (Packet 19) | 111-6400551-7932241 | Nov 29, 2021 | Dec 9, 2021 (UPS return request) | **$143.21** |
| H-3 | Ring Fit Adventure (Packet 17) | 113-8120457-3088267 | Aug 2, 2020 | Aug 8, 2020 | **$127.45** |
| H-4 | TANGKULA bathroom cabinet (Packet 11) | 112-9807502-7441813 | Sep 11, 2018 | Oct 5, 2018 | **$49.99** |
| H-5 | JML Microfiber Beach Towels 2-pack (Packet 20) | 114-8697013-4761068 | Nov 28, 2021 | Dec 2, 2021 / Jan 8, 2022 (two unrefunded returns on this order) | **$26.45** (per-item; Nov 16's $291.72 was the 8-item order total) |
| H-6 | AG-LITE garden hose (Packet 25) | 112-6039448-5482601 | Sep 21, 2023 | Oct 15, 2023 | **$26.69** (DSAR corrects the "$0.00 order" scare — $24.21 + $2.48 was actually paid) |
| H-7 | AmeriLuck mini humidifiers 2-pack (Packet 23) | 114-8874903-3343407 | Jun 23, 2021 | Jul 23, 2021 | **$16.32** |
| H-8 | Rollicking Piano Bar Songbook (Packet 13) | 113-1320461-0319451 | Oct 28, 2019 | Nov 9, 2019 | **$8.22** (DSAR corrects "$0.00" — $8.22 was paid) |

**Confirmed subtotal: $812.69.** For every row: Returns Status shows the return
with amount "No Refund" and **no Refund Details row exists for the order**.

### Confirmed with an attribution flag (refund absence certain; which item on a multi-item order rests on elimination/banner)

| # | Item | Order # | Purchased | Return | Amount | Flag |
|---|---|---|---|---|---|---|
| H-9 | Facial Brush CLSEVXY (Packet 10) | 114-0203790-6075473 | Oct 7, 2018 | Oct 11, 2018 | **$17.59** | The order's other item drew the order's only refund ($11.04, Nov 27, 2018); the Nov 16 order-page banner attached "Return started" to the facial brush. If the $11.04 was instead the brush's refund, the claim becomes a $6.55 short-refund. |
| H-10 | French Suites sheet music (Packet 18) | 113-1213366-4617051 | Mar 25, 2020 | Mar 27, 2020 | **$10.61** (per-item; Nov 16's $28.26 was the 2-item order total) | The order's only refund ($17.65, May 9, 2020) exactly equals the sibling book (Anticancer) — by elimination the unrefunded return is the French Suites. |
| H-11 | Amazfit Bip U smartwatch (Packet 22) | 113-5570317-4453030 | Jul 11, 2021 | Jul 15/23, 2021 | **$56.14** | Both sibling items (Pilot pens) show refunds; the watch is the return with "No Refund". Nov 16 banner attribution for this order was already "weaker". |
| H-12 | Car Trunk Organizer — ONE of 2 units (Packet 24) | 114-5819357-4901047 | Jun 23, 2021 | Jun 26, 2021 | **$15.51** | Organizer was qty 2 ($31.02). Refunds on the order ($12.33, $15.51, $10.10) cover the window shade and one organizer unit; one unit has no matching refund. Nov 16's $63.39 was the 4-item order total. |

**Flagged subtotal: $99.85.**

### Transferred from Gustavo's list

### H-13. "Upgarded" Foldable 3-in-1 Wireless Charger — $46.85
- **Order #:** **114-2267597-8358633 — on HIỂN ANH'S account** (DSAR). The Nov 16 run carried this as Gustavo's Part 2 item because the return mail sat in the merged mailbox; the order of record is hers, so it belongs on **her amendment**.
- **Purchase:** Dec 27, 2024 — $49.99 + $4.36 tax − $7.50 promo = **$46.85**
- **Return:** created Jan 12, 2025 (Returns Status, auth DKvSW1L5RRMA, "Defective", amount "No Refund"). **No Refund Details rows for this order.**
- **Attestation:** RETURNED (Gustavo, 2026-11-23 — he handled this return). **Claim: $46.85.**

## Hiển Anh — REMOVED by the DSAR (do NOT claim)

- **C202 Mock Neck Turtleneck (Packet 7) — REFUNDED IN FULL.** Order 113-9212696-1761043: Refund Details shows **$27.17 Completed Dec 28, 2025** — the top of the expected $23.09–$27.17 range, i.e. the full item value ($28.99 + $2.53 tax − $4.35 promo) with **no return fee deducted**. The sibling SAVALOS socks were also refunded ($16.53, Dec 28, 2025). Receivable Closed, no charge. This was also the control test: the refund is exactly where the method says it should be.
- **Net Slit Pots (Packet 12) — REFUNDED.** Order 114-1483928-3529046: **$12.22 account-adjustment refund, Jun 2, 2018** = full item price. (The return-channel record still says "No Refund"; the money came back as an adjustment.)
- **Fairfield Poly-Fil 20 lb (Packet 15) — REFUNDED.** Order 114-5613030-9306664: **$71.16 refund, Jan 30, 2021** = the Poly-Fil's exact per-item total. (Nov 16's $180.19 was the 3-item order total.)
- **Yootech wireless charger stand (Packet 16) — REFUNDED.** Order 113-4881334-6005066: **$13.48 refund, Jan 29, 2021** = the stand's exact per-item total. (Nov 16's $25.44 was the order total.)

## Hiển Anh — UNRESOLVED (not in totals)

- **Acacia Wood Cutting Board (Packet 21)** — order 114-7097845-7029023 (purchased Nov 27, 2021). DSAR per-item price is **$46.28** (Nov 16's $102.04 matches nothing in DSAR). The order shows several returns (Dec 5, 2021 – Jan 16, 2022) with "No Refund" plus one $27.97 "Item shipped late" credit (Jan 18, 2022) that matches no item. DSAR cannot establish that the board itself was the unrefunded return. **Needs Hiển Anh's word on which item(s) on this order went back.**

## Hiển Anh totals
| Section | Amount |
|---|---|
| Part 2 confirmed (H-1…H-8) | **$812.69** |
| Part 2 confirmed-with-flag (H-9…H-12) | **$99.85** |
| Transferred (H-13 Upgarded) | **$46.85** |
| **Amendment total** | **$959.39** |

---

# PART III — NEW candidates the DSAR reveals (Nov 16 missed these; NONE are in the totals)

These have DSAR evidence of a return with no (or a reversed) refund, but **no
attestation** — Hiển Anh's 2026-11-23 attestation covered only the 16 packets
shown to her. They can be added to her amendment only after she confirms the
items were actually sent back.

## N-1. Hiển Anh — returns with no refund, single-item attributable ($606.68)
| Item | Order # | Purchased | Return | Amount |
|---|---|---|---|---|
| Apple AirPods Pro | 114-3454166-7940216 | Feb 16, 2022 | **Three** return authorizations (Feb 19, Feb 20, Mar 22, 2022), all "No Refund"; zero refunds on the order | $192.92 |
| Sony WHCH710N headphones | 113-7395990-5135418 | Dec 2, 2021 | Dec 2021 | $86.00 |
| meross Smart Garage Door Opener | 113-4844051-3711460 | Jun 8, 2024 | Jul 10, 2024 | $51.84 |
| Echo Dot (4th Gen) | 114-3399613-8954623 | Jan 16, 2022 | Jan 31, 2022 | $48.59 |
| ICOOKPOT Electric Kettle | 113-6781473-6857014 | Aug 28, 2020 | Sep 24, 2020 | $47.79 |
| Redragon Mechanical Keyboard | 112-4644641-6302653 | Oct 22, 2023 | Oct 2023 | $32.79 |
| MORNYRAY Car Cover | 113-0846415-0250641 | Jun 27, 2022 | Jul 11, 2022 | $29.98 |
| Disposable Food Gloves (long cuff) | 113-4458148-1258608 | Dec 15, 2020 | Jan 4, 2021 | $28.68 |
| Yoofoss Baby Sleep Sack | 111-9467778-7645033 | Nov 2, 2023 | Jan 28, 2024 | $26.66 |
| Scar Remover Gel | 113-8512395-5824203 | Jan 25, 2022 | Feb 24, 2022 | $26.23 |
| Pure Body Naturals Mud Mask | 113-3564673-5200218 | Jan 25, 2022 | Feb 11, 2022 | $14.72 |
| Hot/Cold Plush Breast Gel Packs | 114-2466386-6633839 | Jul 12, 2023 | Jul 27, 2023 | $10.57 |
| Cocokind Turmeric Spot Treatment | 113-4911270-9395440 | Jan 25, 2022 | Feb 24, 2022 | $9.91 |

## N-2. Hiển Anh — returns with no refund, item attribution impossible from DSAR (multi-item orders)
- Order 111-5860530-7100251 (Jul 17, 2019) — items $5.82 / $9.95 / $13.29; one unrefunded return.
- Order 113-6946546-9275405 (Dec 9, 2021) — four items $6.16–$19.53; unrefunded return(s).
- Order 114-1844873-7870647 (Feb 12, 2023) — Ninja HB152 blender $186.32 + three books; one unrefunded return.
- Order 114-8697013-4761068 (the H-5 towels order) carries a **second** unrefunded return beyond the towels — item unknown.

## N-3. Hiển Anh — possible re-charges (advance refund, receivable Expired, ChargeSuccess; no re-refund in DSAR)
Cleaner set (single refund event, charge flag, nothing after): **HÖLM strainer set $22.04** (order 113-5194642-9477063, refund Apr 12, 2021) · **Magnetic chore chart $22.04** (order 113-9858436-3418610, refund Apr 12, 2021) · **Adhesive wall hooks $12.89** (order 113-9143827-4125830, refund Jan 29, 2022). Subtotal $56.97.
Uncertain set (same flags, tangled chronology): mattress protectors $10.50 + $18.73 (order 113-6362450-6296216, Oct 2022) · reusable notebooks $15.39 + $17.53 (order 114-0676927-0325865, Mar 2021) · Arctix/Fitbit order $15.50 + $19.99 (order 112-2006584-8409052, 2018) · duvet-cover order $8.62 (order 111-8658441-9980221, 2022).
DSAR cannot date or finally count these charges — corroboration needs her card statements / a Transactions pull, plus her attestation that the items were in fact returned.
- **Not a candidate:** BailiBatt power station $138.71 (order 113-7674913-3239429) shows the full cycle in DSAR — advance refund Apr 29, 2024, charge on the expired receivable, then a **re-refund Jun 19, 2024**. Net refunded; no loss.

## N-4. Fee-sized shortfalls (noted, not claimed)
Both DSARs show many refunds a few dollars under the item total (e.g. Gustavo:
SAMMART laundry basket −$5.96, T-fal cookware −$6.99, A1 windshield shade
−$3.25) and many exact-half refunds that are multi-unit partial returns.
These read as return-shipping/restocking deductions and partial-unit returns,
not incorrect refunds; they are not packeted. The Nov 16 SHORT-REFUND count of
0 was a measurement gap; with DSAR the measurable shortfalls are fee-sized.

---

# PART IV — Contradictions & open questions

## Hiển Anh's page pass RECEIVED + RECONCILED (2026-11-29 00:37)
Her summary (via Gustavo): 17 items, $454.96 — arithmetic verified.
DSAR cross-check of every multi-item order she touched:
- Acacia order 114-7097845-7029023: THREE distinct No-Refund return
  contracts (the $27.97 Refund Details row is a late-shipment credit,
  Jan 18 2022, NOT an item refund). Her 2 checks (board $46.28 +
  Baffect set $31.96) fit inside 3 unrefunded returns — BOTH HOLD.
- Swim order 111-5860530-7100251: one No-Refund return shipment; she
  attested BOTH swim caps ($5.82 + $13.29, drill brush not checked).
  Item split is attestation-based (DSAR cannot split it) — claimed.
- Kitchen order: 1 No-Refund return; she checked only spatulas $6.16. HOLDS.
- Ninja order: 1 No-Refund return; she checked the BOOK $9.94, NOT the
  $186.32 blender. HOLDS (her word governs).
- Towels order: 2 No-Refund contracts = towels (already in base) + her
  check, the pet fountain $20.09. HOLDS.
- Section D: she confirmed French Suites $10.61, Amazfit $56.14, trunk
  organizer $15.51 (all already inside the $959.39 — no change), but
  did NOT check the CLSEVXY facial brush $17.59 → NOT attested →
  REMOVED from the base.
- RESOLVED 2026-11-29 (Gustavo): the two big unchecked Section A
  items are affirmatively NOT returned, not merely unattested —
  meross garage opener $51.84 is Gustavo's own purchase (bought on
  her account) and he knows it was not returned; the Echo Dot $48.59
  is still in the house (he has seen it around). Both are permanently
  OUT; no Gmail search needed for them. Her amendment stays $1,314.50.
- Section A checks (all hold): Sony $86.00, kettle $47.79, car cover
  $29.98, gloves $28.68, scar gel $26.23, gel packs $10.57, Cocokind
  $9.91 = $239.16. She left meross $51.84, Echo Dot $48.59, Redragon
  $32.79, sleep sack $26.66, mud mask $14.72 unchecked ($174.62 stays
  out). Credibility note: she skipped the two biggest items on the
  page (Roomba $192.16, blender $186.32) and 4 of 5 small consumables
  she did check were affirmed selectively (mud mask skipped) — a
  discriminating pass, not blanket-checking.
**HER FINAL AMENDMENT: $959.39 − $17.59 + $372.70 = $1,314.50**
($372.70 = A $239.16 + B $78.24 + C $55.30; her $454.96 summary minus
the $82.26 already inside the base.) Card statements ($56.97) still
open and off the critical path.

## Payment method per order — DSAR HAS it (2026-11-28)
The DSAR Order History.csv "Payment Method Type" column gives issuer +
last 4 digits for every order (both accounts). Hiển Anh's cards: Visa
1891 (846 rows, dominant), Visa 2459 (448), Visa 7908 (141), Discover
2972 (124), Visa 1120 (41), plus Visa 2265 / 7842 / 7567 / 2053 / 9686,
MasterCard 9865 / 6895; 120 rows "Not Available". Flagged re-charge
clean set: HÖLM strainer order 113-5194642-9477063 ($22.04, Apr 1 2021)
= Visa 1891; chore chart order 113-9858436-3418610 ($22.04, Apr 1 2021)
= Gift Card + Visa 1891; wall hooks order 113-9143827-4125830 ($12.89,
Jan 1 2022) = Visa 2265. So the statement hunt narrows to: Visa 1891
statements Apr–Jun 2021 (both $22.04s) + Visa 2265 Feb–Apr 2022
($12.89). Caveat: this is the purchase card; a retrocharge would hit
the same card (refunds return to original payment method), but the
DSAR does not name the refund-destination card separately, and it does
not say which bank issues each last-4 — she matches those herself.

## AirPods clarification (Hiển Anh via Gustavo, 2026-11-28 — DSAR recheck)
Hiển Anh says she returned one pair of AirPods and kept another (different
models). Her DSAR shows THREE real AirPods pairs, and the dispositions are
now fully settled:
- **AirPods Pro, order 114-3454166-7940216, $192.92 (bought Feb 16, 2022)
  — RETURNED, NEVER REFUNDED.** Three return authorizations (Feb 19,
  Feb 20, Mar 22, 2022; UPS pickup/dropoff; "Ordered wrong style/size/
  color" / "Different from website description"), zero Refund Details
  rows. This is the claim — it stands, and it matches her memory of the
  returned pair.
- **AirPods (3rd Generation), order 114-9910764-7137018, $124.02 (bought
  the SAME day, Feb 16, 2022) — REFUNDED IN FULL.** Refund Details:
  $124.02 Completed May 2, 2022, reason "Shipping address is
  undeliverable". The pair never reached her; not a kept pair, not a
  claim.
- **AirPods (2nd Generation), order 112-8830998-6108247, $95.61 (bought
  Feb 6, 2024) — RETURNED AND REFUNDED IN FULL** ($95.61 Completed
  Feb 26, 2024; "No longer needed/wanted"). Not a claim.
- RESOLVED 2026-11-28 23:43 (serial proof): the pair she KEPT **is**
  the Amazon Pro pair. Gustavo photographed the case lid: Serial
  H1CGVV551059, Model A2190 (AirPods Pro 1st gen case) — an EXACT
  match to the DSAR "Item Serial Number" recorded for order
  114-3454166-7940216. So the Pro was never actually returned: three
  return authorizations were created (Feb 19 / Feb 20 / Mar 22, 2022)
  but the return was never completed — same pattern as Gustavo's
  excluded trio (initiated, never sent). **The $192.92 AirPods Pro
  claim is DEAD and comes off N-1.** N-1 drops $606.68 → $413.76;
  household priced-but-not-claim-ready drops $845.26 → $652.34;
  webpage maximum drops $1,436.22 → $1,243.30. Her amendment-ready
  $959.39 is UNAFFECTED (the AirPods were never in it). The pair she
  remembers returning was most likely the Feb 2024 AirPods 2nd Gen
  (returned AND refunded) — nothing claimable either way.

## Contradictions (DSAR vs Nov 16 packets / attestations)
1. **Skechers GO Walk (Packet 4) was an exchange, not a missing refund** — the
   single biggest correction. Amount settled ($39.68) but claim removed.
2. **Utopia (Packet 8) was refunded $18.73 on Feb 23, 2026** and purchased
   Feb 16, 2026 — outside the window at both ends. Removed.
3. **KMOUK (Packet 5) was refunded $40.93 on Sep 3, 2021.** Removed.
4. **C202 (Packet 7) was refunded in full ($27.17, Dec 28, 2025)** — no fee
   deducted. Removed; also serves as the passed control test.
5. **Three of Hiển Anh's 16 were refunded after all:** Net Slit Pots ($12.22),
   Poly-Fil ($71.16), Yootech ($13.48). Her attestation stands (she did return
   them) — Amazon did pay, so there is nothing to claim.
6. **FirstPower was refunded in full ($22.04)** — the feared short-refund does
   not exist under Gustavo's own full-refund standard.
7. **"Upgarded" 3-in-1 sits on Hiển Anh's account** (order 114-2267597-8358633),
   not Gustavo's — moved to her amendment (H-13).
8. **Nov 16 order totals overstated several of the 16** (order totals were used
   as item prices): JML towels $291.72 → $26.45; trunk organizer $63.39 →
   $15.51 (one unit); French Suites $28.26 → $10.61; Poly-Fil $180.19 → $71.16;
   Yootech $25.44 → $13.48. Two "$0.00 orders" were scrape artifacts — real
   prices $8.22 (songbook) and $26.69 (hose).
9. **Echo Show 5's order is on Gustavo's own account** (112-6420317-1494618) —
   the Nov 16 caveat about the order living only in Hiển Anh's pull is moot.

## Open questions (need Gustavo / Hiển Anh)
1. **Skechers exchange:** does Gustavo accept the DSAR exchange record, or was
   the size-8 replacement (order 113-4378500-4953811) also returned? No DSAR
   return exists for it.
2. **NeoTech belts (G-7/G-8, $51.06):** PARTIALLY ANSWERED 2026-11-25
   18:03 CT — Gustavo: at least ONE belt went back for sure; for the
   second he asked to see the product picture first (Felix sent the
   NeoTech Care belt photo in the DSAR side chat 2026-11-25). Awaiting
   his word on belt #2. DSAR data decisions (Gustavo, 2026-11-25 23:16):
   ENCRYPT the two DSAR packages at rest = YES — Felix staged
   /home/felix/encrypt-dsar.sh on bruno-home (gpg AES256 symmetric,
   passphrase prompted in-terminal, never stored; bundle =
   /home/felix/amazon-dsar/amazon-dsar-bundle-2026-11-25.tar.gz.gpg);
   Gustavo runs it himself. DELETE non-filed evidence after the claim
   = NO — "don't delete anything, just keep encrypted in the lake."
   Skechers (Q1): ACCEPTED the exchange record
   2026-11-25 — claim stays dead, closed ("may have ended up with my
   mom"). Hiển Anh attestation page: requested by Gustavo 2026-11-25 —
   webpage with photos/values/details + live total + card-statement
   section at the end (artifact: amazon-returns-review-for-hien-anh).
   principle, before including on his form.
3. **Acacia board (Packet 21, $46.28):** which item(s) on order
   114-7097845-7029023 were returned unrefunded? DSAR cannot attribute.
4. **Facial brush (H-9):** claim is $17.59 on banner attribution; if the $11.04
   refund on that order was the brush's, it becomes a $6.55 short-refund.
5. **New candidates (Part III, ~$663+ identified):** Hiển Anh has not attested
   any of them. The AirPods Pro ($192.92, three failed return authorizations,
   zero refunds) is the standout if she confirms she sent them back.
6. **Dr. Elsey's litter ($29.07, his account):** DSAR confirms no refund; the
   only blocker remains Gustavo's uncertainty that it was returned.
7. **Re-charge flags on her account (N-3):** DSAR flags the charges but cannot
   date them; her card statements would settle them. Not filed without that.

---

# PART V — Totals summary

| Claim | Part 1 (re-charges) | Part 2 (no refund) | Total |
|---|---|---|---|
| **Gustavo** (AMZC106992716, unfiled) | $106.88 | $34.48 | **$141.36** |
| Gustavo optional add-on (NeoTech ×2, unconfirmed) | — | +$51.06 | $192.42 |
| **Hiển Anh** (AMZC101027094, amendment) | — | $959.39 | **$959.39** |
| **Household claim-ready** | | | **$1,100.75** |
| Identified but not claim-ready (Part III priced items + Acacia $46.28 + Dr. Elsey's $29.07) | | | $845.26 + unpriced multi-item returns (N-2), pending attestations/corroboration |

Removed by DSAR verification (would have been claimed or chased on Nov 16
evidence): Skechers $39.68 (exchange), Utopia $18.73 (refunded + out of
window), KMOUK $40.93, C202 $27.17, Net Pots $12.22, Poly-Fil $71.16,
Yootech $13.48, FirstPower $22.04 (full refund — no shortfall).

*Working files: `hidden_files/dsar-2026-11-25/` (DSAR CSVs as downloaded,
analysis scripts explore.py / gustavo1.py / gustavo2.py / gustavo3.py /
sweep.py / final_checks.py, outputs ha_out.txt / sweep_out.txt).*

---

# FILING STATUS — 2026-11-30 (morning)

## Portal behavior discovered (both claims)
- The claim portal's "Returns You May Contest" chart data is unstable. For Gustavo's claim (AMZC106992716), the very first login (2026-11-29 23:54 CT) showed his 7 packet items + a $19.97 sunshade row + an Echo Dot 5th Gen $29.99 row (order 113-4105238-3618263). Every later load (12+, two browsers, before/after a form Reset) served only 9 partial-refund rows; CSV exports of the chart (2026-11-30) are byte-identical and contain NONE of the 7. The 7 could not be claimed online; a partial-only submission was deliberately NOT made (forfeiture risk).
- Echo Dot $29.99 row: order exists in NEITHER DSAR; no Oct-2024 Echo purchase in either account; the 4 Dots live on the home network (Blue, Living Room, Pink/Leo's, Bath via HA Alexa roster) are exactly the 3 kept Jul-2023 5th Gens + Hien Anh's 4th Gen. DECIDED OUT (Gustavo, 2026-11-30).
- Sunshades order 112-5989874-6859424: Gustavo confirmed he returned it. DSAR: paid $17.94, refunded $14.69 (Sep 20, 2023); claimable = the $3.25 withheld (portal partial-refund row), NOT the $19.97 row.

## Gustavo — $171.16, PAPER filing
- Online route exhausted (see above). Paper Claim Form filled + verified by subagent 2026-11-30: files/paper-claim-form-gustavo-filled.pdf (official form + 2-page Schedule of Returns, all 8 items, paper check marked, signature/date blank), files/paper-claim-form-blank.pdf, files/paper-claim-form-gustavo-items.pdf. Mailing address per the form itself: Amazon Return Policy Litigation, Attn: Claim Forms, PO Box 10, East Brunswick, NJ 08816-9998, postmarked by Dec 1, 2026.
- PRINTED 2026-11-30 ~05:54 CT: full 7-page packet sent to the Canon MFP via thanglong CUPS queue "canon" (IPP job 9, accepted, state job-printing; CUPS slow to connect to printer — physical completion to be confirmed by Gustavo). #10 envelope PDF prepared: files/envelope-administrator-no10.pdf (he feeds/prints envelopes himself). Gustavo mails it himself today (Nov 30).
- Administrator email SENT 2026-11-30 05:52 CT from gustavo@aylons.com to info@ReturnSettlement.com (Gmail id 1a22c4c608a5361b): documents the vanished-items portal problem, lists all 8 items + proof of tender, states paper form mailed Nov 30. Auto-acknowledgment received: request #3179932 (msg 1a22c4c97feaf5dd, 11:52:24 UTC).

## Hien Anh — amendment, $1,314.50 total design
- Portal reality: only 8 of the 26 items exist in her contest chart ($279.88): Ring Fit $127.45, Acacia board $46.28, AG-LITE $26.69, towels $26.45, trunk organizer $15.51, humidifiers $16.32, French Suites $10.61, gel packs $10.57. DECIDED (Gustavo, 2026-11-30): submit the 8 online (Zelle kept from original submission; the 3 retrocharge rows $56.97 left UNCHECKED per his earlier NO), and email the Administrator about the other 18 ($1,034.62).
- Administrator email SENT 2026-11-30 ~05:44 CT from gustavo@aylons.com (Gmail id 1a22c45be19fe799): all 18 items with order numbers, DSAR basis, attestation, request to add to AMZC101027094. Auto-acknowledgment: request #3179922 (msg 1a22c460128c49b7, 11:45:12 UTC).
- Online submission of the 8: IN PROGRESS 2026-11-30 morning (browser session lost the first preparation in a restart; re-login via Secure Vault saved login + emailed one-time code; a duplicate cloud session was closed to avoid double submission). Confirmation pending.
- Her original Oct 3 submission also carries $376.74 of automatic-payment (no-action) rows, untouched.

## Hien Anh — amendment SUBMITTED + CONFIRMED (2026-11-30 06:05 CT)
Portal confirmation verbatim: "Your submission has been received." — Submission ID AMZC101027094; form now read-only. The 8 contest items were claimed with perjury attestations checked (verified on the confirmation page), total $279.88: Ring Fit $127.45, Acacia board $46.28, AG-LITE $26.69, towels $26.45, trunk organizer $15.51, humidifiers $16.32, French Suites $10.61, gel packs $10.57. NO proof-of-tender upload was required — attestations alone sufficed. Retrocharge rows left unchecked; Zelle payment kept; Confirm Email filled (Amazon-ha@aylons.com); signature corrected to "Hien Anh Nguyen Bruno" (signature date remains the original 10/03/2026, a disabled field). The other 18 items ride on the Administrator email (request #3179922). Her claim total as designed: $279.88 contested + $1,034.62 via Administrator + $376.74 automatic rows from the original submission.
