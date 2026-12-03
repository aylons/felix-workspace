#!/usr/bin/env python3
"""Blue room schematic v1 — top-down, north up.
Coordinates in metres: x 0=west -> 2.45=east ; y 0=north -> 4.49=south.
Scale 200 px/m. Room NW corner at (70,150)."""
S = 200
OX, OY = 70, 150
def X(x): return OX + S * x
def Y(y): return OY + S * y

P = []
P.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="1210" viewBox="0 0 880 1210">')
P.append('<rect width="880" height="1210" fill="white"/>')
P.append('<defs>'
         '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#b45309"/></marker>'
         '<marker id="arrO" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ea580c"/></marker>'
         '<marker id="arrD" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#334155"/></marker>'
         '<pattern id="hatch" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#f8fafc"/><line x1="0" y1="0" x2="0" y2="8" stroke="#cbd5e1" stroke-width="3"/></pattern>'
         '<pattern id="slat" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#d6a860"/><line x1="0" y1="0" x2="0" y2="7" stroke="#92400e" stroke-width="2"/></pattern>'
         '</defs>')
F = 'font-family="DejaVu Sans, sans-serif"'

# Title
P.append(f'<text x="440" y="42" {F} font-size="25" font-weight="bold" text-anchor="middle" fill="#0f172a">BLUE ROOM — current layout (v1)</text>')
P.append(f'<text x="440" y="70" {F} font-size="15" text-anchor="middle" fill="#475569">Shared office · north up · drawn 2026-11-15 · ceiling ~2.4 m</text>')

# Overall dimensions
# top: 2.45 m
P.append(f'<line x1="{X(0)}" y1="112" x2="{X(2.45)}" y2="112" stroke="#64748b" stroke-width="1.5" marker-start="arrD" marker-end="arrD"/>')
P.append(f'<text x="{X(1.225)}" y="100" {F} font-size="16" text-anchor="middle" fill="#334155">2.45 m</text>')
# right: 4.49 m
P.append(f'<line x1="812" y1="{Y(0)}" x2="812" y2="{Y(4.49)}" stroke="#64748b" stroke-width="1.5" marker-start="arrD" marker-end="arrD"/>')
P.append(f'<text x="838" y="{Y(2.245)}" {F} font-size="16" text-anchor="middle" fill="#334155" transform="rotate(90 838 {Y(2.245)})">4.49 m</text>')
P.append(f'<line x1="{X(2.45)}" y1="{Y(0)}" x2="806" y2="{Y(0)}" stroke="#cbd5e1"/>')
P.append(f'<line x1="{X(2.45)}" y1="{Y(4.49)}" x2="806" y2="{Y(4.49)}" stroke="#cbd5e1"/>')

# Compass labels
P.append(f'<text x="{X(1.225)}" y="138" {F} font-size="14" font-weight="bold" text-anchor="middle" fill="#64748b">N O R T H</text>')
P.append(f'<text x="{X(1.225)}" y="{Y(4.49)+28}" {F} font-size="14" font-weight="bold" text-anchor="middle" fill="#64748b">S O U T H — party wall</text>')
P.append(f'<text x="30" y="{Y(2.245)}" {F} font-size="14" font-weight="bold" text-anchor="middle" fill="#64748b" transform="rotate(-90 30 {Y(2.245)})">W E S T</text>')

# Room floor
P.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{S*2.45}" height="{S*4.49}" fill="#fbfcfe" stroke="none"/>')

# East closet nooks (recesses beyond east wall line)
for (y0, y1) in [(0.95, 1.90), (2.95, 3.85)]:
    P.append(f'<rect x="{X(2.45)}" y="{Y(y0)}" width="60" height="{S*(y1-y0)}" fill="white" stroke="#334155" stroke-width="3"/>')

# Windows
# small north window x 1.80-2.35
P.append(f'<rect x="{X(1.80)}" y="{Y(0)-7}" width="{S*0.55}" height="14" fill="#7dd3fc" stroke="#0284c7" stroke-width="1.5"/>')
P.append(f'<text x="{X(2.075)}" y="{Y(0)+34}" {F} font-size="13" text-anchor="middle" fill="#0369a1">small window</text>')
P.append(f'<text x="{X(2.075)}" y="{Y(0)+52}" {F} font-size="11" text-anchor="middle" fill="#0369a1">diffuse light only</text>')
# west window y 2.10-3.30
P.append(f'<rect x="{X(0)-7}" y="{Y(2.10)}" width="14" height="{S*1.20}" fill="#7dd3fc" stroke="#0284c7" stroke-width="1.5"/>')
P.append(f'<text x="48" y="{Y(2.70)}" {F} font-size="13" text-anchor="middle" fill="#0369a1" transform="rotate(-90 48 {Y(2.70)})">WEST window</text>')

# Slat panel on north wall x 0.80-1.70
P.append(f'<rect x="{X(0.80)}" y="{Y(0)}" width="{S*0.90}" height="16" fill="url(#slat)" stroke="#92400e" stroke-width="1"/>')
P.append(f'<text x="{X(0.86)}" y="{Y(0.72)+22}" {F} font-size="13" fill="#92400e">slat panel (on N wall)</text>')

# Gustavo desk: main run along west wall + return along north wall
P.append(f'<rect x="{X(0)}" y="{Y(0.12)}" width="{S*0.80}" height="{S*1.90}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>')
P.append(f'<rect x="{X(0.80)}" y="{Y(0.12)}" width="{S*0.75}" height="{S*0.60}" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>')
P.append(f'<text x="{X(0.40)}" y="{Y(1.72)}" {F} font-size="15" font-weight="bold" text-anchor="middle" fill="#1e3a8a" transform="rotate(-90 {X(0.40)} {Y(1.72)})">GUSTAVO desk</text>')
P.append(f'<text x="{X(1.17)}" y="{Y(0.47)}" {F} font-size="11" text-anchor="middle" fill="#1e3a8a">standing desk</text>')
# his chair + facing arrow (west)
P.append(f'<circle cx="{X(1.06)}" cy="{Y(1.10)}" r="25" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>')
P.append(f'<line x1="{X(1.06)-28}" y1="{Y(1.10)}" x2="{X(0.76)}" y2="{Y(1.10)}" stroke="#b45309" stroke-width="3.5" marker-end="arr"/>')
P.append(f'<text x="{X(1.06)}" y="{Y(1.10)+48}" {F} font-size="14" font-weight="bold" text-anchor="middle" fill="#92400e">Gustavo — faces WEST</text>')

# Drawer unit under small window
P.append(f'<rect x="{X(1.84)}" y="{Y(0.36)}" width="{S*0.46}" height="{S*0.34}" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>')
P.append(f'<text x="{X(2.07)}" y="{Y(0.55)}" {F} font-size="11" text-anchor="middle" fill="#475569">drawers</text>')

# Loveseat (leaving)
P.append(f'<rect x="{X(0.06)}" y="{Y(2.14)}" width="{S*0.86}" height="{S*1.12}" fill="#e5e7eb" stroke="#6b7280" stroke-width="2" stroke-dasharray="7 5"/>')
P.append(f'<text x="{X(0.49)}" y="{Y(2.44)}" {F} font-size="13" text-anchor="middle" fill="#4b5563">loveseat</text>')
P.append(f'<text x="{X(0.49)}" y="{Y(2.44)+18}" {F} font-size="11" text-anchor="middle" fill="#4b5563">LEAVING</text>')

# Sun arrow (over loveseat zone, from west window eastward)
P.append(f'<line x1="{X(0.10)}" y1="{Y(2.88)}" x2="{X(1.30)}" y2="{Y(2.88)}" stroke="#ea580c" stroke-width="4" marker-end="arrO" opacity="0.85"/>')
P.append(f'<text x="{X(1.42)}" y="{Y(2.88)-14}" {F} font-size="13" font-weight="bold" text-anchor="middle" fill="#ea580c">afternoon sun</text>')

# Round table (leaving)
P.append(f'<circle cx="{X(1.82)}" cy="{Y(2.02)}" r="78" fill="#e5e7eb" stroke="#6b7280" stroke-width="2" stroke-dasharray="7 5"/>')
P.append(f'<text x="{X(1.82)}" y="{Y(2.02)-4}" {F} font-size="13" text-anchor="middle" fill="#4b5563">round table</text>')
P.append(f'<text x="{X(1.82)}" y="{Y(2.02)+14}" {F} font-size="11" text-anchor="middle" fill="#4b5563">LEAVING</text>')

# Candidate sliding-wall line y=3.08
P.append(f'<line x1="{X(0)}" y1="{Y(3.08)}" x2="{X(2.45)}" y2="{Y(3.08)}" stroke="#dc2626" stroke-width="3" stroke-dasharray="12 7"/>')
P.append(f'<text x="{X(0.72)}" y="{Y(3.08)+21}" {F} font-size="13" font-weight="bold" text-anchor="middle" fill="#dc2626">candidate sliding-wall line</text>')

# Her desk (perpendicular to west wall, southern portion)
P.append(f'<rect x="{X(0)}" y="{Y(3.22)}" width="{S*1.45}" height="{S*0.80}" fill="#f3e3c3" stroke="#92400e" stroke-width="2"/>')
P.append(f'<text x="{X(0.72)}" y="{Y(3.56)}" {F} font-size="15" font-weight="bold" text-anchor="middle" fill="#78350f">HIỂN ANH desk</text>')
P.append(f'<text x="{X(0.72)}" y="{Y(3.56)+19}" {F} font-size="11" text-anchor="middle" fill="#78350f">laptop + 2 monitors</text>')
# her chair + facing arrow (north)
P.append(f'<circle cx="{X(0.72)}" cy="{Y(4.28)}" r="23" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>')
P.append(f'<line x1="{X(0.72)}" y1="{Y(4.28)-26}" x2="{X(0.72)}" y2="{Y(4.05)}" stroke="#b45309" stroke-width="3.5" marker-end="arr"/>')
P.append(f'<text x="{X(0.72)+34}" y="{Y(4.28)+5}" {F} font-size="13.5" font-weight="bold" fill="#92400e">faces NORTH</text>')

# Ear-to-ear dashed measure
P.append(f'<line x1="{X(1.06)}" y1="{Y(1.10)}" x2="{X(0.72)}" y2="{Y(4.28)}" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 5"/>')
P.append(f'<text x="{X(1.13)}" y="{Y(2.30)}" {F} font-size="13" fill="#64748b">~3.2 m</text>')
P.append(f'<text x="{X(1.13)}" y="{Y(2.30)+17}" {F} font-size="13" fill="#64748b">ear-to-ear</text>')

# East wall: door (opening y 2.05-2.85) + swing
P.append(f'<rect x="{X(2.45)-3}" y="{Y(2.05)}" width="6" height="{S*0.80}" fill="white"/>')
P.append(f'<line x1="{X(2.45)}" y1="{Y(2.05)}" x2="{X(2.45)-118}" y2="{Y(2.05)+103}" stroke="#334155" stroke-width="4"/>')
P.append(f'<path d="M {X(2.45)} {Y(2.85)} A 160 160 0 0 0 {X(2.45)-118} {Y(2.05)+103}" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>')
# east labels
P.append(f'<text x="640" y="{Y(1.36)}" {F} font-size="13" fill="#334155">closet nook</text>')
P.append(f'<text x="640" y="{Y(1.36)+17}" {F} font-size="12" fill="#64748b">(clothes)</text>')
P.append(f'<text x="640" y="{Y(2.42)}" {F} font-size="13" fill="#334155">door → hall</text>')
P.append(f'<text x="640" y="{Y(3.36)}" {F} font-size="13" fill="#334155">closet nook</text>')
P.append(f'<text x="640" y="{Y(3.36)+17}" {F} font-size="12" fill="#64748b">(shelf · tower PC)</text>')

# Staging + bench on east run
P.append(f'<rect x="{X(1.90)}" y="{Y(2.90)}" width="{S*0.55}" height="{S*0.42}" fill="url(#hatch)" stroke="#94a3b8" stroke-width="1.2"/>')
P.append(f'<text x="{X(2.17)}" y="{Y(3.11)+4}" {F} font-size="10.5" text-anchor="middle" fill="#64748b">staging</text>')
P.append(f'<rect x="{X(1.88)}" y="{Y(3.34)}" width="{S*0.57}" height="{S*1.11}" fill="#dcfce7" stroke="#16a34a" stroke-width="2" stroke-dasharray="8 5"/>')
P.append(f'<text x="{X(2.16)}" y="{Y(3.90)}" {F} font-size="13" font-weight="bold" text-anchor="middle" fill="#15803d" transform="rotate(-90 {X(2.16)} {Y(3.90)})">BENCH (proposed)</text>')

# Armchair approx SE
P.append(f'<rect x="{X(1.42)}" y="{Y(4.04)}" width="{S*0.44}" height="{S*0.45}" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>')
P.append(f'<text x="{X(1.64)}" y="{Y(4.29)}" {F} font-size="11" text-anchor="middle" fill="#475569">armchair ~</text>')

# Room walls (drawn last, over floor edges; door gap re-cut)
P.append(f'<rect x="{X(0)}" y="{Y(0)}" width="{S*2.45}" height="{S*4.49}" fill="none" stroke="#334155" stroke-width="5"/>')
P.append(f'<rect x="{X(2.45)-4}" y="{Y(2.05)}" width="8" height="{S*0.80}" fill="white"/>')
P.append(f'<line x1="{X(2.45)}" y1="{Y(2.05)}" x2="{X(2.45)-118}" y2="{Y(2.05)+103}" stroke="#334155" stroke-width="4"/>')

# Footer notes
P.append(f'<text x="70" y="{Y(4.49)+58}" {F} font-size="13.5" fill="#334155">Dashed grey = leaving · dashed green = proposed · red dashed = candidate wall line.</text>')
P.append(f'<text x="70" y="{Y(4.49)+82}" {F} font-size="13.5" fill="#334155">Sizes/positions approximate — from your words + photos. Point at what is wrong; I will redraw (v2).</text>')

P.append('</svg>')
open('/home/hatch/workspace/desk-screens/blue-room-schematic-v1.svg', 'w').write('\n'.join(P))
print('svg written')
