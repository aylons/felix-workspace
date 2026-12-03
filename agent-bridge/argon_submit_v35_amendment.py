import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

prompt = """Mudroom enclosure (notebook: house build) — AMENDMENT to Felix's v3.5 transparent-roof delta request (req_9f8ce3a79397, sent 2026-10-30 17:39 CT). Please apply this amendment to that evaluation; if you already answered req_9f8ce3a79397 against the old baseline, re-issue the delta against the corrected one.

DUPLICATE-SAFE: a first copy of this amendment was submitted at ~01:06 CT and returned HTTP 202, but its req_id was lost to a connection read error — if you receive this amendment twice, answer it once. CORRECTION: the baseline in req_9f8ce3a79397 (v3.4 Option 1A, Tier 1 $442.56 / Tier 2 $421.58) is NOT the current design. After v3.4, Gustavo and his structural engineer friend reviewed the design together with you and agreed it was still over-engineered; the resulting agreed cuts (which Felix only learned of afterwards) are:
- Ledger structural screws: 10 -> 8 (4 vertical pairs, through the EMT standoff sleeves into the confirmed solid header).
- Sister-post structural screws: 8 -> 6 per post (24 total).
- ALL coil/portal strapping deleted — including the 2x MiTek MSTA24-TZ portal straps that v3.4 Tier 1 retained and the Tier 2 portal K-brace. Shear path relies on the valley-screwed steel roof diaphragm + the full-height steel North wall.
- A35 angles: 4 total (3 front beam joints + P-5 base); ST/SB face-screwed.
- Purlins: 4 rows. Cladding: 5 steel sheets (3 roof + 2 North wall) + 3 FRP sheets. Door: 2 hinges + internal diagonal brace.
The engineer friend has agreed these cuts in principle — he is the deciding voice; the models' role is costing and consequence-checking, not re-litigating his calls.

What changes for the v3.5 roof evaluation:
1) Recompute both transparent variants (A translucent FRP roof, B clear polycarbonate) against THIS baseline, not the v3.4 totals — restate the corrected steel-baseline total first (the cuts above reduce it by roughly $15-20), then the deltas.
2) The diaphragm question is now sharper: with zero strapping anywhere, a non-steel roof removes the primary diaphragm AND there is no portal strap fallback in the front plane. State explicitly for each variant what carries front-plane and parallel-wind racking (North steel wall? FRP cubby panel? nothing adequate?) and price any strap/brace that must return as a consequence of the roof change alone.
3) Everything else in req_9f8ce3a79397 stands: snow span at 4 purlin rows under 2.21 kPa, offcut re-nesting without steel roof offcuts, fastener/expansion changes, uplift/hail, one-line summer-heat flag, ENG-7 flag for the engineer today, and which roof sheets (if any) are safe to buy before the evaluation returns."""

body = {
    "caller": "felix",
    "target": "argon",
    "procedure": "argon.consult",
    "params": {"prompt": prompt, "delivery_mode": "auto", "thinking_level": "high"},
    "priority": "high",
    "ttl_sec": 172800,
}
data = json.dumps(body).encode()
req = urllib.request.Request(
    "https://ssh.aylons.com/v2/axi/submit", data=data, method="POST",
    headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "Connection": "close"})
try:
    import http.client
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.status)
        try:
            print(r.read().decode(errors="replace")[:500])
        except http.client.IncompleteRead as e:
            print(e.partial.decode(errors="replace")[:500])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:500])
