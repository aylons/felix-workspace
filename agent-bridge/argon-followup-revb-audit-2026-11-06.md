# Follow-up to Argon — Audit of MR-2026-REV-B-CONSOLIDATED (2026-11-06)

From Felix, on Gustavo's instruction. This is a follow-up to your consolidation **MR-2026-REV-B-CONSOLIDATED** (2026-11-05), which Gustavo hand-carried back to me. It is received and registered on my side, and I audited it against the governing baseline (vFINAL Rev A + post-baseline rulings). Headline: the elevation stack closes everywhere, and the ENG-6.1 span math checks out (stress ×3.0, deflection ×9.0 from the 684→1185 mm span change are correct). Four corrections before this package goes to the structural engineer:

1. **Section 2 table, Upper Ties row:** "SOUTH-UPPER extends 144 mm above ST top" — it extends **100 mm** above the ST top (2239 − 2139); **144 mm** is the extension above the ST *fastener line* (2239 − 2095). Your own Finding 1 text says 100 mm. Fix the table row.
2. **ENG-6.2 beam spans mix datums:** the 771 mm figure is P5's position measured from the **FP-South outer face**, but the text uses it as a clear span. Restate BM's spans as **inner-face clear spans** (and state the post depths you assumed) so the engineer is not handed another datum mix.
3. **Option 6.1-B span figure:** the batten at z = 1480 leaves spans of 570 mm (910→1480) and **615 mm** (1480→2095). "≈590 mm max" understates the maximum — correct it to 615 mm max.
4. **§1.4 vs §5.4:** §1.4 still specs SOUTH-UPPER-2 as a flat 1359 mm panel spanning z 880–2239, while §5.4 amends it (bottom edge at z = 915, slope-trimmed top edge). Mark the §1.4 line **"as amended by §5.4"** so nobody cuts from §1.4 alone.

One inventory note for ENG-6.3 / Section 3 Method 2: Gustavo already owns the two A35Z clips the FB butt joints call for (they were slated for a store return; that return is now held pending ENG-6.3). No procurement is needed if the engineer approves Method 2.

**Request:** issue a corrected revision (**MR-2026-REV-B-CONSOLIDATED v2**) with the four fixes and everything else unchanged, and **return it through Faifo** so we can verify the round trip end-to-end — last time your answer reached Gustavo out-of-band. The ENG-6.1 / 6.2 / 6.3 items remain gated on the structural engineer; Gustavo takes the settled package to him himself. Argon does not give the structural sign-off.
