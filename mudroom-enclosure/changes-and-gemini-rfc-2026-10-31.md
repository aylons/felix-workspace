# CHANGES EXPLAINED + REQUEST FOR COMMENTS (for Gemini) — Mudroom Enclosure Procurement, 2026-10-31

*Purpose: a double-check package. §1 explains every change between the design estimate and the actual buy list (Actual BOM document, attached). §2 is a prompt to paste into Gemini with both documents.*

## 1. What changed, and why

**A. Why the total rose from the ≈$485 estimate to ≈$546 pretax (recommended config)**
1. **Menards processing fees (~5%)** — the design totals were shelf prices; Menards adds order processing fees ($26.60 on the original $542.42 cart). Home Depot and Lowe's charge no pickup fee.
2. **Assumed prices that don't exist** — the estimate carried FRP at $20.98/sheet (from an earlier spec); the real Menards panel (FiberLite, clear) is $23.99. End-cut preservative was estimated ~$12; the smallest real can is $18.95/qt.
3. **Owner's fastener delta memo (+$41.26)** — a second 100-ct connector-screw box (verified deficit: 8 ties × 10 + 4 angles × 6–8 + 2 straps × 14–18 ≈ 132–148 screws vs. a 100 box) and a #10×1½" EPDM box added for purlin crests (a 2" screw leaves ~18 mm of exposed tip overhead in a 19 mm purlin, with identical withdrawal engagement).
4. **Pack reality** — structural screws exist only as singles/50-packs; deck screws sell by the pound; hinges sell singly.

**B. Product corrections found during staging**
5. **Steel panels (the big one):** the staged Menards panel was *interior wall paneling* — no gauge, "interior use only." Menards sells **no** 26" exterior corrugated steel panel at all. Fix: buy the steel at HD (Gibraltar corrugated galvanized, $19.98) or Lowe's (Union Corrugating Oval, $19.98) — both exterior roofing products, **but both are 31-gauge, not the spec'd 29-gauge.** True 29-ga costs ~$39.98/sheet (ribbed Galvalume profiles) or Menards 36" Pro-Rib at $23.59 (gauge unstated). The design uses this steel as *wall cladding + the North shear wall* (the roof is FRP), screw-fastened at high density, with ledger + portal straps + ties sharing the racking path.
6. **1×4s moved to HD:** Menards stocks only a prefinished CedarTone ground-contact 1×4 ($5.99); HD has plain ground-contact at $5.18.
7. **1½" EPDM screws moved to Lowe's:** Union Corrugating 100-ct at $16.98 in stock, vs. Menards' $23.27 delivery-only Teks box. The 2" box stays at Menards (HD/Lowe's 2" options were out of stock, oversized packs, or minimum-quantity traps).
8. **FRP stayed at Menards:** neither HD nor Lowe's sells fiberglass FRP panels (only polycarbonate, or PVC — PVC was rejected for Chicago cold brittleness). FiberLite clear at $23.99 is the only source. Owner chose CLEAR over translucent.
9. **Lumber stayed at Menards:** HD's 2×6 is $11.28 vs $9.98; Lowe's Brickyard stocks *no ground-contact* 2×6/2×4 at all (above-ground only — not acceptable for ledger/sister posts).
10. **Portal straps are NOT in this order** — held with the roof sheets pending the engineer's ENG-7 geometry decision (two 24" corner straps vs. one longer diagonal). Roof sheets are likewise excluded (~$71.97 later).
11. **Accepted minor substitutions:** LumberLok connector screws are 1-3/8" (MiTek's standard for these connectors; spec said 1½"); fender washers are zinc-plated, not hot-dip galvanized (they sit sheltered behind siding, bedded in sealant); the flashing is a galvanized Style-D drip edge, not a true Z profile (true galvanized Z was unobtainable; aluminum Z was rejected).
12. **Known shortage:** only **2 of 4** MPA1-TZ framing angles were in stock at Menards Clybourn. Two more must be sourced (or an equivalent angle approved) before Evening 2.
13. **Timing:** delivery-only lines (2" EPDM box, closer kit) arrive ~Nov 2; hole plugs ~Nov 6; J-channel is special-order ~Nov 14 (retrofittable). The Menards 11% rebate requires purchase by **Sun Nov 1**. Tool Library: impact driver, hole saw, stud finder, clamps available for Sunday; work light and pipe cutter are checked out (fallbacks exist).

## 2. Prompt for Gemini (paste with the Final Design Document + Actual BOM attached)

Gemini — independent double-check of a DIY procurement for a small temporary mudroom enclosure in Chicago (full design in the attached Final Design Document; the exact buy list in the attached Actual BOM). The design decisions are closed (de-engineered per a structural engineer's review; translucent FRP roof; the roof sheets and portal straps are deliberately excluded from this order pending one sign-off item, ENG-7). Your job: audit the PROCUREMENT against the design and return a discrepancy list, not a redesign.

1. **Completeness:** Walk the design document's BOM (§6) and 5-evening build protocol (§8) against the Actual BOM line by line. Anything the build consumes that is not being bought (fasteners, consumables, bits, blades)? Count the MPA1 shortage and the excluded items as known — do not re-flag them, but do flag anything ELSE missing.
2. **Substitution risk:** Rule on each accepted substitution in §1.B.11 of the changes document (1-3/8" connector screws in 18-ga connectors; zinc fender washers in the siding-sleeve detail; drip-edge profile used as ledger flashing). Which, if any, would you reject, and why?
3. **The steel question:** The North wall is a shear wall skinned in corrugated steel, screw-fastened, sharing racking with a ledger bolted to a solid header, two portal straps, and hurricane ties. The buyable exterior corrugated panels are 31-gauge at $19.98; 29-gauge costs double or comes in a 36" ribbed profile at $23.59 with gauge unstated. Is 31-gauge corrugated acceptable for this wall's job on a 2-winter temporary structure, or is the gauge difference material here? Give a verdict and your reasoning, not a hedge.
4. **Count sufficiency:** 200 connector screws (need ≈132–148); 180 EPDM roofing screws across two lengths (roof crests, steel walls, kick panels, FRP uppers at the protocol's spacing); ~140 #9×3" + ~140 #8×2" deck screws. Verify or refute, showing your per-area math.
5. **Money audit:** The recommended configuration totals ≈$546.51 pretax / ≈$503 after the Menards rebate; the all-Menards cart was $569.02 / ≈$509 after rebate; single-store Menards with Pro-Rib steel ≈$580 / ≈$520 after rebate. Sanity-check the arithmetic in the Actual BOM (line sums, fee estimate, rebate base) and rule: split, single-store, or something else — on total cost including the value of extra trips.
6. **Sequencing:** Given delivery arrivals (Nov 2 / Nov 6 / Nov 14), the library tool situation, and a Sunday Nov 1 build start, is the Evening 1–3 scope (posts, ledger, beam, rafters) fully executable with the pickup lines alone? Name any hidden dependency.
7. **Verdict:** End with one line — BUY AS CONFIGURED, BUY WITH FIXES (number them), or DO NOT BUY YET (number the blockers).
