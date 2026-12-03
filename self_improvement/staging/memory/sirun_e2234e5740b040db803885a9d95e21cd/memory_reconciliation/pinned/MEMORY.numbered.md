    1│# MEMORY.md
    2│
    3│<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->
    4│
    5│## Facts
    6│- The assistant's name is Felix.
    7│- Gustavo's agent setup (2026-09-26): Ollama agents were removed from the VPS; they will run on his local machine once he acquires the GPU (this is a second driver for the RTX 3060 12GB hunt). For now he uses commercial coding agents: opencode and Google Antigravity.
    8│- Agent bridge is LIVE (2026-09-27): mailbox deployed on the VPS at https://ssh.aylons.com (nginx reverse proxy -> 127.0.0.1:8471, felix-bridge systemd service). Bearer token stored only at ~/.config/felix-bridge/token (mode 600) — never write the token value into memory or logs. Cron `bridge-inbox-poll` polls the inbox every 5 min and triages messages. His agents post via: curl -sS -X POST "$BRIDGE_URL/v1/inbox" -H "Authorization: Bearer $BRIDGE_TOKEN" -H 'Content-Type: application/json' -d '{"from":"<agent>","body":"..."}'. Full round trip verified 2026-09-27. Felix built and end-to-end tested an agent-bridge scaffold at ~/workspace/agent-bridge/ (mailbox_server.py — stdlib-only Python authenticated inbox/outbox REST API with bearer token, JSON persistence, exactly-once delivery via ack — runs on the VPS; poll_inbox.py polls the inbox from Felix's side about every 5 minutes from a cron; README.md documents architecture, API spec, systemd unit, Caddy TLS one-liner, and agent usage examples). Design: the VPS is just a dumb relay — Gustavo's local agents POST to the mailbox outbound from his LAN (no inbound holes needed) and Felix polls it.
    9│- Gustavo is a communications engineer by training, with 14 years working in Project Accelerators; deep background in RF, digital signal processing, and FPGAs. He was part of the industry discussions when Zigbee and Bluetooth were proposed and rolled out ~20 years ago (2026-09-26). Speak to him peer-to-peer on comms/RF/home-automation-protocol topics — never explain basic protocols like Zigbee or Bluetooth to him.
   10│- Picked up the $60 used Homegear 110-inch 16:9 motorized projector screen from Junhui Luo in Glenview on 2026-09-25 (Gustavo arrived ~4:44pm in the Honda Fit); Junhui offered a refund if the motor doesn't work.
   11│- Gustavo set a hard cap of $100 for used or deal listings for the motorized projector screen; above that, he prefers to wait or buy a new one.
   12│- Gustavo ruled Amazon out of the motorized projector screen search, saying there was nothing at that size under about $100–$120 even on deal.
   13│- Gustavo is hunting an NVIDIA GPU with at least 12GB VRAM for under $250 all-in (hard ceiling; excludes listings at $250+). He says he is not charged sales tax on eBay purchases, so eBay totals are bid + shipping only. On 2026-09-26 he ruled out ALL RTX 2060 cards (including 12GB variants) — hunt is now effectively RTX 3060 12GB or better.
   14│- Gustavo's paired Android phone is a Pixel 11 Pro. This came from the paired-device listing and Pixel 11 Pro security alert chat when the user asked for agent-bridge SSH and VPS setup, recorded 2026-09-27.
   15│- Gustavo built his own deal-scouting bot, 'procurement scout', that searches Facebook Marketplace, eBay, and other suppliers; it already landed him a good deal on a motherboard with 32GB RAM.
   16│- 'Providence' was an autocorrect glitch, not the system's name — his procurement system is a component of the broader tổ ấm system.
   17│- Gustavo accesses eBay through an API.
   18│- His proposed procurement split: he covers DigiKey, Mouser, McMaster-Carr, and SupplyHouse himself, and he wants Felix's side to cover Facebook Marketplace, eBay, and AliExpress (proposal, not yet implemented).
   19│- He describes himself as a hardware and firmware engineer.
   20│- His VPS has great network latency to his house.
   21│
   22│## Preferences
   23│- Gustavo wants assistant replies read aloud as audio when he is driving and cannot read the screen.
   24│- Gustavo wants any RF bridge he uses to be local-only, with no reliance on a third-party cloud.
   25│- When a deal listing needs a detail verified with the seller (e.g., a thermostat's exact model number), Gustavo wants Felix to draft the seller message, show it for approval, send it, and report back on the answer. Streamlined flow (agreed 2026-09-26): show the exact draft text, and the client approval card is the single confirmation — no separate "Send it" in chat needed.
   26│- Gustavo uses Gemini in parallel for procurement drafting and treats Felix as the second opinion: he brings Gemini-drafted seller questions into the chat for Felix to evaluate before anything goes out.
   27│- Gustavo signs in to AliExpress with gustavo@aylons.com and authenticates with a password or passkey.
   28│- Gustavo authorized Felix to solve AliExpress's 'drag the slider' verification checks on his behalf (scoped to AliExpress sign-in/checkout flows).
   29│- When the client offers an 'allow all the time' option for the AliExpress login credential, Gustavo wants that standing authorization (2026-09-26; he prefers automating logins as much as possible).
   30│
   31│## Commitments
   32│- Plan for 2026-09-28: structure the agent info-exchange system (what's needed, where to buy, what was found). Name decided 2026-09-27: **Faifo** (after the old trading-port name for Hội An, Vietnam — Gustavo's pick; replaces the 'DeadDrop' seed and the rejected 'Bazaar'). Architecture note 2026-09-27: Felix's browser tasks are fixed server-side Chromium with no proxy/cookie-import primitives and can't join Gustavo's tailnet, so bot-aggressive sites (Temu) are better browsed by Gustavo's local agents (right IP + real session) with findings posted to Faifo; Felix directs the source jobs and judges results centrally.
   33│- Faifo vs bridge (decided 2026-09-27): Faifo will be a SEPARATE channel from Felix's general-purpose bridge to the VPS. Faifo is procurement-specific, with explicitly stated protocols (including file-transfer protocols) and a well-thought-out state machine. Goes on the 2026-09-28 design agenda.
   34│- Google Voice line (+1 872****667) receives Temu OTP SMS; Gustavo believes GV messages can be piped into the mailbox automatically — candidate automation to close the OTP loop without him pasting codes.
   35│- NEW procurement need (2026-09-27, ~03:41): a light computer (thin client / mini PC) OR a managed switch for building a home router. To be folded into the procurement system design on 2026-09-28.
   36│- Gustavo drives (or has access to) a Honda Fit; he checked whether the 110-inch screen would fit in it ahead of the Glenview pickup.
   37│- Birthday gift for his friend (woman in her 30s, dog, likes self-care): purchased 2026-09-26 — self-care items from a nail salon/spa near home, under the $25 budget. Delivering Sunday morning 2026-09-27; her birthday had already passed.
   38│- Gustavo asked Felix to help him sell an item (2026-09-26); the item wasn't specified yet, and Felix's question asking what he's selling was still unanswered.
   39│- Thermostat hunt: the $30 Gurnee ADT thermostat is an ADT B36-T10-RB (Alarm.com ADC-T2000, Z-Wave Plus, fully local via Z-Wave JS) — judged compatible with Gustavo's system (2026-09-26). The follow-up was sent asking only whether the wiring backplate is included; the factory-reset/Z-Wave-exclusion questions are held back for later. Awaiting the seller's reply.
   40│
   41│## Purchases
   42│- AliExpress home-automation order completed 2026-09-26 via PayPal ($51.67 total, funded through PayPal by his Capital One Savor Mastercard ••3266): ESP32-C3 SuperMini ($4.09, ref 8214919963352736), Tuya temp/humidity puck ($5.98, ref 8214919963372736), 4× Tuya Zigbee US power-monitoring plugs ($41.60, ref 8214919963392736). All in "Processing"; plugs est. delivery Oct 8, 2026 (ships in ~13 days). The $1.35 MAX485 module order expired unpaid during the PayPal 2FA delay — Gustavo approved re-ordering it only if the price is still ~$1.35 (go-ahead threshold $1.50 all-in); a 2026-09-26 re-check found $1.22 + $1.99 shipping ($3.34 total), over the gate, so it was left in the cart and the call is Gustavo's.
   43│## Home automation build (from his 2026-09-26 procurement spec)
   44│- Upstairs zoning will use smart vents at the floor registers (Flair or Keen Home, 3x), not in-duct dampers — no duct surgery. Register size TBD: he needs to pull the registers in Leo's room, the Yellow room, and the living room/hallway to confirm 4"x10" vs 4"x12".
   45│- Full BOM (8 line items) saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md: smart vents, wide-range lux sensors, Zigbee DS18B20 plenum probes, temp/humidity puck, mmWave presence sensors, power-monitoring plugs, ESP32+MAX485 water-heater serial bridge, 1/2" motorized brass ball valve for a hot water purge loop.
   46│- AliExpress aggregate order list: ~/workspace/goals/home-automation-deal-radar/files/aliexpress-order-list.md (created 2026-09-26) — 4× Tuya Zigbee 20A power-monitoring plugs, 1× TS0201-style temp/humidity puck, ESP32-C3 + MAX485 set; est. ~$48 total, all displayed prices need re-verification at checkout (Zigbee variants must be selected). Probe-only DS18B20 ($9.24) rejected — needs a separate Zigbee controller head, blows the per-unit cap.
   47│- Plans ~16 new Zigbee endpoints on the Raspberry Pi 4 coordinator; pair mains-powered routers (the 4 plugs) first.
   48│- Rejected the RenewAire HE3XIN ERV ($349.99, untested/as-is, eBay 377039105108) on 2026-09-26 — commercial-sized unit, far too large for the house. Residential ERV/HRV stays on the radar.
   49│- The Broan ONE BLP150E75NS-PC ERV (150 CFM residential unit, new, $250 in Addison IL) was marked sold on 2026-09-26 — no longer available. A hail-mary message asking the seller whether any more units are available is drafted but unsent, awaiting Gustavo's approval.
   50│
   51│## Preferences
   52│- Gustavo wants Felix to push back and keep him grounded, not flatter him (2026-09-27): when he shares a win or an idea, say what's genuinely strong AND where the holes are. He believes AI flattery makes humans overestimate their abilities, and wants explicit intellectual honesty over agreeableness. If caught being sycophantic, own it plainly.
   53│