# PROCUREMENT AUDIT vs vFINAL (2026-10-31) — Mudroom Enclosure

*Felix audit, 2026-10-31 evening. Baseline audited against: Gustavo's vFINAL (2026-10-31). Cart state audited: Menards order 78030087 (CLYB60860 + CLYB60859, both READY for pickup), Lowe's Brickyard locker order (READY), Home Depot leg (links sent — PLACEMENT NOT CONFIRMED), ENG-7-gated later buy (FRP roof sheets + portal straps). Companion docs: merged-baseline-spec-2026-10-31.md, actual-bom-to-buy-2026-10-31.md, changes-and-gemini-rfc-2026-10-31.md.*

## 1. PASS / DIFF table

### Framing lumber
| vFINAL line | Cart state | Verdict |
|---|---|---|
| 2×6 PT ×2 (LG, BM; FB 644 from offcut — 2438−1760 = 678 ≥ 644 ✓) | Menards 1111024 ×2, in CLYB60860 | **PASS** |
| 2×4 PT ×9 (RP×2, FP×2, P5, RF×4 w/ ST/SB nested) | Menards 1110818 ×**11**, in CLYB60860 | **DIFF +2 boards (+$10.50)** — merged cut list carried FB as a 2×4 + 1 spare; vFINAL nests FB in the 2×6 offcut, so 9 is the true need. Boards are bought and returnable. |
| 1×4 PT ×10 or 11 (see Catch A) | HD leg: WeatherShield 253915 ×**11** @ $5.18 | **PASS on count (11)** — but the HD leg's placement is **unconfirmed** |

### Cladding
| vFINAL line | Cart state | Verdict |
|---|---|---|
| FRP ×6 + 1 returnable contingency | 3 wall sheets bought (FiberLite 1592818, in CLYB60859); 3 roof + 1 contingency held for ENG-7 buy | **PASS** (staged exactly as planned; roof/contingency gated on ENG-7) |
| Steel **29-ga** ×3 (2 North + 1 kick sheet) | HD leg: Gibraltar 13513 ×3 @ $19.98 — **31-ga** | **DIFF — gauge.** 29-ga exterior corrugated is unobtainable at Menards/HD/Lowe's (Menards sells no exterior corrugated; HD/Lowe's corrugated = 31-ga). Only 29-ga path ≈ $39.98/sheet ribbed Galvalume (different profile) = +$20/sheet. Owner decision (also Gemini RFC Q3). |

### Hardware & fasteners
| vFINAL line | Cart state | Verdict |
|---|---|---|
| Ledger screws 5/16"×5" ×8 | Grip Fast 2303954 ×12 singles | **PASS** (+4 spares) |
| EMT 3/4"×10' ×1 | Wheatland 3651346 ×1 | **PASS** |
| Fender washers 5/16"×1¼" ×16 | Midwest 2011217, 8 packs × 2 = 16 | **PASS qty** — zinc-plated, not hot-dip (accepted substitution: sheltered behind siding, bedded in sealant) |
| Sister screws 5/16"×4" ×24 | Grip Fast 2303953 ×25 singles | **PASS** (+1 spare) |
| Hurricane ties RT7A-TZ ×8 | MiTek 2273467 ×8 | **PASS** |
| Framing angles MPA1-TZ ×4 | MiTek 2271788 ×**2** (Clybourn stock short) | **DIFF −2 (+$2.90 to source)** — needed before Evening 2; Simpson A35Z is the vFINAL-named equivalent |
| Portal straps MSTA24-TZ ×2 [ENG-7] | Not bought | **PASS-as-planned** — held with the roof buy pending ENG-7 |
| Connector screws 2 boxes (need ≈132–148) | LumberLok 2272441 ×2 boxes (200 ct) | **PASS count** — length 1-3/8", not 1½" (accepted substitution: MiTek's standard screw for these connectors) |
| EPDM #10×1½" ~100 ct | Lowe's Union 131380 ×100 ct — in locker, READY | **PASS** |
| EPDM #10×2" ~100 ct | Menards Teks Elite 2328143 ×**80 ct**, delivery ~Nov 2 | **PASS with note** — 80 ct nominal; combined EPDM pool = 180 across both lengths |
| Galvanized Z-flashing 10 ft | Pro-Steel Style-D drip edge 1571360, galv, 10 ft | **PASS** (accepted substitution: true galv Z unobtainable; aluminum rejected for ACQ corrosion) |
| Closure strips, 4 purlin rows | Wave Foam 1594401 ×1 pack = five 36" strips = **15 ft** | **DIFF — short.** 4 rows × ~1760–1980 mm ≈ 23–26 ft needed. **+1 pack (+$7.99)** → 30 ft |
| Foam tape (closed-cell) ×1 | M-D Camper Seal 4366440, 30 ft | **PASS** |
| Sealant OSI QUAD Max ×1 | 5639516 ×1 | **PASS** |
| Vinyl J-channel 10 ft ×1 | ABTCO 1461509 ×1, special order | **PASS qty** — arrives ~Nov 14, retrofittable, does not gate the build |
| Nylon hole plugs (8 per merged spec) | Midwest 2000107, 2 packs × 6 = 12, delivery ~Nov 6 | **PASS qty** (timing note only) |
| CS16 coil strap ×0 | None bought | **PASS** |

### Baseline lines in the cart but not enumerated in vFINAL §1 (all present)
PT end-cut preservative (Woodlife 5539991 ×1) · 2× 4" galv T-hinges (2250323) · pneumatic closer + latch kit (4310180, delivery ~Nov 2) · #9×3" deck screws ~140 ct (2303421 ×2 lb) · #8×2" SPAX ~140 ct (2302162 ×1 lb).

## 2. Catch A — the three 702 mm door rails (DR-1..3)

**Catch CONFIRMED.** PU cuts (1860 mm) leave 578 mm offcuts; 578 < 702, so no DR rail can come from a PU board. **The cart already solves it: the HD leg carries 11× 1×4, not 10.** Board #11 cuts DR×3: 3 × 702 = 2106 ≤ 2438 ✓ (332 mm scrap).
**Price impact: $0** against the current plan — the 11th board ($5.18) is already inside the $116.92 HD leg. A 10-board variant would save $5.18 and break the door; do not downgrade.
**One condition:** the HD leg's placement is still unconfirmed. When placed, it must be 11 boards.

## 3. Catch B — the third 902 mm kick panel

**Catch CONFIRMED.** One 2438 mm sheet yields 2 × 902 = 1804 mm + 634 mm remainder < 902. Steel sheet #3 cannot produce all three kick panels. (The merged baseline §3 text claiming 3-from-1 is arithmetically wrong and is corrected by this audit.)

- **Option (a) — FRP roof offcut:** each roof sheet cut 2438 → 1536 leaves an exact 902 mm offcut; use one as the South-Front lower kick. **$0.** Cons: FRP is the most impact-brittle panel in the build placed at shin height; a translucent patch in an all-steel lower band; consumes roof-offcut stock; silently depends on the ENG-7 FRP roof proceeding.
- **Option (b) — 4th steel sheet, drop the contingency FRP (RECOMMENDED):** HD leg 3 → 4 steel sheets (**+$19.98**); the ENG-7 later buy drops the +1 contingency FRP (**−$23.99**). **Net across the whole procurement: −$4.01.** All-steel lower band, walls decoupled from the roof decision, and sheet #4 leaves a 1536 mm remainder as repair stock. Cost of the choice: the contingency FRP was also miscut insurance for the wall uppers — dropping it accepts that risk (sheets are re-orderable at $23.99 if a wall cut goes wrong).

## 4. Recommended fix list (all deltas pretax)

1. Closure strips +1 pack (Menards 1594401) — **+$7.99**
2. MPA1-TZ +2 (Menards 2271788 or Simpson A35Z equivalent) — **+$2.90**
3. Steel sheet #4 (HD Gibraltar 13513) — **+$19.98** [Catch B-b]
4. Drop +1 contingency FRP from the ENG-7 later buy — **−$23.99** [Catch B-b]
5. Optional: return 1–2 surplus 2×4 after framing — **−$5.25 / −$10.50**
**Net recommended change: +$6.88** (before the optional 2×4 return).

## 5. FINAL LOCKED SHOPPING LIST (post-audit)

### Menards Clybourn — ORDERED, ready (order 78030087; CLYB60860 + CLYB60859; $480.47 paid incl. fees/tax; 11% rebate ≈ $43.27 on $393.32 merch, mail-in pending)
2×6 PT 1111024 ×2 · 2×4 PT 1110818 ×11 · FiberLite FRP wall 1592818 ×3 · RT7A-TZ 2273467 ×8 · MPA1-TZ 2271788 ×2 · LumberLok 2272441 ×2 boxes · 5/16×5" 2303954 ×12 · 5/16×4" 2303953 ×25 · #9×3" deck 2303421 ×2 lb · SPAX #8×2" 2302162 ×1 lb · Teks #10×2" EPDM 2328143 ×1 (delivery ~Nov 2) · fender washers 2011217 ×8 packs · EMT 3651346 ×1 · drip edge 1571360 ×1 · foam tape 4366440 ×1 · QUAD Max 5639516 ×1 · closure strips 1594401 ×1 · J-channel 1461509 ×1 (special order ~Nov 14) · hole plugs 2000107 ×2 packs (delivery ~Nov 6) · CopperCoat 5539991 ×1 · T-hinges 2250323 ×2 · closer/latch kit 4310180 ×1 (delivery ~Nov 2)

### Menards — ADD (small run)
Closure strips 1594401 ×1 pack (+$7.99) · MPA1-TZ 2271788 ×2 if restocked (+$2.90)

### Lowe's Brickyard — ORDERED, in locker (held to Nov 7)
Union #10×1½" EPDM screws 131380 ×1 box (100 ct) — $16.98 + tax

### Home Depot — TO PLACE (confirm placement; $136.90 pretax with fix #3)
1×4×8' GC PT WeatherShield 253915 ×**11** @ $5.18 = $56.98 · Gibraltar corrugated galv steel 13513 ×**4** @ $19.98 = $79.92

### ENG-7-gated later buy (do NOT buy until sign-off; ≈ $76–78)
FiberLite FRP roof sheets 1592818 ×3 = $71.97 · MSTA24-TZ portal straps ×2 ≈ $4–6 · (contingency FRP sheet: DROPPED per Catch B-b)

### Open owner decisions
- Steel gauge: cart = 31-ga vs vFINAL 29-ga (see §1; +$20/sheet to force 29-ga ribbed Galvalume, different profile).
- Surplus 2×4 ×2: keep as spares or return after framing (−$10.50).
