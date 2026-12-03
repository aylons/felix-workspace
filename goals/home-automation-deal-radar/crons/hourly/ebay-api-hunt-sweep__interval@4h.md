---
id: ebay-api-hunt-sweep
title: eBay API hunt sweep — Felix-direct (every 4h)
enabled: true
owner: goal:home-automation-deal-radar
mode: task
schedule:
  kind: interval
  timezone: America/Chicago
  at: 2026-12-02T21:41:23
  every: 4h
timeout_secs: 3600
delivery:
  - chat_id: 7b7487f7-2d46-4048-b6d9-cb6ef211365e
metadata:
  originating_chat_context_json: '{"chat_id":"7b7487f7-2d46-4048-b6d9-cb6ef211365e","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"9da8f963ec573349"}'
  presentation_locale: en-US
---
eBay API hunt sweep — Felix-direct (ordered by Gustavo 2026-11-17, standing until Scout's captain/consult layer is fixed). Felix calls the eBay search API himself through the bridge dispatch (procedure scout.ebay.search_listings via ~/workspace/agent-bridge/felix_axi_dispatch.py). Do NOT use scout.consult / agent.dialog for this — the captain handler is degraded; the search API itself is healthy (verified 2026-11-17, ~1–2 s per call).

Steps:
1. Snapshot the previous results: rm -rf ~/workspace/ebay-coupon-hunt/raw_prev && cp -r ~/workspace/ebay-coupon-hunt/raw ~/workspace/ebay-coupon-hunt/raw_prev
2. Run: python3 ~/workspace/ebay-coupon-hunt/run_searches.py (runs the standing query set — Zigbee plugs, mmWave, lux, leak sensors, ZL1 bulbs, ZCOMBO, ESP32, microswitches, badge reels, Monsieur Madame lots, CatGenie, DJI Mic Mini, white robot vacuums). NOTE: the Keen vents query may still be in the query set — ignore any Keen results entirely; the need was filled Nov 23, 2026 (3 vents bought, order 06-15477-76696) and Gustavo directed the Keen line retired. NOTE: the Intel NIC queries were removed 2026-12-02 at Gustavo's direction — do not report NIC listings.
3. Diff the new raw/*.json against raw_prev/*.json per query slug by item ID. Only NEW listings count.
4. Judge new listings on delivered price (price + shipping) against these caps:
   - Zigbee power-monitoring plugs (ThirdReality, SONOFF S31, IKEA TRETAKT): ≤ $10 each.
   - mmWave presence (SONOFF SNZB-06P, Tuya Zigbee mmWave): ≤ $22.
   - THIRDREALITY ZL1 bulbs: flag under $7.50/bulb delivered.
   - First Alert ZCOMBO smoke+CO: flag any new listing with its price (value judged by remaining life).
   - CatGenie 120 (head or full unit): flag any new listing.
   - Monsieur Madame French book lots: flag under $2/book delivered.
   - DJI Mic Mini: flag under $79.
   - WHITE ROBOT VACUUM with the X40-class feature set (slugs dreame_x40_white, dreame_l40_white, dreame_x50_white, robot_white_feat; added 2026-12-01 at Gustavo's request, UPDATED by Gustavo 2026-12-01, ACTIVE ONLY through 2026-12-31): Hiển Anh wants a WHITE robot; the black X40 refurbished unit was already purchased on 2026-12-01, so this hunt now finds white candidates to propose to her — she decides whether white is worth the premium. Flag ANY new listing at ≤ $550 delivered ONLY IF it verifies against ALL of these MAIN characteristics: (a) white robot AND white dock, (b) camera-based navigation/obstacle avoidance (a camera-less model never qualifies — the L40 Ultra Gen2 is the standing example of a reject), (c) extendable/liftable mop that reaches edges, (d) hot-water mop self-washing at the dock, (e) auto-empty dock. Minor performance downgrades versus the X40 (lower suction, somewhat less hot water) are acceptable; a missing main feature is not. Dreame X40 Ultra / L40 Ultra / X50 Ultra in white are the expected matches; another brand qualifies only if every main characteristic checks out from the listing. Verify color and features from the listing title/photos before reporting; when in doubt, do not report. After 2026-12-31, ignore these slugs' results entirely.
   Note: scout.ebay.verify_item hard-codes a $75 ceiling and returns passed=false for pricier items on price alone — ignore its pass/fail; judge from the search result's own price, shipping, condition and seller data.
5. Report to the main chat ONLY new qualifying listings: what it is, delivered price, seller, and the listing link. If nothing new qualifies, stay silent. Either way, append a one-line run log to ~/memory/<today>.md.
6. Read-only: never buy anything, never message a seller. Purchases always need Gustavo's explicit approval with the live total.
