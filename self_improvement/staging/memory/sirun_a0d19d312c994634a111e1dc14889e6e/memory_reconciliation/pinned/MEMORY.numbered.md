    1│# MEMORY.md
    2│
    3│<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->
    4│
    5│## Facts
    6│- The assistant's name is Felix.
    7│- Gustavo's agent setup (2026-09-26): Ollama agents were removed from the VPS; they will run on his local machine once he acquires the GPU (this is a second driver for the RTX 3060 12GB hunt). For now he uses commercial coding agents: opencode and Google Antigravity.
    8│- Gustavo is a communications engineer by training, with 14 years working in Project Accelerators; deep background in RF, digital signal processing, and FPGAs. He was part of the industry discussions when Zigbee and Bluetooth were proposed and rolled out ~20 years ago (2026-09-26). Speak to him peer-to-peer on comms/RF/home-automation-protocol topics — never explain basic protocols like Zigbee or Bluetooth to him.
    9│- Picked up the $60 used Homegear 110-inch 16:9 motorized projector screen from Junhui Luo in Glenview on 2026-09-25 (Gustavo arrived ~4:44pm in the Honda Fit); Junhui offered a refund if the motor doesn't work.
   10│- Gustavo set a hard cap of $100 for used or deal listings for the motorized projector screen; above that, he prefers to wait or buy a new one.
   11│- Gustavo ruled Amazon out of the motorized projector screen search, saying there was nothing at that size under about $100–$120 even on deal.
   12│- Gustavo is hunting an NVIDIA GPU with at least 12GB VRAM for under $250 all-in (hard ceiling; excludes listings at $250+). He says he is not charged sales tax on eBay purchases, so eBay totals are bid + shipping only. On 2026-09-26 he ruled out ALL RTX 2060 cards (including 12GB variants) — hunt is now effectively RTX 3060 12GB or better.
   13│
   14│## Preferences
   15│- Gustavo wants assistant replies read aloud as audio when he is driving and cannot read the screen.
   16│- Gustavo wants any RF bridge he uses to be local-only, with no reliance on a third-party cloud.
   17│- When a deal listing needs a detail verified with the seller (e.g., a thermostat's exact model number), Gustavo wants Felix to draft the seller message, show it for approval, send it, and report back on the answer. Streamlined flow (agreed 2026-09-26): show the exact draft text, and the client approval card is the single confirmation — no separate "Send it" in chat needed.
   18│- Gustavo uses Gemini in parallel for procurement drafting and treats Felix as the second opinion: he brings Gemini-drafted seller questions into the chat for Felix to evaluate before anything goes out.
   19│- Gustavo signs in to AliExpress with gustavo@aylons.com and authenticates with a password or passkey.
   20│- Gustavo authorized Felix to solve AliExpress's 'drag the slider' verification checks on his behalf (scoped to AliExpress sign-in/checkout flows).
   21│- When the client offers an 'allow all the time' option for the AliExpress login credential, Gustavo wants that standing authorization (2026-09-26; he prefers automating logins as much as possible).
   22│
   23│## Commitments
   24│- Gustavo drives (or has access to) a Honda Fit; he checked whether the 110-inch screen would fit in it ahead of the Glenview pickup.
   25│- Birthday gift for his friend (woman in her 30s, dog, likes self-care): purchased 2026-09-26 — self-care items from a nail salon/spa near home, under the $25 budget. Delivering Sunday morning 2026-09-27; her birthday had already passed.
   26│- Gustavo asked Felix to help him sell an item (2026-09-26); the item wasn't specified yet, and Felix's question asking what he's selling was still unanswered.
   27│- Thermostat hunt: the $30 Gurnee ADT thermostat is an ADT B36-T10-RB (Alarm.com ADC-T2000, Z-Wave Plus, fully local via Z-Wave JS) — judged compatible with Gustavo's system (2026-09-26). The follow-up was sent asking only whether the wiring backplate is included; the factory-reset/Z-Wave-exclusion questions are held back for later. Awaiting the seller's reply.
   28│
   29│## Purchases
   30│- AliExpress home-automation order completed 2026-09-26 via PayPal ($51.67 total, funded through PayPal by his Capital One Savor Mastercard ••3266): ESP32-C3 SuperMini ($4.09, ref 8214919963352736), Tuya temp/humidity puck ($5.98, ref 8214919963372736), 4× Tuya Zigbee US power-monitoring plugs ($41.60, ref 8214919963392736). All in "Processing"; plugs est. delivery Oct 8, 2026 (ships in ~13 days). The $1.35 MAX485 module order expired unpaid during the PayPal 2FA delay — Gustavo approved re-ordering it only if the price is still ~$1.35 (go-ahead threshold $1.50 all-in); a 2026-09-26 re-check found $1.22 + $1.99 shipping ($3.34 total), over the gate, so it was left in the cart and the call is Gustavo's.
   31│## Home automation build (from his 2026-09-26 procurement spec)
   32│- Upstairs zoning will use smart vents at the floor registers (Flair or Keen Home, 3x), not in-duct dampers — no duct surgery. Register size TBD: he needs to pull the registers in Leo's room, the Yellow room, and the living room/hallway to confirm 4"x10" vs 4"x12".
   33│- Full BOM (8 line items) saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md: smart vents, wide-range lux sensors, Zigbee DS18B20 plenum probes, temp/humidity puck, mmWave presence sensors, power-monitoring plugs, ESP32+MAX485 water-heater serial bridge, 1/2" motorized brass ball valve for a hot water purge loop.
   34│- AliExpress aggregate order list: ~/workspace/goals/home-automation-deal-radar/files/aliexpress-order-list.md (created 2026-09-26) — 4× Tuya Zigbee 20A power-monitoring plugs, 1× TS0201-style temp/humidity puck, ESP32-C3 + MAX485 set; est. ~$48 total, all displayed prices need re-verification at checkout (Zigbee variants must be selected). Probe-only DS18B20 ($9.24) rejected — needs a separate Zigbee controller head, blows the per-unit cap.
   35│- Plans ~16 new Zigbee endpoints on the Raspberry Pi 4 coordinator; pair mains-powered routers (the 4 plugs) first.
   36│- Rejected the RenewAire HE3XIN ERV ($349.99, untested/as-is, eBay 377039105108) on 2026-09-26 — commercial-sized unit, far too large for the house. Residential ERV/HRV stays on the radar.
   37│- The Broan ONE BLP150E75NS-PC ERV (150 CFM residential unit, new, $250 in Addison IL) was marked sold on 2026-09-26 — no longer available. A hail-mary message asking the seller whether any more units are available is drafted but unsent, awaiting Gustavo's approval.
   38│