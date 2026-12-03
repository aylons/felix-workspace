# Prompt for the Antigravity agent — round 3 fixes: plan residuals + Navigator source data (2026-11-02)

Paste-ready text:

---

The revised plan passed audit with five residual defects. Fix them, and — because the builder relies on the Navigator website guide on site — fix the Navigator source data too, so future plans stop inheriting errors. Governing record: vFINAL Rev A + the Navigator's own steps.json/staging.json.

**In the plan:**

1. **"P4" does not exist.** The Navigator names the posts FP-North, FP-South, RP-North, RP-South. The door opening is FP-South ↔ P5, both on the front face, and FP-South is the hinge post. Replace every "P4" with "FP-South" (Blocks 4 and 9, including "rear sister post" — FP-South is a FRONT post).
2. **Gauge:** the steel sheets are Gibraltar 13513, **31-gauge**, not 29-gauge. Fix both mentions (patch summary and Block 6).
3. **Two numbers are unverified — check them against steps.json and correct from the source, do not estimate:** (a) Block 5's "325 mm front overhang" for the rafters — use whatever overhang/bearing dimension Navigator Step 4 (rafters) actually states; if it states none, delete the number and describe bearing positions only. (b) Block 6's north-steel fastening "on 12-inch centers" — replace with the exact fastening schedule in Navigator Step 8, verbatim.
4. **Arithmetic:** Block 5 purlin screws — 2 per crossing × 16 crossings = **32** screws, not 16.
5. **Delete the word "salvaged"** (Block 7). All steel sheets are new Gibraltar panels purchased for this project.

**In the Navigator data (steps.json / staging.json) — fix at the source and confirm each one explicitly, fixed or already-correct:**

6. Step 9 must NOT use an FRP offcut as a lower panel — Rev A mandates an ALL-STEEL lower band; the south-rear lower panel is a 902 mm steel cut (KICK-4) from the 4th sheet.
7. The second builder is **YJ** (Yeonjun Jeong) — replace any "Jimmy" anywhere, including field names and crew strings.
8. Any "29-ga" steel reference → "31-ga".
9. Step 3's doorway text: the clear opening is **695 mm** (door verified to close, +7 mm latch overlap) — remove any "822 mm" figure.

Re-issue the corrected blocks and the Navigator changes as a single change list, stating for items 3a/3b exactly what the Navigator says.
