# SFF router + NIC procurement scout prompt (from Gustavo, 2026-10-02)

> 2026-10-14: TARGET B (NIC) RETIRED — Gustavo bought the NIC. Evaluate TARGET A (SFF) only; do not report NIC listings.

Objective: identify strictly compatible Small Form Factor (SFF) desktop units and dedicated low-profile PCIe Network Interface Cards (NICs) for an always-on home edge router and infrastructure gateway. Eliminate duds, proprietary traps, and overpriced listings. Read-only: never message sellers, bid, or buy.

## TARGET A: SFF Router Base Unit

1. FORM FACTOR:
- MUST be standard SFF desktop chassis: Dell OptiPlex (7060, 7070, 7080, 5060, 5070, 5080), HP EliteDesk/ProDesk (800 G4/G5/G6 SFF, 600 G4/G5/G6 SFF), or Lenovo ThinkCentre (M920s, M720s, M80s).
- REJECT Micro, Tiny, Mini, USFF (1-liter sealed boxes) — no low-profile PCIe slot.
- REJECT full-height MT (Mini-Tower) cases.
- REJECT motherboards without chassis, bare cases, or power adapters.

2. CPU & SILICON:
- Intel Core i5 or i7, 8th-Gen through 10th-Gen ONLY (e.g., i5-8500, i5-8500T, i7-8700, i5-9500, i5-10500, i5-10500T).
- MUST have integrated graphics (Intel QuickSync UHD 630).
- INSTANT DISQUALIFIER: any CPU ending in "F" or "KF" (i5-9400F, i5-8400F, i3-9100F…).
- REJECT 6th/7th-Gen Intel (i5-6500, i7-7700) — poor idle efficiency.
- REJECT AMD platforms for this node.

3. MEMORY & STORAGE:
- Minimum 8 GB DDR4 installed (prefer 16 GB).
- SSD/HDD presence OPTIONAL — user supplies his own drives. Do not penalize "No HDD / No SSD / Caddy Only" if priced accordingly.
- REJECT BIOS-locked, Computrace-active, password-locked, or "for parts / not working" units.

4. PRICE BENCHMARKS (delivered = item + shipping):
- 8th/9th-Gen SFF baseline floor: $81.00. Target deal cutoff: ≤ $70.00.
- 10th-Gen SFF baseline floor: $90.00. Target deal cutoff: ≤ $78.00.
- Hard ceiling: $110.00 delivered (must have 16 GB RAM to justify >$90).

## TARGET B: PCIe NIC

1. SILICON (genuine Intel only):
- Dual-port Gigabit: Intel i350-T2 (preferred) or Intel 82576 / 82575.
- Quad-port Gigabit: Intel i350-T4.
- Dual-port 2.5 GbE: Intel i225-V or Intel i226-V.
- INSTANT DISQUALIFIER: Broadcom BCM5706 / HP NC380T, Mellanox 10G/40G QSFP, Realtek USB/PCIe dongles.
- REJECT full-height-only server cards.

2. BRACKET (CRITICAL):
- MUST include a Low-Profile (half-height / 80mm) PCIe bracket.
- REJECT listings with only a standard full-height (120mm) bracket unless an LP bracket is explicitly included.

3. PRICE BENCHMARKS (delivered):
- i350-T2 (dual-port GbE, LP bracket): target ≤ $22.00 (hard limit $28.00).
- i350-T4 (quad-port GbE, LP bracket): target ≤ $30.00 (hard limit $38.00).
- i226-V (2.5G, LP bracket): single-port target ≤ $30.00; dual-port target ≤ $45.00 (revised 2026-10-12 — the old $28 dual-port gate was a 1G-era number, unrealistic for 2.5G silicon).

## NOTES
- Gustavo ignored the JSON output format — report in natural prose: what it is, price vs benchmark, location/distance, why it passes or fails, listing URL.
- Counterfeit risk on Intel NICs (esp. i350): prefer listings with clear chipset photos; flag suspicious no-name "for Intel" listings.
- Chinese marketplaces (2026-10-02 assessment): SFF desktops are a dead end from China (US off-lease market wins; freight kills it). For NICs, AliExpress has OEM pulls (HP NC365T = i350-T4, HP 361T/366T = i350-T2, Dell equivalents) at $15–25 — viable, but reject "new Intel retail" listings from Shenzhen (counterfeit risk: remarked chips, wrong PCI IDs). OEM pulls usually ship with full-height brackets, so LP bracket must be confirmed per listing. Temu/Banggood not worth it for NICs. Gustavo declined adding the AliExpress leg for now ("nevermind" 2026-10-02).
