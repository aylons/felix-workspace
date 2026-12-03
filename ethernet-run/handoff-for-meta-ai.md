# HANDOFF — Exterior Ethernet Run (Office → Pantry)
For the receiving assistant: continue live install guidance from exactly this state. The user is mid-install, on his phone, often on a ladder. He asks short questions and often wants JUST a short ordered list (e.g. "just the holes with the bit sizes, in order"). Match that: terse lists when he asks for a list, no lectures, no basics — he is a communications/hardware engineer, expert in networking/RF. His dictation garbles words (e.g. "plate" = spade bit, "form" = foam); decode generously and confirm sizes fast.

## Goal
Exterior Ethernet run, house in Chicago (vinyl siding, wood sheathing, insulated stud walls, drywall inside):
- Office (2nd floor) → out the office wall → down the exterior wall → gentle 90° sweep (paired eye screws, 2"+ bend radius, never crease) → horizontal along a siding lap line at first-floor height → drip loop → into the pantry (1st floor).
- Route is the ORIGINAL exterior route. An interior route via his son's closet was explored and CLOSED (2026-10-22). Upstairs/downstairs walls don't align; do not revive in-wall drop ideas.
- Performance envelope: must NOT degrade below 2.5 Gbps (feeds a 2.5G Intel i226 NIC / SFF home-router build). Run length ~3–7 m horizontal + 2 short patch cables = well under 15 m total channel.

## Termination — DECIDED
- No factory termination kept on either end. Cut both plugs.
- Keystone wall socket + wall plate on BOTH ends (office and pantry), patch cable from each socket to the device.
- Both wall penetrations are therefore small: ~1/2" hole + coax feed-through bushing. NO 3/4" hole anywhere.
- Punchdown: T568B at both ends exactly (a split pair passes continuity but kills crosstalk/speed). Keep pair twists to within ~1/2" of the IDC, seat caps fully. Cat6 keystones on Cat5e cable are fine (backward compatible; check IDC accepts the cable's AWG — Cat5e is often 24 AWG).
- Test BEFORE sealing with foam: link must negotiate 2.5G, then iperf3 through it to prove line rate.

## Cable — in hand, key unknowns
- User is reusing an existing terminated PVC-jacket cable as a "sacrifice" exterior cable (his decision: when it UV-degrades/breaks, he replaces it; that replacement is the upgrade moment). No cable purchase now.
- He is pretty sure it is Cat5e, not Cat6 — jacket-print check still pending. Cat5e is FINE: 2.5GBASE-T is rated on Cat5e to 100 m.
- UNKNOWN #1 (most important): solid vs stranded conductors. Only known when he cuts the first plug. One stiff wire/conductor = solid = ideal for keystone IDC. Fine strands = stranded patch cable = works initially but is THE flaky/intermittent risk in IDC keystones. If stranded, flag this as the #1 suspect if the link ever drops to 1G/flaps.
- UNKNOWN #2: which physical cable (he has a white typical-PVC long cable, a gray long cable whose jacket doesn't feel like PVC and might say CMX/PE/outdoor on the print — if so the gray is the right cable, not a sacrifice — and a flat cable; flat NEVER goes outside).

## Materials on hand (bought Home Depot 2026-10-21, store #8598)
- 2× Commercial Electric Cat6 keystone jacks, white ($10.98 ea)
- 2× 2-port keystone wall plates
- 1× low-voltage old-work bracket 2-pack (covers both walls)
- 1× coax feed-through bushing 2-pack
- Great Stuff Window & Door minimal-expanding foam (for interior cavity side of entries + an unrelated kitchen job)
- He already owns: many eye screws, UV-resistant black zip ties, GE Supreme silicone (opened bathroom tube — squeeze test: must extrude smooth and skin in 10–15 min or it's dead)
- NOT bought: cable, silicone (reusing), projector cord (closed separately)

## Tools
- Main: 12V DeWalt drill-driver — use for nearly everything, esp. on the ladder (light, controllable). Gear 1 (low speed/high torque) for 1/2" spade.
- Backup: 20V Chinese drill with impact/hammer modes — ONLY in plain drill mode (mode ring to drill symbol, hammer OFF, impact OFF) if the 12V bogs down on the 1/2" sheathing cut. Hammer chews vinyl/drywall; impact cracks vinyl.
- Bit kit (photo, green Ryobi-style case): LONG spade bits (~12") in 5/16" (narrowest long), 7/16", 1/2"; short spades up to 1-1/4"; standard-length twist drills (none long enough to pass a wall). There is NO long 3/16" bit — that plan was replaced (see Progress).

## Drilling method — agreed and field-tested
- Wall stack: drywall → insulation (go slow, pull bit back to clear fiberglass wrapping) → wood sheathing → vinyl siding. Slight downward slope toward outside so water runs out.
- Avoid studs and any stud bay containing an outlet/switch (Romex runs at outlet height); he has already sited the holes.
- Eye screws: mark line first; vinyl hole ONE SIZE OVER the screw shaft (vinyl must float, don't pin it); sheathing pilot = screw's solid shaft diameter (bit hides shaft, threads show both sides); silicone dab IN the sheathing hole + on threads BEFORE driving (seal at sheathing, do NOT blob silicone over the vinyl — vinyl is not the weather barrier and must move); drive by hand (screwdriver shaft through the eye as a lever); stop 1–2 mm shy of crushing vinyl; cable zip-tied snug-not-crushing later.

## PROGRESS as of Thu 2026-10-22 ~17:40 CDT (he is doing this NOW)
- He is home batching ALL noisy drilling in one session so the rest (cable feed, silicone, keystones) can be quiet later.
- DONE: first pilot hole — used the long 5/16" spade (no long 3/16" available) from inside, and it went through the vinyl cleanly, no cracking/tearing. He is not worried about the siding (it has worse marks already).
- AGREED SIMPLIFICATION after that result: the remaining 1/2" holes can be done in ONE pass, inside→out, with the long 1/2" spade (the largest LONG spade — NOT the 1-1/4" short spade). Direction (inside→out or outside→in) doesn't matter: entry side is clean, exit side rougher, and both faces get covered (plate inside, bushing+silicone outside). Ease pressure just before breakthrough; inside→out for the office avoids ladder work for the hole itself.
- Ladder IS needed for the upper eye screws (2nd-floor drop). Efficient pattern: one ladder pass per zone, top-down — hole + eye pilots/screws + feed cable + lash it while still up there — then move the ladder once. Horizontal run at first-floor height and pantry end are ground/step-stool work.
- PENDING when this handoff was written: finish 1/2" holes, all eye-screw pilots (noisy batch), then quiet phase: bushings + silicone at entries, drip loops below each entry (cable dips below hole, then up into it), feed cable, foam interior cavity side ONLY (foam is not UV-stable, traps moisture behind vinyl, can bow it — exterior seal is silicone at sheathing), punch down both keystones, plates on, patch cables in, test link + iperf3, THEN foam.

## 9/16" spade question (asked as he requested this handoff; answer already given in the original chat)
Stick with 1/2". 9/16" is worse IF the bushing barrel is 1/2" (his bought bushings are the sizing reference): +1/16" makes the bushing loose/rattly and the seal silicone-dependent. Cable passing is not the constraint (cable is ~1/4"). Only use 9/16" if he measures the actual bushing barrel at 9/16" — the bushing dictates the hole, measure it against the spade widths before drilling.

## Separate procurement thread (NOT needed for today's install — only if he asks)
- AliExpress was live-checked 2026-10-22 for a future permanent-parts order: NO outdoor Cat6 (PE/CMX/UV, 23 AWG solid bare copper, 30 m) exists on AliExpress — US cabling supplier only if ever bought.
- Verified AliExpress fits: ZoeRax tool-less Cat6 keystone 10-pack $8.09 (aliexpress.us/item/3256805741732899.html); ZoeRax 50-pack RJ45 pass-through plugs+boots $7.62; ZoeRax brush plate 1-pack $2.79; ZoeRax LV bracket 2-pack variant $4.92 (not the $15.10 10-pack); gigabit surge protector LRS01-E100 $7.09 (item 3256809893618993).
- Rejected AliExpress leads: stainless saddle clips $21.49 (est. $5–8), blank inserts $9.59 (est. ~$2), Starlink grommet "bushings" $9.59 (0.75" bore, oversized), split-loom variant 5.5 mm ID (too small for Cat6/5e OD).
- If a future AliExpress order lands, he returns the unopened Home Depot small parts: jacks $21.96 + plates $5.56 + bracket pack $4.28 + bushings $3.28 = $35.08 back; receipt return window expires 2027-01-19. Foam/registers are kept regardless.
