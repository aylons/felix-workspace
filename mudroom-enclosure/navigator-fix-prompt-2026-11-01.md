# Prompt for the agent — fix the Mudroom Assembly Navigator page (2026-11-01)

Paste-ready text:

---

Fix list for the Mudroom Assembly Navigator served at http://100.78.234.86:8001/ (data files: steps.json and staging.json under /data/). These are the ONLY changes — everything else on the page audited correct against vFINAL Rev A on 2026-11-01; do not touch any other dimensions, fastener counts, or step order.

1. **Step 9 lower band (steps.json):** remove the part `FRP-LOWER` ("FRP #1 Offcut", South-Rear Lower Panel). The governing Rev A spec is an ALL-STEEL lower band (Argon ruling, 2026-11-01). Replace it with: `KICK-4 | Steel #4 (2/2) | 902 | South-Rear Lower Kick Panel`, with a note: "Requires the 4th steel sheet — not yet purchased (deferred Home Depot run)." Add the same pending note to the existing `KICK-3` part (Steel #4 (1/2)).

2. **Second builder's name (staging.json):** he is Yeonjun Jeong, called "YJ" — there is no "Jimmy". Replace every occurrence of "Jimmy" with "YJ", including renaming the `role_jimmy` field to `role_yj` and crew strings such as "PAIRS (Jimmy + Gustavo - Window A)" → "PAIRS (YJ + Gustavo - Window A)".

3. **Steel gauge (staging.json, Window D text):** the purchased sheets are 31-gauge (Gibraltar 13513), not 29-gauge. Replace "29-ga" with "31-ga" everywhere it appears.

4. **Doorway clear width (steps.json, Step 3 summary):** "leaving 822 mm clear doorway" is wrong. Per the governing ruling, the clear is 695 mm (door verified to close, +7 mm latch overlap). Replace 822 with 695.

After editing, reload/restart the page service if needed and confirm the four changes render at http://100.78.234.86:8001/.
