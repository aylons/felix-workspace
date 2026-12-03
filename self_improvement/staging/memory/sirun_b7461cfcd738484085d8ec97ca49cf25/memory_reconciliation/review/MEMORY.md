# MEMORY.md

<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->

## Facts
- The assistant's name is Felix.
- Gustavo is a communications engineer by training, with 14 years working in Project Accelerators; deep background in RF, digital signal processing, and FPGAs. He was part of the industry discussions when Zigbee and Bluetooth were proposed and rolled out ~20 years ago (2026-09-26). Speak to him peer-to-peer on comms/RF/home-automation-protocol topics — never explain basic protocols like Zigbee or Bluetooth to him.
- Picked up the $60 used Homegear 110-inch 16:9 motorized projector screen from Junhui Luo in Glenview on 2026-09-25 (Gustavo arrived ~4:44pm in the Honda Fit); Junhui offered a refund if the motor doesn't work.
- Gustavo set a hard cap of $100 for used or deal listings for the motorized projector screen; above that, he prefers to wait or buy a new one.
- Gustavo ruled Amazon out of the motorized projector screen search, saying there was nothing at that size under about $100–$120 even on deal.
- Gustavo is hunting an NVIDIA GPU with at least 12GB VRAM for under $250 all-in (hard ceiling; excludes listings at $250+). He says he is not charged sales tax on eBay purchases, so eBay totals are bid + shipping only. On 2026-09-26 he ruled out ALL RTX 2060 cards (including 12GB variants) — hunt is now effectively RTX 3060 12GB or better.

## Preferences
- Gustavo wants assistant replies read aloud as audio when he is driving and cannot read the screen.
- Gustavo wants any RF bridge he uses to be local-only, with no reliance on a third-party cloud.
- When a deal listing needs a detail verified with the seller (e.g., a thermostat's exact model number), Gustavo wants Felix to draft the seller message, show it for approval, send it, and report back on the answer. Streamlined flow (agreed 2026-09-26): show the exact draft text, and the client approval card is the single confirmation — no separate "Send it" in chat needed.
- Gustavo uses Gemini in parallel for procurement drafting and treats Felix as the second opinion: he brings Gemini-drafted seller questions into the chat for Felix to evaluate before anything goes out.
- Gustavo signs in to AliExpress with gustavo@aylons.com and authenticates with a password or passkey.
- Gustavo authorized Felix to solve AliExpress's 'drag the slider' verification checks on his behalf (scoped to AliExpress sign-in/checkout flows).
- When the client offers an 'allow all the time' option for the AliExpress login credential, Gustavo wants that standing authorization (2026-09-26; he prefers automating logins as much as possible).
- Gustavo asked Felix to log into PayPal for him to complete the $53.02 AliExpress order and submitted his PayPal credentials via a secure card (2026-09-26); the PayPal login is saved in secure storage and Felix may use it for checkouts.
- Outside AliExpress sign-in/checkout flows, Felix asks Gustavo before attempting a verification challenge (Gustavo authorized the PayPal 'I'm human' attempt on 2026-09-26); the AliExpress drag-slider authorization above remains separate.

## Commitments
- Gustavo drives (or has access to) a Honda Fit; he checked whether the 110-inch screen would fit in it ahead of the Glenview pickup.
- Gustavo plans to give a birthday gift to a friend on Sunday morning, 2026-09-27; her birthday has already passed.
- Gustavo asked Felix to help him sell an item (2026-09-26); the item wasn't specified yet, and Felix's question asking what he's selling was still unanswered.
- Thermostat hunt: awaiting the ADT seller's model-number answer (FB Marketplace, $30, Gurnee). If the model is a compatible local unit (e.g. CT100), follow up in casual tone asking whether the wiring backplate is included and whether it has been factory-reset/excluded from the old Z-Wave network. (Adapted from Gemini's verification questions, held in reserve per 2026-09-26.)

## Home automation build (from his 2026-09-26 procurement spec)
- Upstairs zoning will use smart vents at the floor registers (Flair or Keen Home, 3x), not in-duct dampers — no duct surgery. Register size TBD: he needs to pull the registers in Leo's room, the Yellow room, and the living room/hallway to confirm 4"x10" vs 4"x12".
- Full BOM (8 line items) saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md: smart vents, wide-range lux sensors, Zigbee DS18B20 plenum probes, temp/humidity puck, mmWave presence sensors, power-monitoring plugs, ESP32+MAX485 water-heater serial bridge, 1/2" motorized brass ball valve for a hot water purge loop.
- AliExpress aggregate order list: ~/workspace/goals/home-automation-deal-radar/files/aliexpress-order-list.md (created 2026-09-26) — 4× Tuya Zigbee 20A power-monitoring plugs, 1× TS0201-style temp/humidity puck, ESP32-C3 + MAX485 set. Checkout prepared 2026-09-26: subtotal $47.97, $5.05 additional charges, total $53.02, free shipping, est. delivery Oct 03–08 to his saved Chicago address. Gustavo declined the saved-card re-verification and switched payment to PayPal; order still unconfirmed at end of the window. Probe-only DS18B20 ($9.24) rejected — needs a separate Zigbee controller head, blows the per-unit cap.
- Plans ~16 new Zigbee endpoints on the Raspberry Pi 4 coordinator; pair mains-powered routers (the 4 plugs) first.
- Rejected the RenewAire HE3XIN ERV ($349.99, untested/as-is, eBay 377039105108) on 2026-09-26 — commercial-sized unit, far too large for the house. Residential ERV/HRV stays on the radar.
- Interested in the Broan ONE BLP150E75NS-PC ERV (150 CFM residential unit, new, $250 in Addison IL ~19 miles away), listed since 2026-09-12 with 'bulk discounts'; working theory is a contractor liquidating over-ordered job stock from a multi-family project — he asked why a new unit sells at that price.
- Awaiting the Broan ERV seller's reply: with Gustavo's explicit approval, a Marketplace message was sent on 2026-09-26 asking whether the unit is sealed or open, what filters/manual/mounting hardware are included, and whether any manufacturer warranty applies.
