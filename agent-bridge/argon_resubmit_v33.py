import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

prompt = """Mudroom enclosure (notebook: house build) — v3.3 cost-cut revision request from Felix, on Gustavo's direct instruction. This follows your v3.2 spec (Option B Hybrid, $621.40: 29-ga steel roof + corrugated FRP walls; twinwall deleted; screw-only seasonal skin; 2-winter horizon). Context: Felix's verified retail sourcing of the earlier spec came to $740.67 face, and Gustavo's verdict is that the total is still ~30% too high. Shopping alone only found ~12%. He is therefore cutting by DESIGN, and will run the result past several models + simulation + his structural engineer friend before anything is bought. PURCHASE HOLD remains: no buying until Gustavo's own CAD model and the engineer's review clear it. NOTE: this is a RESUBMIT — the first copy (req_4911529ebdd9, sent 2026-10-30 ~00:29 CT) EXPIRED unclaimed; Argon's heartbeat has been stale since Oct 29 ~16:56 CT. Please revise the spec/BOM for the following, and return a v3.3 with per-line changes and a new total:

1) LOWER BAND OPACITY (already decided by Gustavo): panels below the handrail (~920 mm) gain nothing from transparency -> cheaper opaque siding there. Felix's nesting catch: an 8-ft roof sheet cut to the 1536 mm roof length leaves a 902 mm offcut whose corrugations already run along its long direction — stood upright it is a ready lower-band panel (vertical corrugations) at ~18 mm under rail height. Re-run sheet nesting with the wall split at 920 mm and roof offcuts feeding the lower band; give exact sheet counts. Artificial lighting will be added inside, so floor-level daylight loss is a non-issue — do not spend anything on light transmission below the rail.

2) HARDWARE DE-ENGINEERING (Gustavo: 'oversized / over-engineered'): key question — how much diaphragm credit can a screw-fastened corrugated steel roof take? If it counts as a stressed skin, propose deleting the roof CS16 X-strap (front portal strap stays — that face has the door opening). Also review: 14x A35 angles (several only align blocking that could be face-screwed), door redundancy (diagonal brace + 6 corner plates + 3 heavy hinges on a ~7 kg door), 100 wall EPDM screws vs manufacturer spacing (fewer also speeds the 15-min seasonal removal). Felix's position, to confirm or refute: the LEDGER joint is NOT over-engineered (10 screws, FoS 1.77 snow; 8 screws -> ~1.16) and hurricane ties are cheap insurance against the real load case (uplift) — both stay at spec.

3) GENERICS EVERYWHERE: replace ALL brand-name materials with generic equivalents wherever a true equivalent exists: Simpson H2.5AZ / A35Z / CS16 -> MiTek or unbranded equivalents; Simpson SDWS / LedgerLOK / GRK RSS structural screws -> ESR-rated generic structural screws (e.g. SPAX / Grip Fast class); SD9112R connector screws -> generic connector screws; branded hinges/hardware -> commodity. For EACH line, state either (a) the generic equivalent + the spec condition it must meet (coating: G185 / ZMAX-class hot-dip for PT/ACQ contact, not electro-galv; structural screws: an ESR rating, not plain lag screws), or (b) 'brand is load-critical here' with the reason. No line may silently lose its rating. Felix's price check (2026-10-30) for cross-reference: total generic saving ~$85-110, concentrated in strap (MiTek RS16-R $31.98/25 ft at Menards), structural screws (Grip Fast Premium — note its code report is a DrJ TER, not an ICC-ES ESR) and A35 (MiTek MPA1-TZ $0.99); NO true drop-in generic exists for Simpson SD connector screws (generics require a full MiTek system swap: connectors + LumberLok screws together) or for a G185 coiled strap.

4) OVERSIZED LUMBER REVIEW: check every member for downsizing. Felix's preliminary calcs (ASD, peak snow+drift 2.21 kPa at wall) for you to verify or refute: (i) front beam 2x6 is NOT oversized — as a 2x4 on edge it calculates ~11 MPa bending stress at conservative tributary load, over allowable; keep. (ii) Ledger 2x6 is driven by screw-pair edge distance, not bending; keep. (iii) Rafters 2x4 at 4.1 MPa are comfortable but no smaller PT stock is realistic; keep. (iv) The real fat is the 7 PURLIN rows — spacing 190-270 mm was a twinwall span requirement; corrugated makers allow up to ~610 mm support spacing, so propose 4-5 rows over the 1536 mm slope and delete 2-3 of the seven 1x4 purlin boards. (v) Delete the dedicated spare 2x4 board, and review SB/ST 2x4 blocking -> lighter section or offcuts; door frame and battens from offcuts where nesting allows.

Deliverables: v3.3 revised BOM (generic equivalent + condition per line), revised lumber cut list (sizes + counts), new total estimate vs the $621.40 v3.2 baseline and the ~$435 Gustavo target (-30%), and a short list of every change that needs the engineer friend's explicit sign-off (house-brand connectors and any diaphragm credit are already on that list)."""

def submit(extra):
    body = {
        "caller": "felix",
        "target": "argon",
        "procedure": "argon.consult",
        "params": {"prompt": prompt, "delivery_mode": "auto", "thinking_level": "high"},
        "priority": "normal",
    }
    body.update(extra)
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        "https://ssh.aylons.com/v2/axi/submit", data=data, method="POST",
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "Connection": "close"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode()[:600]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(errors="replace")[:600]

s, txt = submit({"ttl_sec": 172800})
print("with ttl_sec:", s, txt)
if s not in (200, 201, 202):
    s, txt = submit({})
    print("plain retry:", s, txt)
