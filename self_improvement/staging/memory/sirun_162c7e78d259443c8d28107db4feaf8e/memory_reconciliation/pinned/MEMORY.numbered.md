    1│# MEMORY.md
    2│
    3│<!-- Your curated long-term memory: durable facts, preferences, and commitments. Keep it tight: promote what lasts here, and leave raw day-to-day detail in your daily notes. -->
    4│
    5│## Facts
    6│- The assistant's name is Felix.
    7│- Gustavo is shopping for a motorized/electric 100-inch 16:9 projector screen for the living room (image area about 88 inches wide), delivered to Chicago.
    8│- Gustavo set a hard cap of $100 for used or deal listings for the motorized projector screen; above that, he prefers to wait or buy a new one.
    9│- Gustavo ruled Amazon out of the motorized projector screen search, saying there was nothing at that size under about $100–$120 even on deal.
   10│- Gustavo is hunting an NVIDIA GPU with at least 12GB VRAM for under $250 all-in (hard ceiling; excludes listings at $250+). He says he is not charged sales tax on eBay purchases, so eBay totals are bid + shipping only.
   11│
   12│## Preferences
   13│- Gustavo wants assistant replies read aloud as audio when he is driving and cannot read the screen.
   14│- Gustavo wants any RF bridge he uses to be local-only, with no reliance on a third-party cloud.
   15│- When a deal listing needs a detail verified with the seller (e.g., a thermostat's exact model number), Gustavo wants Felix to draft the seller message, show it for approval, send it, and report back on the answer. Streamlined flow (agreed 2026-09-26): show the exact draft text, and the client approval card is the single confirmation — no separate "Send it" in chat needed.
   16│
   17│## Commitments
   18│- Gustavo drives (or has access to) a Honda Fit; he checked whether the 110-inch screen would fit in it ahead of the Glenview pickup.
   19│- Gustavo plans to give a birthday gift to a friend on Sunday morning, 2026-09-27; her birthday has already passed.
   20│
   21│## Home automation build (from his 2026-09-26 procurement spec)
   22│- Upstairs zoning will use smart vents at the floor registers (Flair or Keen Home, 3x), not in-duct dampers — no duct surgery. Register size TBD: he needs to pull the registers in Leo's room, the Yellow room, and the living room/hallway to confirm 4"x10" vs 4"x12".
   23│- Full BOM (8 line items) saved at ~/workspace/goals/home-automation-deal-radar/hidden_files/procurement-spec.md: smart vents, wide-range lux sensors, Zigbee DS18B20 plenum probes, temp/humidity puck, mmWave presence sensors, power-monitoring plugs, ESP32+MAX485 water-heater serial bridge, 1/2" motorized brass ball valve for a hot water purge loop.
   24│- Plans ~16 new Zigbee endpoints on the Raspberry Pi 4 coordinator; pair mains-powered routers (the 4 plugs) first.
   25│