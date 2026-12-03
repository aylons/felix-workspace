import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

prompt = """Mudroom enclosure — TWO items from Felix, arising from your Beginner's Execution Package (received by Gustavo 2026-11-01). Locked spec stays locked; do not change any dimension not named here.

ITEM 1 — P5 POSITION CONFLICT (needs your ruling before we place P5):
- Your package (Evening 2): P5 stands at x = 771-809 mm.
- Locked vFINAL spec (final design document + merged baseline, Evening 2): "P5 at x = 949."
Questions: (1) What is your x=0 datum — north end or south end of the 1760 mm front beam? (2) Is 771-809 the post's face-to-face span, and is vFINAL's 949 a face or a centerline? (3) Note the arithmetic: 1760 - 809 = 951, within 2 mm of 949. Are these the SAME physical post measured from opposite ends? If yes, say so explicitly and restate the position in one datum (e.g. "from FP-South: face __ to __, centerline __"). If NOT the same position: which number governs and why? State the door-bay and fixed shoe-nook bay widths your position produces and confirm the door layout still closes (DR rails 702, HJ to FP-South, door kick panel 660 wide).
Two corrections for your records (no reply needed): (a) your Sunday Menards add-ons are ALREADY BOUGHT — 3 FRP roof sheets + 1 closure-strip pack + 2 MPA1-TZ are Menards order #78033351 (Oct 31); remove from any to-buy list. (b) Evening 5 lower band: Rev A went all-steel (4th steel sheet; KICK-STEEL-1 902x660 screwed to FP-R/P5/FB as a lower shear panel) vs your package's FRP roof-offcut lower panel — confirm which governs when you reply on P5.

ITEM 2 — SOLO vs PAIRS RESEQUENCING CHECK:
Context: the second builder (Jimmy) is NOT available all day; Gustavo works solo most of the time and is batching Jimmy into short windows. Felix's classification, for your audit:
- PAIRS (Jimmy essential, 4 windows): (A) Ledger mount — holding 2x6 at z~2355 while driving 8 structural screws through sleeves/washers (~45-60 min). (B) Front beam BM + standing P5 — hold/clamp plumb while fastening angles + ENG-7 screw (~45 min). (C) Placing 3 FRP roof sheets overhead on the 14.22-degree slope while first crest screws go in (~60 min; cutting/pre-drilling the sheets is solo). (D) Positioning the two full-height North steel sheets + hanging the door on its T-hinges (~60 min; door assembly flat on the patio is solo).
- SOLO (Gustavo alone): all store trips, Ziploc bagging, floodlight mounting, ALL patio cuts, CopperCoat, EMT sleeve cutting, ledger layout + vinyl holes + ledger pre-drill, cap notching, sister posts x4 via the clamp-and-level method (your own Dry-Fit & Clamp rule — slower solo but doable), rafter ties/purlins/struts with clamps, RP top trims, diagonal brace, kick panels, FRP uppers, door assembly, Monday-rain indoor prep.
Audit asks: (1) Anything marked SOLO that genuinely needs two people (safety or physical impossibility — not just speed)? (2) Anything marked PAIRS that can honestly go solo with clamps/jigs? (3) Does batching Jimmy this way break any dependency in your Evening 1-5 sequence? Answer concisely: corrected P5 line first, then a short confirm/correct list for Item 2."""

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
