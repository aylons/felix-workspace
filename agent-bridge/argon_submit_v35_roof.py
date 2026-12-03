import json, os, urllib.request, urllib.error

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

prompt = """Mudroom enclosure (notebook: house build) — v3.5 DELTA evaluation from Felix, on Gustavo's direct instruction. TIME-SENSITIVE: procurement is planned for later today (Fri Oct 30), so a fast turnaround matters; the engineer friend's review of v3.3/v3.4 is in progress in parallel (preliminary: looks OK, changes likely limited to localized reinforcement).

Baseline: v3.4 Option 1A, Tier 1 $442.56 / Tier 2 $421.58 (steel north wall; roof = 3x 29-ga corrugated galvanized steel sheets @ $23.98 = $71.94, opaque). Gustavo asked his wife whether the ROOF needs to let light through or may be opaque. Her question back: what does transparent cost? He wants a transparent/translucent roof if it is viable — summer shading is a later problem he will solve separately (removable shade cover/cloth), so do NOT price summer shading into this delta, but DO flag heat gain if it changes any structural or material choice.

Evaluate BOTH transparent variants against the steel baseline, with INTEGRITY first:
A) Translucent corrugated FRP roof (same FRP as walls, 3 sheets @ $20.98 = $62.94; diffused light, not see-through).
B) Clear corrugated polycarbonate roof (Suntuf class, actually see-through; rejected in v3.2 on cost — re-price it at current Menards/HD figures).

For EACH variant, check and state explicitly:
1) SNOW: panel span capacity under the 2.21 kPa peak snow+drift at the v3.3 purlin layout (4 rows @ ~469 mm). If the panel requires tighter purlin spacing, say how many rows come back and what that adds (boards + screws + labour). This is the integrity question — do not wave it through.
2) DIAPHRAGM: v3.3 deleted the roof CS16 X-strap on stressed-skin credit from the STEEL roof. Does a FRP or polycarbonate roof still earn that credit? If not, price the strap (MiTek RS16-R) and its screws coming back.
3) NESTING: the lower band is fed by 902 mm steel-roof offcuts. A transparent roof changes the offcut material (and in variant B, whether offcuts are usable at all — polycarbonate offcuts as opaque-band panels defeat the point). Re-run the sheet count: what covers the lower band now, and what does it cost?
4) FASTENING: any change in fastener type/count (thermal-expansion oversize holes, panel-specific washer screws, closure strips, purlin tape) and its cost.
5) WIND UPLIFT and HAIL at 14.22 degrees for each panel vs 29-ga steel, 2-winter horizon only — long-term UV/yellowing is explicitly OUT of scope (temporary structure, roof may be covered in summer).
6) SUMMER HEAT: one line only — will a clear/translucent roof make the enclosed space unusable in summer without the future shade, yes/no/depends.

Deliverables: for each variant, (i) viable / viable-with-changes / not viable verdict on integrity, (ii) full costed delta vs the $442.56 Tier 1 / $421.58 Tier 2 steel baselines (panel delta + every consequential add-back), (iii) whether the variant adds a NEW item to the engineer friend's sign-off list (ENG-7?) — he is reviewing NOW, so anything new must be flagged for him today, (iv) Felix's procurement note: which roof sheets, if any, are safe to buy later today before this evaluation returns, and which must wait for it."""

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
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.status)
        print(r.read().decode()[:700])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:700])
