# Blue Room Grounding — sliding partition wall project
Consolidated 2026-11-14 by Felix. Sources: Gustavo's toam house docs (~/workspace/user/files/toam-notebooklm_1_ds4e.txt), Google Photos (searched 2026-11-14, account aylons@gmail.com), Gustavo's Gemini Web history (3 chats), Felix memory.

## Room (verified, toam docs)
- Blue Room = shared home office ("Office / Front Bedroom"), 2F west end, above living room
- Floor: 4.49 m (N–S) × 2.45 m (E–W) = 11.0 m² (~118 sq ft)
- Ceiling ~2.70 m (8'10") — derived from doc volume/area (29.7 m³ / 11.0 m², consistent all rooms); Gustavo also gave ~2.70 m in his Oct 2026 Gemini chat ("estimated/standard")
- West wall = house front: large double window (cover.blue_front), main afternoon heat load
- North wall: one window (cover.blue_side), looks onto neighbouring brick wall
- South wall: party wall (townhouse)
- East side: door from upstairs hallway landing (door visible in Oct 17, 2026 Photos videos)
- No room return vent; only house return is in the hall by the pantry
- Light hardwood plank floor, white flat ceiling, pale-blue walls

## Layout (Gemini Oct 2026 chat — Gustavo's own words — + Photos Sep 22/Nov 11 2026)
- Desks at opposite ends of the long axis, facing each other; "about 4 m" wall-to-wall in the Jan 2026-era chat; ~2–3 m between seated positions (Nov 3 spec)
- Her desk: west/end wall, FIXED, 3 monitors, ~1.5–1.8 m wide
- His desk: opposite end, 4 monitors (2×2 by Nov 2026), HP laptop, tower, mic boom; chair back to the room, faces the end wall/corner
- ALREADY INSTALLED: tall wood-slat acoustic panel on the wall behind his desk (visible in Sep 22 + Nov 11 photos)
- Middle of the room: white loveseat/couch ~1.4–1.6 m wide under the big window + round wood coffee table — ~35% of central floor. White chest of drawers under the north window; printer cabinet also in room
- Both use Jabra Evolve2 85 headsets (per Gustavo, Gemini chat ~2025)
- Window in the middle of the room they do NOT want blocked (Gemini chat)

OPEN / TENSION: Photos put his 4-monitor desk in the corner beside the large front window; the Gemini chat labels her desk as the west (front) one and his as east. Either the end labels were loose, or the desk by the window is his. Design doesn't change (wall crosses the 2.45 m depth mid-room), but confirm whose end is whose before placing the track line.

## Prior art in Gustavo's own Gemini history
1. "Office Layout and Acoustics Optimization" (~Oct 2026) gemini.google.com/app/5c2b8e1905fc0dc9
   - Permanent full-height centre partition (staggered studs, Roxul, 5/8 drywall) considered; Gemini argued against: room only 2.45 m deep, cramps it, cuts light
   - Ceiling-track acoustic curtain considered (≥1000 g/m², est. 5–8 dB); Gustavo: "we can consider" — NO decision recorded
   - Also: wool runner 1.2×3.0 m, panels behind desks, Jabra Evolve2 85
2. "Reducing Room Voice Interference" (~Jan 2026) gemini.google.com/app/1b38f377329a1da0
   - "Shower door" sliding effect that doesn't block light was Gustavo's ask THEN too
   - Recommendation then: ceiling bypass track + twin-wall or solid 6 mm Lexan/polycarbonate, STC 28–31 claimed, panels overlap ≥10 cm
3. "Headset Voice Separation Limitations Explained" (~1 yr ago) gemini.google.com/app/c03c53714ac5728d
   - Mic proximity, suppression, panels, rug, curtains, desk angling, staggered meetings. No purchase trail found.

## VPS addendum — thermal model + robot maps (found 2026-11-14, Gustavo's pointer)
Canonical source on bruno-home (VPS): `/home/aylons/projects/toam/reference/home/floorplan.org` — "Calibrated 3-column architectural floorplan of the townhouse (4935 N Kenmore), combining Dreame L40 LiDAR, Roborock Q7 Max LiDAR, and in-situ laser tape measurements. Serves as the geometric foundation for the multi-zone thermal network in thermal_model.org."
- **Townhouse clear width (N–S): 4.491 m (14 ft 8.8 in) — LASER CONFIRMED** (upgrades the earlier "modelled" status)
- Interior conditioned depth (E–W): 10.59 m flat baseline; 11.33 m gross laser shot through house
- Floor-to-ceiling: **~2.70 m (8'10")** — still written with "~" even in the canonical floorplan; no exact laser figure for height anywhere in floorplan.org or thermal_model.org, so the tape check before ordering panels stands
- Blue Room: 4.49 m (full width, N–S) × 2.45 m (E–W), 11.0 m², 29.7 m³ — identical in floorplan.org table, the NotebookLM export, and the live thermal model code (`/home/aylons/projects/toam/scripts/multi_zone_thermal_model.py`: V_BLUE = 29.7; also V_CORE 86.7, V_YELLOW 43.9, V_LEO 27.5, V_KITCHEN 29.1)
- Cross-check along the E–W axis: Yellow 3.62 + Hall/Bath/Stairs 2.90 + Leo 1.60 + Blue 2.45 = 10.57 m ≈ 10.59 m flat depth — the 2.45 m blue segment is internally consistent with the laser total
- 2F stack (east→west): Yellow Room → Upstairs Bath / Hallway Landing / Stairs opening → Leo's Room (+ ~35 cm north protrusion at the Leo/Bath segment, NOT at Blue) → Blue Room at the west end, above the Living Room
- Window/aperture inventory (floorplan.org): Blue Room has exactly two — Office North Window (`cover.blue_side`, diffuse, building 1.5 m away) and Office Front Window, West 270° (`cover.blue_front`, primary afternoon heat load of 2F). No window dimensions given.
- Party wall (south): 100% straight, windowless, modelled zero-flux adiabatic in the thermal model. North wall: flat exterior, adjacent building 1.5 m away, zero direct beam.
- Robot map files (VPS, `/home/aylons/projects/toam/configs/home/`, copies in ~/workspace/desk-screens/vps-*): `map_image.roborock_q7_max_map_0.png` (1232×1788) and `map_image.roborock_q7_max_bedrooms.png` (1096×1660) — two different 2F segmentations; `map_camera.stay_puft_map.png` (700×1564, Dreame L40 1F) + `mapareas.py` + `rooms_mainfloor.json` (Dreame calibration: 1 px = 12.5 mm; room bboxes in vacuum mm coords — 1F only, no 2F rooms JSON exists). The floorplan.org synthesis above is the usable product of these maps; the raw Roborock PNGs carry no scale calibration of their own.
- This resolves the Oct 21–22 open item ("where are the robot floor maps actually stored" — Captain never answered): they live in the toam repo HA config bundle on the VPS, not in any fleet-reachable store.

## CEILING HEIGHT — CONTESTED: 2.4 m vs ~2.70 m (opened 2026-11-14)
- The 2.70 m figure is an assumption everywhere it appears: floorplan.org writes "~2.70 m" (no laser confirmation — the laser confirmations in that doc are horizontal: 4.491 m width, 10.59/11.33 m depth), and all room volumes are area × 2.70 by construction, so V_BLUE = 29.7 m³ in the thermal model inherits it and cannot corroborate it.
- Gustavo to Gemini (~Jul 2026, chat "Attic Ladder For 2.4 Meter Ceiling", 1 turn, verbatim): **"My ceiling is 2.4 meters high. I want a ladder to access a trap door."** Gemini treated it as a floor-to-ceiling figure for ladder sizing. Room not named; trap-door context implies the 2F ceiling plane, but that is inference, not stated.
- Gemini bathroom-tile chats (full search 2026-11-14: tile/bathroom/shower/tiling/grout/ceiling/upstairs/powder): NO ceiling height, NO wall height, NO tile course count in any of them. Gustavo's own inputs found: tiles 120 × 40 cm LFT ridged porcelain ("120 tall", vertically ridged; Gemini variously 122 cm / 16×48 in), tiled area ~60 ft², grout joints ≤2 mm ("even hard to get a blade inside"), total grout line ≤20 m, removal area "about 130in X 70in" (= 63.2 ft² — consistent with his ~60 ft², so his area numbers cross-validate), tile top "way above the shower head, very close to the ceiling" (no number), shower-door jamb ~1.5 m (explicitly NOT to the ceiling), blocking/screws at 40/60 in. Gemini's worked examples (1500 mm wall, 300 mm tile, 20 cm cuts) are hypothetical — do not use.
- Which bathroom: no chat names upstairs vs powder; all describe one job — metal tub, 3-wall alcove surround, GoBoard, bench, shower door; "later I intend to tile the rest of the bathroom."
- Resolution path running: Google Photos bathroom-renovation photos — count 120 cm courses on a wall visible floor/tub-to-ceiling; fallback references: interior door (~80 in nominal) vs ceiling in one frame, or Gustavo himself (1.83 m) standing against a wall.
- Why it matters: 2.4 m → a 4×8 ft sheet (2.438 m) is floor-to-ceiling with ~4 cm trim, standard sheets, no header; 2.70 m → 26 cm top gap, oversize sheets or header/valance. Panel sourcing forks on this number. DO NOT ORDER until resolved.
- **RESOLVED 2026-11-14 (~2.4 m)** — photo pass over the bathroom renovation pictures (Google Photos, searched bathroom/shower/tile/bathtub/renovation/door/Gustavo):
  - Tile identity confirmed by the Jul 3, 2026 store-label photo: "16X48 BAMBOO RIDGE BEIGE" = 40.6 × 121.9 cm; ridges run vertically in every photo → tiles installed VERTICALLY, 121.9 cm tall
  - Stack starts at the FLOOR (Aug 23, 2026 photo: tile continues to the floor beside the tub and runs behind it): 1 full course, single horizontal joint at ~120 cm, second course above. Two full courses = 243.8 cm. On the back wall the tiling stops under a white soffit/bulkhead over the tub with a narrow untiled band of only a few cm between tile top and soffit (soffit underside is slightly below the main ceiling — the bathroom number is a floor-to-soffit read, close to but not exactly the room ceiling)
  - Door ratios: best frame = the BLUE ROOM's own door, Oct 17, 2026 4:30 PM video (door fully visible floor-to-top, ceiling line above it, same wall): gap ≈ 90 px vs door ≈ 625 px = ~14%; second video of same door ~12–13%. If the door is a standard 203.2 cm: ceiling ≈ 2.28–2.32 m. Far hallway doorway (Oct 11 panoramas, least distorted pair): gap 17–24% → 2.38–2.52 m. All frames are wide-angle/panorama — estimates, not measurements; the door's own height is unverified
  - Discriminator: a 2.70 m ceiling over a 203.2 cm door needs a gap of 33% of door height. Every observed ratio (12–24%) falls well under that, and they bracket Gustavo's stated 2.4 m instead. No photo shows Gustavo full-length against a wall with ceiling (searched; none exists)
  - Working figure: **~2.4 m (band 2.3–2.45 m)**. Consequences: standard 4×8 ft sheets are floor-to-ceiling (trim ~4 cm), no oversize panels, no header; toam volumes (area × 2.70) run ~11% high if 2.4 is right (V_BLUE 29.7 → 26.4 m³) — toam correction is Gustavo's separate call. Panel WIDTH is now the open spec item: two 1.22 m panels + 10 cm overlap cover 2.34 m < 2.45 m span → options: two panels from 5×8 stock, three panels from 4×8 stock, or two 4×8 panels + a slim fixed filler at one end

## LAYOUT CHANGE (2026-11-14, Gustavo)
- The desks are **no longer facing each other** — Gustavo moved (a desk / his desk) specifically to make isolation easier. The "opposite ends, facing each other" layout in the sections above is SUPERSEDED as the current state (it remains the Sep–Nov 11 photo record).
- More recent pictures: SEARCHED 2026-11-14 09:01–09:08 CST (library newest-first item-by-item from Nov 13 9:12 PM back through Nov 11, plus Photos searches for office/desk/computer/monitor/room) — **no photo of the new arrangement exists in aylons@gmail.com Google Photos**. Newest office photo remains Nov 11, 2026 11:50 AM (his desk only, same wall + slat panel as Sep 22, too tight to show the second desk); Nov 12–13 items are Argonne/work, packages, circuit boards, and family photos; zero Nov 14 items in the library. If newer pictures were taken, they have not backed up yet (or are on another account/device). The new layout is currently known ONLY from Gustavo's statement — its geometry (which desk moved, to where, facing which way) is unverified until a photo backs up or he describes it.

## Design consequences for the sliding acrylic wall (Felix, 2026-11-14)
- Wall line: E–W across the 2.45 m depth, somewhere mid-room — must thread between his desk zone and the central couch/table zone; couch position is the main placement constraint
- Span is small: track ~2.5–3.0 m; two bypass panels ~1.35 m wide each, overlapping ≥10 cm, double as the passage door (his end has no other door when closed... her end has the hallway door)
- Height problem: 2.70 m ceiling vs 2.44 m (4×8) sheet → ~26 cm top gap. Options: oversize sheets (4×10 / 5×8 from a plastics supplier), or fixed header/valance + 2.44 m sliders under it
- North window sits on the long wall the wall line abuts — exact window position along the length decides whether the track line hits it; photos suggest partition line falls between the two windows
- Acrylic STC ~25–26 at 10–12 mm (Plaskolite OPTIX data); polycarbonate similar mass, far tougher; 6 mm Lexan claim of STC 28–31 in the Jan chat is optimistic vs manufacturer data — don't design to it
- Hard surfaces everywhere (wood floor, flat ceiling) → reflections flank over/around; his existing wood-slat panel + a rug/runner remain complementary, not replaced

## LAYOUT VERIFIED — 2026-11-15 (photos from Gustavo, supersedes all earlier layout notes)
Four photos sent by Gustavo 2026-11-15, saved as blue-room-layout-2026-11-15-1..4.jpg in this folder. Read by Felix directly:
- HIS desk: white standing desk at the NORTH end, against the north wall; wood-slat panel behind the monitors; the north window is on the SAME north wall, east of his desk. His chair sits between desk and room — he faces the north wall, back to the room. Voice projects into the slat panel, away from her.
- HER desk: dark wood, laptop + 2 external monitors + white keyboard + Jabra-class headset, in the SOUTH-CENTER of the room, pulled off the south wall; not facing him head-on. The old "opposite ends, facing each other" layout is definitively gone (the moved desk was hers / the pair's arrangement, not his — his desk is where the Sep/Nov photos put it).
- Loveseat: along the WEST wall under the front windows (cellular shades). Round table: center-north, between his desk and the east-wall clothes pile, next to a white drawer unit.
- EAST wall: hallway door (leaf opens into the room) + TWO closet nooks (one lit, north of the door, hanging clothes; one south of the door with a shelf holding a Mac Pro-class tower + books, garment rack below). A mattress/clothes staging pile runs along the east wall's south segment.
- SOUTH end wall (party wall): EMPTY except a cream swivel armchair + small cylindrical air purifier. This is the bench wall (below).
- Gustavo 2026-11-15: "Couch and round table must go away, count on them going." → west-center floor frees up; the sliding-wall line no longer threads the couch.
- BENCH (new requirement, 2026-11-15): Gustavo wants a bench with shelves on some wall for electronics bench work / small repairs outside his desk. Felix's placement: SOUTH end wall — 1.8 m × 60 cm at ~90 cm height, two 30 cm shelves above on standards, reuse one existing white drawer unit underneath, ESD mat, LED bar under shelf 1, switched power strip, fume extractor (her chair is ~2 m away). Checks before building: her chair-to-south-wall clearance (drop bench to 50 cm deep if tight), power availability on the south wall, party-wall anchor type.
- Sliding-wall line consequence: E–W line just south of his desk zone (north pod ~1.5 m deep incl. north window). See spec §9.

## CORRECTIONS — 2026-11-15 07:50 (Gustavo, after reading Felix's layout read-back)
- "That wall with panel is North" — CONFIRMS the slat-panel wall = north wall (his desk wall). Felix's compass read of the photos was right on this one.
- "The bank of table is east" — decoded by Felix as bancada (PT for workbench): THE BENCH GOES ON THE EAST WALL, not the south end wall Felix proposed. Stated back to Gustavo for correction. East wall, south of the door/closet nooks, is the bench run; the mattress/clothes staging there has to clear.
- SUNLIGHT is a standing design input for desk positions in this room (Gustavo: more important than sharing compass vocabulary — use the sun, don't just name directions): west/front windows = harsh low afternoon sun + primary afternoon heat load of 2F (floorplan.org); sun patch lands on the east side; north window diffuse-only (building 1.5 m away). His north desk = best light in the room; her south-center desk = afternoon west glare across screens unless shades down; east side = glare-free all day; no screen should face or back the west windows directly. Bench on east catches the late-afternoon patch when shades are open. Frosted panels avoid specular glare streaks into her seat.

## CORRECTION — 2026-11-15 07:55 (Gustavo)
- HER DESK IS AGAINST THE WEST WALL (southern portion, under the front windows; she sits on its east side facing west). Felix's photo read ("south-center, off the south wall, freestanding") was WRONG — wide-angle distortion made the desk's user-side edge read as room-center. Ground truth = Gustavo's word, as always. The loveseat sits along the same west wall NORTH of her desk (it is leaving anyway). Consequence for the sunlight note: her screens face east, away from the sun — no direct sun on the screens; her exposure is the bright window field behind her monitors + afternoon dependence on the cellular shades. Wall-line geometry unchanged (her seat is ~1.5–2 m south of the pod line, along the west wall).

## FINAL GEOMETRY + PRIORITY — 2026-11-15 07:58–07:59 (Gustavo, self-corrected)
- The small window is on the NORTH wall. (His 07:58 "south" was his own slip; he caught it: "Sorry, I messed up.")
- HER DESK: perpendicular (normal) to the west wall, NORTHERN portion, north of the big west window. SHE FACES NORTH while working. This supersedes both of Felix's photo reads (south-center freestanding; flat against west wall facing west) AND the 07:55 "against the West wall" shorthand.
- RESULT: both desks are in the north end, both facing north, roughly 1.5–2 m apart. His voice fires north into the slat panel; hers fires north too.
- PRIORITY RULE (new, standing for this project): she works in the blue room much more than he does — her comfort is the design priority. Any configuration is open, including moving her desk.
- The E–W sliding-wall pod line (spec §9) is ON HOLD: it was designed for a south-half her-desk and would enclose both desks together under the real geometry. Configurations proposed by Felix 2026-11-15: test-first (source control + SPL at her seat, no moves); he-moves-south (her desk untouched, wall as spec'd); she-takes-the-south-wall (faces north, wall between); N–S divider between the desks (cramped, not recommended).

## SCHEMATIC v1 + FINAL GEOMETRY — 2026-11-15 08:02–08:15 (Gustavo requested a drawing)
- Gustavo: "My desk faces west... Damn, I'll need you to draw this in a schematic with dimensions so we can talk." Felix re-read photos 2 + 4 closely; the photos + his confirmed facings now agree completely:
  - HIS desk wraps the NW corner: main run along the WEST wall (north end), return along the north wall under the slat panel (panel ON the north wall). He sits east of it, faces WEST. Small window on the north wall east of the panel; white drawer unit under it.
  - HER desk: perpendicular to the west wall in the SOUTHERN portion (just south of the west window/loveseat), faces NORTH. The loveseat (leaving) sits between the two desks along the west wall. Ear-to-ear ~3.2 m.
  - His 07:58 "northern portion / north of the west window" for her desk was part of the message he himself flagged as mixed up ("Sorry, I messed up") — SUPERSEDED by the photo evidence. His confirmed facings (hers north, his west) stand.
- Schematic v1: ~/workspace/desk-screens/blue-room-schematic-v1.png (+ .svg, generator make_schematic_v1.py) — dimensioned (4.49 × 2.45 m), both desks + facings, windows, door/nooks, leaving items dashed, bench proposal, candidate wall line. Gustavo to correct ON the drawing; Felix redraws as v2.
- Consequence: the sliding wall's E–W line works again — at ~3.1 m from the north wall, just north of her desk (his pod = north ~3.1 m). Felix's 07:59 furniture-move proposals were built on the wrong both-desks-north geometry and are superseded; live choice is test-first (source control + SPL at her seat) vs build the wall. Her-comfort priority stands.

## PARKED — 2026-11-15 08:13 (Gustavo)
- Schematic v1 verdict: "a lot right and a lot wrong." Felix's photo-based spatial reconstruction is the wrong tool for this job (his words). Layout project parked until he returns to it. Furniture positions/sizes from Felix's photo read are NOT verified — treat the 08:15 geometry claims in this dossier as provisional. His stated facings and the laser dims stand.
- New direction: FreeCAD + project structure for these home projects, Gustavo placing geometry himself, Felix scaffolding and helping him re-learn (CAD years ago, FreeCAD longer).
- Identity correction (2026-11-15 08:24, Gustavo): the tower on the south closet nook's shelf IS saopaulo (ATX House Brain, i5-13600K + RTX 3060) — not a retired Mac Pro. So saopaulo physically lives in the blue room, in the east wall's south nook. (Corroborates the 2026-11-13 note of a phone plugged into saopaulo at home.) Felix also hallucinated a personal "desk PC" from the photos — there is none; the home desk's computer is Gustavo's work Dell laptop.
- Second identity correction (2026-11-15 08:28, Gustavo): the nook holds BOTH saopaulo AND a Mac Pro — his 08:24 "the tower is saopaulo" forgot the Mac Pro. The Mac Pro is DEAD (no power at all after a normal shutdown; good cable/power verified) and Gustavo wants it revived (tracked: goal_5a1f4182c55b). Felix's original "Mac Pro-class tower" photo read was pointing at the actual Mac Pro.
- FINAL inventory correction (2026-11-15 08:32, Gustavo's full inventory): saopaulo sits UNDER his working desk — it was never in the nook. The nook tower is the Mac Pro alone (Felix's very first photo read was right; the 08:24/08:28 notes above are superseded). Also now on record: a MacBook Air exists; the Yoga 2 Pro is the launch top configuration, bought at launch; the work Dell drives its four monitors without using its discrete GPU (dGPU only for DSP/AI inference, a corner case) and Gustavo has root on it.

## Gustavo's hand sketch (2026-11-15 21:48) — blue-room-sketch-2026-11-15.jpg
Felix's transcription (photo rotated; north = top of sketch). CONFIDENT:
- West wall, northern portion: G's desk along the wall. West/front windows along the west wall's middle.
- West wall, southern end: HA's desk, drawn as a box projecting into the room (perpendicular to the west wall).
- East wall: "closet north" nook (upper) and "closet south" nook (lower), door between them (swing diagonals drawn).
- North wall: the north window segment drawn toward the EASTERN part of the north wall.
UNCERTAIN (asked Gustavo 2026-11-15, awaiting confirmation):
- The line across the room near the north end with tick marks at both ends — desk return? slat wall? proposed sliding-wall line?
- The wavy lines at the NW corner / along the north edge.
- The small arrow under HA's desk (facing marker?).
Gustavo's answers (2026-11-15 21:51): (3) the arrow under HA's desk = her eye/facing marker, where she's looking (north, per his earlier statement). (2) the wavy lines = a wall, drawn too long (his words; which wall still TBD). (1) he asked Felix to mark the tick-marked line — annotated image sent 2026-11-15 ~21:53; his identification of that line still pending.
RESOLVED (Gustavo, 2026-11-15 21:53): the tick-marked line Felix circled IS the north wall itself; the two small perpendicular ticks on it mark the north side window (small). This supersedes Felix's earlier transcription guess that the window segment sat toward the eastern part of the wall — the ticks are the window's extent on the north wall. With this, the sketch is fully decoded: north wall + small side window; west wall = G desk (N portion) + front windows + HA desk (S end, perpendicular, eye line north); east wall = closet north, door, closet south.
