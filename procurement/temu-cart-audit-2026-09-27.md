# Temu cart audit — 2026-09-27

Read-only audit via Felix's browser (signed in as temu@aylons.com, SMS code via Gustavo).
Nothing added/removed, no coupons applied, no checkout.

## Key UI findings (affect the optimization premise)
- Temu product pages show NO multi-seller "other offers" list — each listing has exactly ONE seller.
- Temu search results do NOT show seller names — alternatives are alternative LISTINGS (price/origin/delivery as shown).
- Cart groups items under seller headers, but product pages reveal distinct sellers per item. Product-page seller used as authoritative.
- Seller store/shipping-policy pages not reachable (generic /mall.html).

## Cart inventory
16 available + 3 unavailable. 9 checked for checkout; checked subtotal ~$57.57 (fluctuates with promos).
Tabs: "Selected (9)", "Local warehouse (4)" = 2 available + 2 unavailable, "Ships from Temu (14)" = 14 available.

### Available items (name | variant | unit price | qty | seller | origin | checked)
1. 100W Cordless Plastic Welder Gun Kit, 200pcs Hot Staples | 200pcs Nail Kit | $15.41 | 1 | SJTJ Selection | US LOCAL, 1 biz day | YES
2. 50/101/501/1202/601pcs Plastic Welding Staples Kit w/ Smoothing Tip | 600 PCS mixed + trowel | $13.03 | 1 | Wanjiang Sea | overseas, 5 biz days | YES
3. 53pcs plastic welding kits (ABS PP PVC PE rods, tips, bumper tools) | 53pcs | $7.03 (cart showed $8.27 — promo fluctuates) | 1 | Jinfei Preferred Selection | overseas | YES
4. 2pcs Solid Carpenter Mechanical Pencil Set | orange set | $2.29 | 1 | LAMMY Stationery | overseas | YES
5. 120-Piece Eyeglass/Sunglass/Watch Repair Screw Kit | 120pcs | $2.06 | 1 | Fortunate O | overseas | YES
6. 2L High-Pressure Watering Can / Pressure Spray Bottle | Transparent Green | $5.79 | 1 | Brayden | overseas | YES
7. Carbon Fiber TV Mount, Wireless Router/Cable Box Stand, No-Drill | Light luxury style | $2.61 | 1 | GlobalTreasureGoods | overseas | YES
8. Car Trunk Organizer Straps, Elastic Bands | L | $1.77 (search shows $1.60 "Top pick, LAST DAY" — dropped) | 1 | Jack Home Shop | overseas | YES
9. Industrial-Grade Sheet Metal Aviation Snips | 1pc | $7.58 | 1 | LIN Brand tools | overseas | YES
10. Plastic Double Ring for Trim Bath Drain Cap | Silvery 3pcs | $1.46 | 1 | NEHANI | overseas | no
11. Carbon Fiber TV Mount (same listing as #7) | Z-Fashion Medium | $3.39 | 1 | GlobalTreasureGoods | overseas | no
12. 10pcs Woodworking Triangle Painting Stands | 10pcs | $2.01 | 1 | Junhao Department products | overseas | no
13. 52pcs Plastic Welding Kit (rods, tips) | 52pcs/set | $4.46 | 1 | BOLTAVE | overseas | no
14. 102pcs Welding Repair Kit (100 wave nails + 2 flat heads) | 102PCS | $3.16 | 1 | myproselection | overseas | no
15. 3pcs Drill Bit Stop Collar 6/8/10mm | set | $3.58 | 1 | WORKBENCH | overseas | no
16. 6x ESP32-C3 Development Boards (Supermini) | 6 Pieces | $11.25 | 3 (= $33.75 total) | Five Plus Shop | US LOCAL, 2 biz days | no

### Unavailable (3)
- Large Capacity Handheld Sprayer 67.63oz/101.44oz — Not available
- 1pc 78.74"x1.97" PVC Wood Floor Transition Strip — Not available
- One more collapsed as "+1" (name not visible). 2 of the 3 are local-warehouse items per tab counts.

## Alternative listings per item (5 cheapest equivalents; "Local" = US warehouse badge)
1. Welder ($15.41): $11.14 100W Mini Plastic Welder Kit (DEXIMRO), Local, 2+ days; $11.15 100w Portable (220pcs Staples), Local, 1+ days; $11.15 100w Portable (230pcs Staples), Local, 1+ days; $11.88 100w Portable (200pcs), Local, 2+ days; $12.28 100W Plastic Welding Repair Kit (200pcs Staples free), Local, 1+ days.
2. Staples ($13.03): $1.33 same listing base variant; $1.84 Hot Melt Rivet + Smoothing Head set; $2.55 300/600/900pcs Hot Stapler Staples; $2.83 Hot Melt Nail + Smoothing Head kit; $5.49 300pcs (V-Type/Wave/Outer Corner).
3. 53pcs kit ($7.03): $1.56 Smooth Heads; $1.84 Rivet + Smoothing Head set; $2.83 Hot Melt Nail kit; $2.97 Professional Repair Kit (strips); $4.32 60pcs Welding Rod Set.
4. Pencils ($2.29): $2.29 same listing; $2.85 set w/ refills; $3.69 4pcs + 2 boxes refills; $4.12 4pcs set; $5.47 2.8mm deep hole set, Local.
5. Eyeglass kit ($2.06): $0.66 mini 3-in-1 screwdriver kit; $1.81 nose pads + screwdriver; $2.06 same listing; $2.06 72-1200 screw set (AD); $2.47 120pcs screw set.
6. Watering can ($5.79): $2.89 Fine Mist Handheld Sprayer; $4.21 Long-Spout Watering Can; $5.55 Upgraded Garden Pump Sprayer, Local; $5.79 same listing; $6.07 4pcs set w/ 2L sprayer.
7/11. TV mount ($2.61 / $3.39): $2.05 TV Screen Top Shelf; $2.37 Home Multimedia Storage Rack; $2.61 same listing (LL); $2.77 Router Storage Rack; $3.16 Adjustable Tilt Head Shelf, Local.
9. Painting stands ($2.01): $0.98 Triangle Bracket; $1.27 5pcs Paint Pyramids; $1.74 4pcs Pyramid Stands; $1.77 6pcs Paint Pyramids; $1.92 10-pack Flat-Base Pyramids.
13. 52pcs kit ($4.46): $4.32 60pcs Rod Set; $4.46 same listing; $5.22 62/126/190pcs kit; $5.63 54pcs Tool Set; $7.03 53pcs set (= cart item 3).
14. 102pcs kit ($3.16): $1.84 Rivet + Smoothing Head set; $2.47 102pcs kit (Top pick, LAST DAY); $2.55 300/600/900pcs staples; $3.16 same listing; $5.63 54pcs Tool Set.
15. Drill collar ($3.58): $1.99 Adjustable Collar Set; $2.12 3pcs Stop Collar (AD); $2.12 Collar + Depth Stopper Stand; $2.13 Collar Set; $2.27 Drill Stop Bit Collar.
8. Trunk straps ($1.77): $0.96 4pcs Nylon Trunk Straps; $1.60 same listing (Top pick, LAST DAY); $1.77 Mesh Cargo Net; $1.81 elastic straps; $1.84 elastic straps.
10. Snips ($7.58): $4.49 Heavy Aviation Shears (OUDISI), Local; $4.49 Four Of Shears, Local; $4.49 Heavy-Duty Industrial Metal Scissors, Local; $4.49 Metal Cutter Scissors, Local; $4.49 Versatile Metal Scissors, Local.
16. ESP32-C3 ($11.25/6-pack): $2.83 1pc Type-C ESP32-C3; $3.34 ESP32-C3 Super Mini; $6.46 1/2/3pcs; $6.82 2pcs Supermini; $8.03 3pcs Mini, Local.

## Per-seller shipping terms (15 distinct sellers)
- SJTJ Selection (local): FREE shipping on $30.00+ from this seller; $2.99 standard below $30. Fastest 1 biz day.
- Five Plus Shop (local): same — free $30+, else $2.99. Fastest 2 biz days.
- All 13 cross-border sellers (Wanjiang Sea, Jinfei Preferred Selection, LAMMY Stationery, Fortunate O, Brayden, NEHANI, GlobalTreasureGoods, Junhao Department products, BOLTAVE, myproselection, WORKBENCH, Jack Home Shop, LIN Brand tools): "Free shipping for this item"; "Min. order value: $20.00"; fastest 5 biz days. Below-minimum fee NOT shown on listings (calculated at checkout).

## Coupons
- UNUSED: NONE. Unused tab empty (only promo banners / affiliate offers).
- USED (last 3 months): $12 off $12.01+ (US40, Aug 17–24, used); $5 off $20+ excl. seller-shipped (NoRush24, Aug 5–7, used); 20% off no-min capped $20 (TemuCS03, Jul 29–Aug 5, used x2); 20% off no-min capped $20 (Jul 29–Aug 5, used).
- EXPIRED: $2 off $2.01+ (cpn8202, Sep 11–23); $93 off $500+ (getcp4023); $60 off $300+ (getcp4021); $40 off $200+ (getcp4029); $26 off $130+ (getcp4028); $20 off $100+ (getcp40214); $16 off $80+ (getcp40215); $9 off $60+ (getcp40216); $10 off $60+ (uscpn60, Aug 15–Sep 23).

## Optimization notes (2026-09-27)
- Welder swap: $15.41 (SJTJ) → $11.14 equivalent (DEXIMRO, Local) saves ~$4.27. USB charging NOT verified on any listing — must confirm before buying (Gustavo's requirement: cordless + USB, ≤$5 premium over wired).
- 9 checked items ≈ $57.57 → ~$53.30 after welder swap. Shipping: 8 overseas items total $42.16 — clears the $20 minimum IF the "Ships from Temu" cart grouping means consolidated cross-border shipping (likely, given the cart UI). Welder is the only checked local-seller item → $2.99 (under $30). Est. optimized total ≈ $56.29 + tax vs ≈ $60.56 as-is.
- No unused coupons → coupon trigger has nothing to arm on currently.
- Price gap vs US retail: cordless USB models $37–47 at US retailers vs $11–15 on Temu — verify specs; may not be apples-to-apples (quality, true USB-C, battery).
- Gustavo's welder requirements: cordless + USB charging, ≤~$5 premium over wired; two-prong hot-stapler type; staples are metal (stainless wave).
