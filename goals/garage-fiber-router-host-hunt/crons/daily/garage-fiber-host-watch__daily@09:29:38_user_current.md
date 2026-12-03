---
id: garage-fiber-host-watch
title: Garage fiber-router host watch (daily, free/very cheap)
enabled: true
owner: goal:garage-fiber-router-host-hunt
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 09:29:38
timeout_secs: 1800
delivery:
  - chat_id: f2b35dd2-ce30-43ed-ad03-d59e695dee31
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"f2b35dd2-ce30-43ed-ad03-d59e695dee31","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"23f874c8-d2e4-4ce7-aade-acd471d25a5d"}'
  presentation_locale: en-US
---
Recurring read-only hunt for a cheap host computer for Gustavo's garage router / bench box (garage subnet behind a house-to-garage fiber link chosen for galvanic isolation). No rush. Owner: tracked item "Garage fiber-router host hunt" (goal:garage-fiber-router-host-hunt). Keep all bookkeeping (seen-list, run notes) in workspace/goals/garage-fiber-router-host-hunt/hidden_files/ — start by reading any seen-list there, and update it each run so a listing is never reported twice.

PRICE GATE (tightened by Gustavo 2026-12-02, after passing on a $50 Precision T3500 as a bit too expensive): report ONLY listings that are FREE or $25 or under. No higher-price exceptions for any branch.

VALUE ASSESSMENT (Gustavo's standing rule, 2026-12-02 — applies to EVERY candidate, free ones included): nothing is really free, and this box runs 24/7. Every report must include a value assessment, not just a price:
- Estimated idle watts for the model/CPU class, labelled as an estimate with its basis. Rule of thumb: 1 W always-on ≈ 8.8 kWh/yr ≈ $1.30/yr at $0.15/kWh — so yearly electricity ≈ idle watts × $1.30.
- Reference points: Elite 8300 CMT / ThinkCentre M92p Tower (Ivy Bridge i5) idle ~25–35 W ≈ $33–46/yr. OptiPlex 7010/9010 MT similar. Precision T3500 / HP Z400 (Xeon 5500-series, X58) idle ~80–100 W ≈ $105–130/yr; dual-socket T5500 / Z600 ~110–140 W ≈ $145–185/yr.
- A clear verdict — worth it / marginal / pass despite the price — weighing purchase price PLUS yearly running cost against the alternatives. A free workstation-class box that burns $80+/yr more than a free Ivy Bridge tower is the expensive option, and the assessment must say so. Note heat and fan noise when they matter for a garage bench box.

CORRECTED PREMISE (photos confirmed 2026-12-01): the free "SFP cards" from the work discard pile are QLogic ISP2532 8Gb Fibre Channel HBAs (PCIe x8, single + dual port). Fibre Channel is storage, NOT Ethernet — they cannot make the house-garage IP link in any host, so do NOT hunt for hosts "for the FC cards". What the garage host actually needs slots for:
- PCIe x8/x16 (electrical x8 preferred): a future Ethernet SFP+ NIC for the fiber link (Intel X520 / Mellanox ConnectX-3 class), and/or the free Intel X540-T2 dual 10GBASE-T cards from the same pile.
- One full-height conventional PCI slot (bonus, strongly preferred): the free Linksys WMP600N Wireless-N PCI card Gustavo wants to try as garage WiFi. This is the ONLY reason PCI matters — universal-PCI towers below are first picks because they have both.
If a photo of a different, genuinely-Ethernet SFP card arrives later, Gustavo will say so in chat and this job gets re-specified again.

WHAT QUALIFIES — verify slot counts from the model's published specs before reporting; do not infer slots from a listing photo alone. Drive/SSD is worthless (Gustavo has spares); CPU/RAM beyond the minimums below adds little.

Branch A — universal-PCI towers (primary, have PCIe + PCI):
- HP Compaq Elite 8300 Convertible MiniTower (CMT only — NOT SFF, NOT USDT): i5-3470/3570 or i7, 4GB RAM minimum (8GB preferred). Report if FREE, or $25 or under.
- Lenovo ThinkCentre M92p or M91p Tower (NOT SFF, NOT Tiny): same CPU/RAM/price gates as above.
- Dell OptiPlex 7010 or 9010 MiniTower: only 1 PCI slot, so report ONLY if free or $20 or under.
- Generic fallback: any full-height tower with 2+ full-length conventional PCI slots AND at least 1 PCIe x16/x4 slot, 2nd-gen Intel Core i3/i5/i7 or later, free or $25 or under (free qualifies at any spec).

Branch B — PCI-X workstations (secondary, also carry PCIe + legacy PCI):
- Dell Precision T3500 / T5500, HP Z400 / Z600: report if free, or $25 or under. Their idle draw (see VALUE ASSESSMENT) means the assessment verdict will usually be "pass" unless the price is $0 and nothing in Branch A is around — say so plainly when reporting one.

REJECT: SFF / USFF / Tiny / Mini / micro PCs (low-profile or no PCI), laptops, towers with no conventional PCI slot, machines with a locked BIOS, and — if priced above $0 — machines with no power supply or no evidence they power on.

WHERE: Facebook Marketplace (Chicago, 60 mi radius around 60640), Craigslist Chicago (free + computers sections), OfferUp, and eBay only when local pickup or the delivered total stays under the price gate above. Rotate a few model-specific queries each run rather than trying every query every day.

HARD LIMITS: Read-only. Never message a seller, bid, buy, or share any of Gustavo's private information.

REPORTING: Report only NEW qualifying listings not in the seen-list, each with: model and form factor, CPU/RAM if stated, how the PCI/PCI-X slot count was verified, price, location/distance, the listing link, AND the value assessment described above (idle watts estimate, yearly electricity cost, verdict). If a run finds no new qualifiers, produce no user-facing report for that run. Stop condition: Gustavo confirms he has a host, or asks for the hunt to stop — he will say so in chat; until then keep the daily cadence.
