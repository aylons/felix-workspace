    1│# MEMORY.md
    2│
    3│<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->
    4│
    5│## Facts
    6│- The assistant's name is Felix.
    7│- Gustavo is a communications engineer by training, with 14 years working in Project Accelerators; deep background in RF, digital signal processing, and FPGAs. He was part of the industry discussions when Zigbee and Bluetooth were proposed and rolled out ~20 years ago (2026-09-26). Speak to him peer-to-peer on comms/RF/home-automation-protocol topics — never explain basic protocols like Zigbee or Bluetooth to him.
    8│- Picked up the $60 used Homegear 110-inch 16:9 motorized projector screen from Junhui Luo in Glenview on 2026-09-25 (Gustavo arrived ~4:44pm in the Honda Fit); Junhui offered a refund if the motor doesn't work.
    9│- Gustavo set a hard cap of $100 for used or deal listings for the motorized projector screen; above that, he prefers to wait or buy a new one.
   10│- Gustavo ruled Amazon out of the motorized projector screen search, saying there was nothing at that size under about $100–$120 even on deal.
   11│- Gustavo is hunting an NVIDIA GPU with at least 12GB VRAM for under $250 all-in (hard ceiling; excludes listings at $250+). He says he is not charged sales tax on eBay purchases, so eBay totals are bid + shipping only. On 2026-09-26 he ruled out ALL RTX 2060 cards (including 12GB variants) — hunt is now effectively RTX 3060 12GB or better.
   12│
   13│## Preferences
   14│- Gustavo wants assistant replies read aloud as audio when he is driving and cannot read the screen.
   15│- Gustavo wants any RF bridge he uses to be local-only, with no reliance on a third-party cloud.
   16│- When a deal listing needs a detail verified with the seller (e.g., a thermostat's exact model number), Gustavo wants Felix to draft the seller message, show it for approval, send it, and report back on the answer. Streamlined flow (agreed 2026-09-26): show the exact draft text, and the client approval card is the single confirmation — no separate "Send it" in chat needed.
   17│- Gustavo uses Gemini in parallel for procurement drafting and treats Felix as the second opinion: he brings Gemini-drafted seller questions into the chat for Felix to evaluate before anything goes out.
   18│- Gustavo signs in to AliExpress with gustavo@aylons.com and authenticates with a password or passkey.
   19│- Gustavo authorized Felix to solve AliExpress's 'drag the slider' verification checks on his behalf (scoped to AliExpress sign-in/checkout flows).
   20│- When the client offers an 'allow all the time' option for the AliExpress login credential, Gustavo wants that standing authorization (2026-09-26; he prefers automating logins as much as possible).
   21│
   22│## Commitments
   23│- Gustavo drives (or has access to) a Honda Fit; he checked whether the 110-inch screen would fit in it ahead of the Glenview pickup.
   24│- Gustavo plans to give a birthday gift to a friend on Sunday morning, 2026-09-27; her birthday has already passed.
   25│- Gustavo asked Felix to help him sell an item (2026-09-26); the item wasn't specified yet, and Felix's question asking what he's selling was still unanswered.
   26│- Thermostat hunt: awaiting the ADT seller's model-number answer (FB Marketplace, $30, Gurnee). If the model is a compatible local unit (e.g. CT100), follow up in casual tone asking whether the wiring backplate is included and whether it has been factory-reset/excluded from the old Z-Wave network. (Adapted from Gemini's verification questions, held in reserve per 2026-09-26.)
   27│
   28│## Purchases
   29│- AliExpress home-automation order completed 2026-09-26 via PayPal ($51.67 total, funded through PayPal by his Capital One Savor Mastercard ••3266): ESP32-C3 SuperMini ($4.09, ref 8214919963352736), Tuya temp/humidity puck ($5.98, ref 8214919963372736), 4× Tuya Zigbee US power-monitoring plugs ($41.60, ref 8214919963392736). All in "Processing"; plugs est. delivery Oct 8, 2026 (ships in ~13 days). The $1.35 MAX485 module order expired unpaid during the PayPal 2FA delay — Gustavo approved re-ordering it only if the price is still ~$1.35 (go-ahead threshold $1.50 all-in).
   30│## Home automation build (from his 2026-09-26 procurement spec)
   31│- Upstairs zoning will use smart vents at the floor registers (Flair or Keen Home, 3x), not in-duct dampers — no duct surgery. Register size TBD: he needs to pull the registers in Leo's room, the Yellow room, and the living room/hallway to confirm 4"x10" vs 4"x12".
   32│- Full BOM (8 line items) saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md: smart vents, wide-range lux sensors, Zigbee DS18B20 plenum probes, temp/humidity puck, mmWave presence sensors, power-monitoring plugs, ESP32+MAX485 water-heater serial bridge, 1/2" motorized brass ball valve for a hot water purge loop.
   33│- AliExpress aggregate order list: ~/workspace/goals/home-automation-deal-radar/files/aliexpress-order-list.md (created 2026-09-26) — 4× Tuya Zigbee 20A power-monitoring plugs, 1× TS0201-style temp/humidity puck, ESP32-C3 + MAX485 set; est. ~$48 total, all displayed prices need re-verification at checkout (Zigbee variants must be selected). Probe-only DS18B20 ($9.24) rejected — needs a separate Zigbee controller head, blows the per-unit cap.
   34│- Plans ~16 new Zigbee endpoints on the Raspberry Pi 4 coordinator; pair mains-powered routers (the 4 plugs) first.
   35│- Rejected the RenewAire HE3XIN ERV ($349.99, untested/as-is, eBay 377039105108) on 2026-09-26 — commercial-sized unit, far too large for the house. Residential ERV/HRV stays on the radar.
   36│- Interested in the Broan ONE BLP150E75NS-PC ERV (150 CFM residential unit, new, $250 in Addison IL ~19 miles away), listed since 2026-09-12 with 'bulk discounts'; working theory is a contractor liquidating over-ordered job stock from a multi-family project — he asked why a new unit sells at that price.
   37│- Awaiting the Broan ERV seller's reply: with Gustavo's explicit approval, a Marketplace message was sent on 2026-09-26 asking whether the unit is sealed or open, what filters/manual/mounting hardware are included, and whether any manufacturer warranty applies.
   38│