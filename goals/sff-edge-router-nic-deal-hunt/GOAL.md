# SFF edge router + NIC deal hunt

Goal ID: goal_c28838f509a8
Goal slug: sff-edge-router-nic-deal-hunt

## Description
Find a cheap used small-form-factor desktop (Dell OptiPlex, HP EliteDesk/ProDesk, or Lenovo ThinkCentre with 8th–10th gen Intel i5/i7) plus a genuine low-profile Intel NIC (i350-T2/T4 or i226-V) to build an always-on home edge router and infrastructure gateway. Everything must land under hard price ceilings, verified against strict compatibility rules.

## Where this stands
- Created 2026-10-02 from Gustavo's detailed spec (he explicitly dropped the JSON output format — report in prose).
- This refines his earlier (2026-09-27) procurement need: "a light computer (thin client / mini PC) OR a managed switch for building a home router." He has now specified SFF + dedicated NIC.

## Constraints
- Hard ceilings (delivered): SFF $110 (must have 16GB RAM to justify >$90); i350-T2 $28; i350-T4 $38; i226-V single-port $30; i226-V dual-port $45 (revised 2026-10-12).
- Deal cutoffs: 8th/9th-gen SFF ≤$70; 10th-gen SFF ≤$78; i350-T2 ≤$22; i350-T4 ≤$30; i226-V single-port ≤$30; i226-V dual-port ≤$45 (revised 2026-10-12).
- No F/KF CPUs, no AMD, no 6th/7th gen, no Micro/Tiny/USFF, no MT towers, no locked BIOS.
- NIC must include low-profile bracket; no Broadcom/Mellanox/Realtek.
- Read-only: never message sellers, bid, or buy.
- Gustavo's prefs (2026-10-05): has a spare drive — disk/SSD in listing is worthless to him. Prefers better CPU over more RAM. Workload = Proxmox host: OPNsense VM (routing, NIC passthrough) + infra LXC sidecars (Tailscale, OCR/Paperless-class, etc.); ~1 core reserved for routing, rest for infra.

## Plan
- 3-hour deal watch cron over Facebook Marketplace (Chicago 60mi) + eBay search snapshots.
- 2026-10-05: eBay leg MOVED to Gustavo's VPS via bridge outbox (msg_56a74e12d0bd8ca5) — his agents run the eBay sweep through his eBay API, hits come back via Faifo intake (tier2 -> Telegram card). My cron keeps FB Marketplace only; drop the eBay snapshot leg on next cron edit.
- 2026-10-05 BUG (reported via outbox msg_a73a8fc727cb1a50): Scout tc values exclude shipping. Item 800499410316 showed tc $65.00 but is $65 + $40 shipping = $105 delivered. All deal-line classifications suspect until re-sweep with shipping-inclusive totals. Shortlist on hold.
- 2026-10-05: local-pickup legs APPROVED by Gustavo and routed to system_developer via relay_agent (outbox msg_3942931a36dec2ee). Scope: SFF + NIC, within ~40mi of 60640, delivered = item price. Fixes the shipping problem structurally.
- Seen list: hidden_files/sff-nic-seen.json.
- Report only genuine qualifiers: what it is, price vs benchmark, location, pass/fail reason, URL.
