#!/usr/bin/env python3
"""Dimensioned drilling diagram for the mudroom ledger board LG (1760 x 140).

Pattern per final-design-document-2026-10-31.md (governing, line 23 + E2):
8 x 5/16in clearance holes in 4 VERTICAL PAIRS at x = 200/520/1240/1560,
rows z = 2335 (lower) / 2375 (upper). Board band on wall z 2285-2425, so on
the board face the rows sit 50 mm from each edge, 40 mm apart.
"""
from PIL import Image, ImageDraw, ImageFont

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

W, H = 2400, 960
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

INK = (25, 25, 25)
DIM = (30, 60, 140)
HOLE = (185, 25, 25)
WOOD = (243, 226, 190)
GREY = (90, 90, 90)

# --- title ---
d.text((60, 36), "LEDGER BOARD LG \u2014 DRILLING DIAGRAM", font=f(BOLD, 46), fill=INK)
d.text((60, 98), "2\u00d76 PT \u00b7 1760 \u00d7 140 mm \u00b7 8 \u00d7 \u00d8 5/16\u2033 (8 mm) clearance holes \u00b7 4 vertical pairs",
       font=f(SANS, 30), fill=GREY)

# --- board (1 px = 1 mm) ---
BX0, BY0, BX1, BY1 = 320, 330, 320 + 1760, 330 + 140
d.rectangle([BX0, BY0, BX1, BY1], fill=WOOD, outline=INK, width=3)
d.text((BX0 + 18, BY0 + 8), "TOP EDGE \u2014 z 2425 on wall", font=f(SANS, 22), fill=GREY)
d.text((BX0 + 18, BY1 - 34), "BOTTOM EDGE \u2014 z 2285 on wall", font=f(SANS, 22), fill=GREY)

stations = [200, 520, 1240, 1560]
rows = {"upper": BY0 + 50, "lower": BY1 - 50}  # z 2375 / z 2335
for x in stations:
    cx = BX0 + x
    for cy in rows.values():
        r = 13
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=HOLE, width=4)
        d.line([cx - 20, cy, cx + 20, cy], fill=HOLE, width=2)
        d.line([cx, cy - 20, cx, cy + 20], fill=HOLE, width=2)
    # extension line down to station dimension area
    d.line([cx, BY1 + 6, cx, 640], fill=DIM, width=1)

d.text((BX0 + 760, BY0 + 56), "holes drawn enlarged \u2014 centres exact", font=f(SANS, 20), fill=GREY)

def arrow_h(x1, x2, y, color=INK):
    d.line([x1, y, x2, y], fill=color, width=2)
    for x, s in ((x1, 1), (x2, -1)):
        d.polygon([(x, y), (x + 14 * s, y - 6), (x + 14 * s, y + 6)], fill=color)

def arrow_v(y1, y2, x, color=INK):
    d.line([x, y1, x, y2], fill=color, width=2)
    for y, s in ((y1, 1), (y2, -1)):
        d.polygon([(x, y), (x - 6, y + 14 * s), (x + 6, y + 14 * s)], fill=color)

def label(cx, cy, text, font, fill=INK):
    bb = d.textbbox((0, 0), text, font=font)
    d.text((cx - (bb[2] - bb[0]) / 2, cy - (bb[3] - bb[1]) / 2), text, font=font, fill=fill)

# --- overall length (above) ---
for x in (BX0, BX1):
    d.line([x, BY0 - 14, x, 236], fill=DIM, width=1)
arrow_h(BX0, BX1, 252, DIM)
label((BX0 + BX1) // 2, 252, "1760", f(BOLD, 36), DIM)

# --- segment dims between stations (below) ---
seg_y = 612
pts = [BX0] + [BX0 + x for x in stations] + [BX1]
segs = ["200", "320", "720", "320", "200"]
for i in range(5):
    arrow_h(pts[i], pts[i + 1], seg_y, DIM)
    label((pts[i] + pts[i + 1]) // 2, seg_y - 26, segs[i], f(BOLD, 30), DIM)
for x in stations:
    label(BX0 + x, 676, f"x = {x}", f(SANS, 26), INK)
label(BX0 - 120, 676, "from left end:", f(SANS, 26), GREY)

# --- face dims (left): 50 / 40 / 50 = 140 ---
vx = 226
for y in (BY0, rows["upper"], rows["lower"], BY1):
    d.line([BX0 - 14, y, vx - 16, y], fill=DIM, width=1)
arrow_v(BY0, rows["upper"], vx, DIM)
label(vx - 34, (BY0 + rows["upper"]) // 2, "50", f(BOLD, 30), DIM)
arrow_v(rows["upper"], rows["lower"], vx, DIM)
label(vx - 34, (rows["upper"] + rows["lower"]) // 2, "40", f(BOLD, 30), DIM)
arrow_v(rows["lower"], BY1, vx, DIM)
label(vx - 34, (rows["lower"] + BY1) // 2, "50", f(BOLD, 30), DIM)
arrow_v(BY0, BY1, 120, DIM)
label(120, BY0 - 30, "140", f(BOLD, 32), DIM)
d.text((216, BY0 - 66), "upper row z 2375", font=f(SANS, 22), fill=GREY)

# --- notes ---
notes = [
    "Pattern is symmetric end-for-end \u2014 either board end can be your left; the pattern drills the same.",
    "Upper row = z 2375 on the wall, lower row = z 2335. On the board: 50 mm from each edge, 40 mm apart.",
    "Back the board with scrap while drilling so the exit side doesn't tear out.",
    "After drilling: CopperCoat the cut ends and swab all 8 holes (2 coats, \u22651 h apart; dry \u226524 h before install).",
]
y = 756
for n in notes:
    d.text((60, y), "\u2022  " + n, font=f(SANS, 29), fill=INK)
    y += 48

img.save("/home/hatch/workspace/mudroom-enclosure/ledger-drilling-diagram.png")
print("saved", img.size)
