# Sliding Acrylic Wall — Build Spec v1
Blue Room (shared home office), 4935 N Kenmore Ave, Chicago
Spec'd 2026-11-15 by Felix. Configuration chosen by Gustavo 2026-11-15: **two wide panels cut from 5×8 ft sheets**, ceiling-track bypass.
Grounding: ~/workspace/desk-screens/blue-room-grounding-2026-11-14.md

## 1. Basis (all grounded, not assumed)
- Span (wall-to-wall across the room's 2.45 m E–W depth): **2.45 m (96.5 in)** — laser-consistent in toam floorplan.org (VPS) + E–W stack cross-check
- Ceiling height: **~2.40 m (94.5 in)** — Gustavo's own figure to Gemini (Jul 2026) + bathroom tile course count (2 × 121.9 cm) + blue-room door-ratio photos (band 2.3–2.45 m). The toam 2.70 m figure was an unmeasured assumption and is NOT used.
- Wall line: across the 2.45 m depth, somewhere along the 4.49 m N–S axis — **exact position still open** (depends on the new desk arrangement, not yet photographed; see §7)
- Material basis: cast/extruded acrylic, Plaskolite OPTIX data: STC ~25 at 10 mm. Realistic in-room result with the seal package in §4: roughly 12–18 dB at the far desk, on top of source control (close mic / low voice). This is a barrier, not a booth — room reflections remain the ceiling on performance.

## 2. Panels
| Item | Value |
|---|---|
| Count | 2, bypass (slide past each other, stack to one side) |
| Finished width (each) | **128.5 cm (50.6 in)** → coverage 2 × 128.5 − 12 cm overlap = 245 cm = full span |
| Overlap at meeting | **12 cm** (≥10 cm per Gustavo's Jan 2026 Gemini design) |
| Finished height (nominal) | **233.5 cm (91.9 in)** — DO NOT cut to this number blind; see cut rule below |
| Thickness | **3/8 in (9.5 mm)** acrylic |
| Weight (each) | **~34 kg (75 lb)** at 128.5 × 233.5 cm — half the 150 lb/panel hardware rating |
| Stock | One panel per 60 × 96 in sheet. Margins: 23.9 cm width, ~10 cm height. Offcuts (a ~24 × 244 cm strip per sheet) are kept for seal mock-ups / test fits |
| Finish | Frosted (see §5) — clear reads as a sneeze guard; frosted reads as architecture and hides the overlap line |

**Height cut rule (final, on site):** panel height = measured ceiling height − track/hanger drop − 12 mm floor clearance. The Johnson hanger stack drops the panel top ~45–60 mm below the ceiling (adjustable ±~10 mm). At a 2,400 mm ceiling that lands at ~2,330–2,345 mm. Measure the ceiling at the wall line (tape, 2 min — confirms the 2.4 m working figure), mount the track first, hang a hanger, measure the real drop, THEN cut height. Width can be cut immediately; height waits for the track.

**Why 3/8 in and not 1/2 in:** 1/2 in buys ~1 dB (STC 26 vs 25) for +11 kg per panel (100 lb vs 75 lb), +$179/sheet at ePlastics ($657.38 vs $478.63), and noticeably heavier one-handed sliding mid-call. Not worth it. Why not 1/4 in: drums/resonates in the speech band and flexes at this size — rejected in the Nov 13 research.

## 3. Hardware — track and hanging
- **Johnson Hardware 111SD 96 in 2-door bypass set (model 111962DR)** — heavy-duty aluminum box track + tricycle hangers, rated **150 lb per door** (our panels: 75 lb → 2× margin), doors 3/4 in or thicker, up to 150 lb. Set includes floor guides (no floor track — guides only, per the no-floor-track requirement).
  - Price: **~$140** (Capital One Shopping listing for the 111962DR 2-door set, checked 2026-11-15). Cross-checks: the same series' 72 in 2-door set is $132.24 at Home Depot (page JSON-LD, Nov 2026) and the 96 in 4-door set (111964DR) is $178.25 at Home Depot — so budget **$140–180** for the track set.
  - Track length 96 in vs span 96.5 in: the ~1 cm total shortfall disappears into the two end jamb seals (§4). Do not butt two track pieces.
- **Top rail (required, not cosmetic):** the 111SD hangers are made for doors ≥3/4 in thick; a 3/8 in panel alone can't take them properly. Each panel gets a full-width aluminum top rail (rectangular tube or deep channel, ~25 mm face) bonded (VHB) + screwed along its top edge. The hanger plates bolt to the rail; the rail also stiffens the panel's top edge and gives the pelmet brushes a flat face to seal against. Slim matte black or clear-anodized finish.
- **Mounting:** track screws go UP into ceiling joists — no drywall anchors for a 68 kg moving load. **Check joist direction from the attic first** (the trap door is right there; the attic also hosts the return-hub project). If joists run N–S (expected — they span the 4.491 m townhouse width), the E–W track crosses ~6 of them: ideal. If they run parallel to the track, first screw a continuous backer (e.g. 19 mm plywood strip, painted) across the joists, then the track to the backer.
- **Pulls:** one slim edge pull per panel, operable from BOTH sides (the panels are the only door to the far end of the room when closed — egress rule from grounding). No lock, no latch.
- **Stacked-open clear opening:** ~245 − 128.5 ≈ **116 cm** — a generous doorway.

## 4. Seal package (this is where the dB are won or lost)
1. **Top slot — pelmet/valance both faces:** the ~5 cm band between panel top and ceiling (track + hangers) is a full-width flanking slot if left open. Cover it with a slim painted valance strip on BOTH faces, ceiling to just past the panel top (~10 cm deep), with brush pile inside bearing lightly on the panel faces. Panels slide under it; the slot never opens.
2. **Meeting overlap — astragal labyrinth:** the two panel planes sit ~30–40 mm apart on their track lanes, so brush alone can't bridge them. A slim aluminum angle (25 × 25 mm) is screwed to the leading edge of the front panel, lapping across the gap, carrying brush pile that wipes the rear panel's face. Overlap 12 cm + angle + brush = a labyrinth, no straight-through path.
3. **Bottom — brush sweep:** brush pile strip (~20 mm pile) screwed to each panel's bottom edge, pile just kissing the hardwood. Floor guides from the Johnson set keep the panels on line. No floor track, nothing to trip on, nothing screwed to the floor except the small guide blocks at the ends.
4. **End jambs:** brush pile in slim channel screwed to both side walls where the panel edges land. Absorbs the ~1 cm track shortfall and the panels' end gaps.
- Brush pile spec: self-adhesive pile weatherstrip, 9 mm backing × ~23 mm pile class (e.g. the 32.8 ft rolls sold for sliding-door sealing, **$29.99/roll** checked 2026-11-15). Total run needed ≈ overlap 2.4 m + jambs 4.8 m + bottoms 2.6 m + pelmet ~5 m ≈ 15 m → **2 rolls** with margin.

## 5. Frost — two routes, pick one at order time
- **Route A (preferred): frosted cast sheet from the fabricator quote** — Petersen Brothers (below) stocks/distributes frosted cast acrylic; price comes back in the same quote as cutting. Zero film labor, nothing to peel or bubble.
- **Route B: clear sheet + architectural frost film** — apply before hanging, while the panels are flat. Budget allowance **$100–150** for film for both panels (architectural-grade frost film, not the $7 craft rolls). Reeded/fluted-look films exist in the same class if the frosted look is too plain.
- Either way: frost the FULL panel, both panels the same product/lot.

## 6. Bill of materials and cost
| # | Item | Qty | Price basis | Line |
|---|---|---|---|---|
| 1 | Acrylic sheet 0.375 in × 60 × 96 in, clear | 2 | **$478.63 ea — ePlastics page-verified 2026-11-15** (qty 1–2 tier) | $957.26 |
| 2 | Johnson 111SD 96 in 2-door bypass set 111962DR | 1 | ~$140 listing (HD 4-door sibling $178.25) — budget | $140–180 |
| 3 | Brush pile weatherstrip, 32.8 ft rolls | 2 | $29.99 ea, checked 2026-11-15 | $59.98 |
| 4 | Aluminum: top rails ×2, astragal angle, jamb channels, valance strips + paint | lot | allowance | ~$110 |
| 5 | Edge pulls (both-sides operable) | 2 | allowance | ~$25 |
| 6 | Fasteners, VHB, joist screws, misc | lot | allowance | ~$20 |
| | **Core total (clear panels, excl. freight/film)** | | | **≈ $1,310–1,350** |
| 7 | Frost film (Route B only) | lot | allowance | +$100–150 |
| | Freight if ePlastics ships (60 × 96 in is oversize freight) | | NOT quoted — get it before ordering | +? |

**Cost honesty note:** this is above the Nov 13 rough $700–900 estimate. That estimate was built on 4×8 ft sheet pricing; the chosen two-wide-panel design needs one 5×8 sheet per panel at $478.63, and the sheets alone are $957. The track/seals/rails numbers held up; the sheet upgrade is the whole delta.

**Polycarbonate check (why acrylic):** 3/8 in polycarbonate at industrial distributors runs ~$1,048 for a 4×8 (MSC Direct, checked 2026-11-15) — roughly 2–3× acrylic for the same STC class. Its impact toughness buys nothing on a ceiling-hung interior panel. Acrylic stands.

## 7. Buy path (recommended order)
1. **Petersen Brothers Plastics, 2929 N Pulaski Rd, Chicago (773-286-5666)** — Chicago fabricator/distributor since 1943, ~7 km from home. Free pickup Mon–Fri 9–4; local delivery $40 + $40 full-sheet fee within 15 mi (we're inside that). They cut to size (±1/8 in standard; ask CNC for tighter), polish edges, and stock frosted cast — **one quote covers: 60 × 96 stock or cut panels at 128.5 cm width, frosted, edges polished.** Their online store only lists 48 × 96, so this is a quote request (main site / websales@petersenplastics.com), not a web order. Quote first — a cut-piece price may beat buying two full ePlastics sheets + freight, since we use ~85% of each sheet anyway.
2. **ePlastics (benchmark / fallback):** $478.63/sheet clear 0.375 × 60 × 96, page-verified. Get the freight quote in writing before treating this as the price — oversize freight can add $150+.
3. Track + seals + aluminum: Home Depot / Amazon class, no sourcing risk.

## 8. Install sequence
1. Tape-measure the ceiling AT THE WALL LINE (confirm 2.4 m) and mark the line (position per §9 once the desk layout is settled).
2. Attic check: joist direction + spacing over the line; plan screws/backer accordingly.
3. Mount track (and backer if needed). Verify level — a 75 lb panel finds every slope and self-slides.
4. Fit valance/pelmet strips both faces with inner brush.
5. Cut panels: width now; height per the cut rule in §2 after measuring the real hanger drop. Polish exposed edges (fabricator, or flame/sand at home).
6. Bond + screw top rails; bolt hangers; hang panels; set floor guides.
7. Fit astragal angle + brush, bottom sweeps, jamb seals.
8. Frost (Route B film goes on BEFORE hanging, panels flat).
9. Acceptance test: phone SPL app at her seat — same 20-second script, wall open vs closed, normal voice vs whisper + close mic. The wall should show a clear double-digit dB drop on the direct path; if it doesn't, the seals are leaking, not the slab.

## 9. Wall line — SET 2026-11-15 from Gustavo's photos of the new layout
New layout (PHOTO-VERIFIED 2026-11-15 by Felix's second read of photos 2 + 4, combined with Gustavo's confirmed facings — supersedes three earlier wrong reads): HIS standing desk wraps the NW corner — main run along the WEST wall (north end), return along the north wall under the slat panel (the panel is ON the north wall); he sits east of the desk and faces WEST (Gustavo, 2026-11-15 08:02). The small window is on the north wall, east of the panel, drawer unit under it. HER desk stands PERPENDICULAR to the WEST wall in the SOUTHERN portion, just south of the big west window/loveseat, and she faces NORTH (facing: Gustavo 07:59; southern placement: photos — his "northern portion" line was in the message he himself flagged as mixed up). Ear-to-ear ~3.2 m; neither desk faces the other; his voice fires west, perpendicular to the line to her seat. The couch (under the west window, between the desks) and round table (center-north) are LEAVING (Gustavo, 2026-11-15). SCHEMATIC: ~/workspace/desk-screens/blue-room-schematic-v1.png — drawn at Gustavo's request so layout corrections happen on the drawing.

**CONFIGURATION (2026-11-15):** Gustavo's standing mandate: any configuration may be proposed, including moving her desk, with HER COMFORT THE PRIORITY (she works in this room much more than he does). Felix's 07:59 move-proposals were built on the wrong both-desks-north geometry and are SUPERSEDED. With the verified geometry the desks are already ~3.2 m apart at opposite ends, so the live choice is: (0) test first — source control + SPL at her seat in the current layout; (1) build the wall on the line below. No furniture move is needed for either.
- **Line: E–W across the 2.45 m span at ~3.1 m from the north wall, just north of her desk** — his pod = the north ~3.1 m (his desk, the west window, the north window); her zone = the south ~1.4 m plus the east bench run. The line crosses the loveseat's latitude — no conflict once the couch is gone. His voice fires west into his pod; the wall catches the southbound spill/reflections before her seat.
- **Stack side: still open** — panels park at the track's east end (door side) or west end (window side). Decide when the line is taped on the ceiling; west stack keeps the door-side floor path clear, east stack keeps the west window fully clear. No cost difference.
- Related addition (2026-11-15, placement corrected by Gustavo same day): a workbench with shelves goes on the EAST wall — the open run south of the door/closet nooks (currently mattress/clothes staging). On the verified geometry that run is ~1.2 m (longer only if the south nook's frontage is used) × 60 cm, shelves above. South of the line, in her zone; bench work is silent, so it doesn't change the acoustic design. (Felix first proposed the empty south end wall; Gustavo corrected it to east — his word governs.)
- Sunlight (Gustavo's standing design input, 2026-11-15): the west window = harsh low afternoon sun, patch lands on the east side; the north window = diffuse only. Her desk sits right beside the west window's south end — screens face south (no direct sun on the faces), but her left flank takes the afternoon sun/heat and her seat depends most on the shades. His NW seat gets diffuse north light from his right. The panels are frosted (not clear) partly for this: sun raking the wall must not throw a specular glare streak into her position.

## 10. Still open (none block ordering the quote)
- **Stack side** — see §9.
- **Frost route A vs B** — decided by the Petersen quote.
- **Ceiling tape confirmation** — 2 minutes, at install step 1.
- Nothing in this spec authorizes a purchase. Quote first, then Gustavo approves the buy.
- **PARKED (2026-11-15 08:13):** Gustavo reviewed schematic v1 — "a lot right and a lot wrong" — and parked the layout project ("I'll get back to this later"). The furniture geometry in this section rests on Felix's photo read and is NOT verified; his own stated facings (his desk west, hers north) and the laser room dimensions stand. Future geometry work moves to FreeCAD with Gustavo placing objects himself; Felix scaffolds (structure, scripts, checks).
