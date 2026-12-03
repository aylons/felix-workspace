# Procurement Spec — North Side Redundant Ethernet — Stranded Cable Install
Received 2026-10-23 from Gustavo (pasted in ethernet side chat). Source file for the sourcing run + CSV deliverable.

CONFIRMED 2026-10-23 (Gustavo): the cable he opened IS stranded. A second cable will be installed as well — 2 cables in parallel for redundancy. Buy a bigger (3/4") bushing to fit both cables through one entry hole per wall (2 entries).
DECISION FLIP 2026-10-23 (Gustavo, on Felix's recommendation after he called out circular reasoning): EASIER wins — COUPLER is now PRIMARY, toolless JACKS are DROPPED from the buy. He has plenty of cable (factory-terminated patch cables from stock = zero termination work; conductor type/AWG become irrelevant). Entry must therefore PASS A PLUG: conduit/LB or weatherproof box, NOT the M25 gland (bare-cable only). Coupler buy = ZoeRax UTP 6-pack $5.91 (need 4, 2 spare). No stranded plug pack needed unless a stock cable length is wrong and he chooses to crimp a custom one.
STUB GEOMETRY FINAL 2026-10-23 (Gustavo): the conduit stub is PARTIAL — glued into the LB and spanning the exterior/weather layers, ending recessed inside the wall (about halfway, never reaching the faceplate plane). Cables run loose in the bay for the final stretch to the plate opening, which also frees faceplate placement from the hole's exact axis. No down-stub below the LB (its bottom hub is the drip mouth). Deburr the stub's inner mouth; foam around the stub at the sheathing plane. Cut rule: measure wall thickness at the hole, cut stub = thickness minus ~1".
ENTRY DECIDED 2026-10-23 (Gustavo): the LB assembly. Verified same-day: Menards Clybourn $17.42 for both entries (in stock), Lowe's Lincolnwood $21.48, HD Evanston has LB+adapters; his HD #8598 cannot complete it today. He also wants the option to pass USB power through the same LB later (leave a pull string; 3/4-in conduit bore fits 2x Ethernet + 1 USB sequentially; watch 5V drop over 10-15 m if powering a node).

Requester: Gustavo Bruno - Chicago (ZIP in spec says 60607 — WRONG, correct home ZIP is 60640, use 60640 for delivery estimates)
Qty logic: Need 4 jacks now (2 cables x 2 ends), plus spares. Redundancy run = 2 cables pulled together through an upgraded 3/4" entry (existing 1/2" coax bushing loose).
Existing cable: stranded Cat5e/Cat6 gray, north wall under vinyl lap, low UV, Chicago.

## 1) Tool-less keystone jacks for stranded (PRIMARY)
Cat6/Cat6A RJ45, toolless/tool-free, 180-degree, 23–26 AWG, MUST explicitly list "solid and stranded" or "stranded" — NOT solid-only. Gold-plated contacts (spec asks 50u, phosphor bronze — record what listing actually states), UTP, standard keystone plate fit, hinged cap that clamps wires in photo (not blade IDC only). Qty ≥10 total.
Approved product IDs (AliExpress, malformed ?productId= URLs in spec; real form /item/<id>.html): 3256808462670535, 3256812953659631, 3256806952693974, 3256806035483180, 3256808554528292 (Linkwylan — STP shielded, deviation from UTP spec).
Accept: title contains "Toolless" AND description mentions stranded 23–26 AWG.

## 2) RJ45 coupler keystone jacks F–F (BACKUP)
Cat6/Cat6A inline coupler, keystone form factor (NOT loose inline extender), female–female, UTP or STP OK, fits standard plate. Qty 6–10.
Approved IDs: 1005013307095332, 3256806546428433 (ZoeRax UTP), 1005006891567165 (ZoeRax), 3256812389988062, 1005013023346640 (ROVLL Cat7 shielded); Temu goods_id 606168932056884 (Flydreko 20-pack).

## 3) Ethernet surge protection x4
RJ45 gigabit SPD, IN/OUT, PoE/PoE+ (802.3af/at) compatible, ~10kA discharge, ground wire to real electrical ground, indoor IP20 OK (north side, indoor mount), DIN rail or inline. Install inside at entry, before jack in spec — see Felix topology flag in chat: an RJ45 SPD cannot sit inline before a punch/toolless keystone without a plug + patch loop; practical spot is socket → short patch → SPD → device, or a surface entry box.
Approved IDs: 3256813088961593 (E-series 10kA PoE), 1005011983205758 (A01E PoE). Newegg Ditek and Made-in-China/Telebahn links are reference only, OUT of the Temu/Ali/Banggood sourcing scope.
FELIX UPGRADE to spec criteria: spec only requires 1000Mbps, but Gustavo's standing envelope is 2.5 Gbps — flag any SPD rated only 1000Mbps/Cat5e as a 2.5G risk; prefer Cat6A/10G-rated units and record the exact bandwidth/category claim.
Qty: 4 units.

## 4) Entry hardware for 2 cables (REVISED TWICE 2026-10-23, Gustavo)
The Home Depot coax bushing in hand is REJECTED — feels too flimsy; push-in bushings OUT. Then: one-per-cable solutions REJECTED, and entry must be PICK-UP TODAY locally (not an AliExpress wait). AliExpress entry search STOPPED. Local same-day stock check running (Home Depot #8598 Lincoln & McCormick guest-mode first, then nearest Lowe's/Menards): Assembly A = 3/4" PVC conduit stub + LB body through the wall (expected winner; needs hole enlarged to ~1-1/8" for conduit OD); Assembly B = 1-gang weatherproof box + gasketed blank cover, cables exit the bottom; Part C = any single purpose-made 2-cable entry device / cord grip with ~13mm bundle clamp range stocked in store. The other 3 items (toolless jacks, couplers, SPDs) remain AliExpress/Temu/Banggood per spec.

## Delivery notes
AliExpress first, Temu second, Banggood third ONLY. Do not substitute solid-only punch jacks.
Final deliverable: CSV with item_type, qty, supplier, URL, price, ETA, spec_match (yes/no).
