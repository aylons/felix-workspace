# TODAY plan — working network by end of afternoon, Fri 2026-10-23
Goal: ONE working link today. Everything permanent/pretty (couplers, 2nd redundant cable, robust entry hardware, SPDs) is explicitly OFF the critical path — AliExpress couplers don't arrive until Oct 31–Nov 5 anyway.

## Critical path
1. PICK THE CABLE (10 min): one factory-terminated cable from stock, long enough for route + drops + drip loops + slack at both ends. Do NOT cut it. Test its plug+boot through a 3/4" test hole in scrap first (boot is the fat part; if it won't pass, slide/trim the boot, or go 7/8").
2. HOLES (~30 min): enlarge both existing 1/2" entries to 3/4" (short 3/4" spade, centered in the existing hole — the 1/2" hole guides it). This is the size a plug passes.
3. FEED + LASH (~45 min): feed the terminated cable, ladder pass top-down for the drop eye screws + zip ties (sparse set is fine today — top, turn, entry; fill in the rest later), horizontal leg along the lap line, drip loop below EACH entry before the cable turns up into the hole.
4. PLUG IN DIRECT (10 min): cable plugs straight into the devices at both ends. NO wall sockets today. Check link LED + negotiated speed (2.5G only if both devices are 2.5G; a 1G device at one end = 1G link, that's the device, not the cable). iperf3 if time.
5. TEMP SEAL (15 min, only AFTER the link tests good): silicone around the cable at the outside sheathing, foam on the interior cavity side. Temporary and reversible — the permanent entry hardware replaces it later without re-feeding.

## Fallbacks
- No terminated cable long enough → use the cut stranded cable + the Home Depot Cat6 jacks already on hand (solid-rated IDC on stranded: punch, tug test, link test per end; redo a failed end once). Works today, gets replaced by couplers later — plates/brackets/holes all stay.
- Link at 1G when it should be 2.5G → check the device at each end first, then re-seat plugs, then suspect a termination (fallback path only).

## Explicitly NOT today
- Redundant 2nd cable (upgrade once link #1 is live and couplers are in hand)
- Couplers + wall plates dressing: when the ZoeRax 6-pack arrives (~Oct 31–Nov 5) — unplug, snap coupler into the plates he already owns, plug behind, patch in front. ~15 min, no re-feed, cable stays in the wall.
- Robust entry hardware (local check still running) and surge protectors: no-rush decisions once the network is live.
