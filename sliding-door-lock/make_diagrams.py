#!/usr/bin/env python3
"""Diagrams for sliding-door swing-hook lock, spec v2."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Arc, Circle
import matplotlib.patheffects as pe

# ---------- colours ----------
MOV   = "#3b82c4"   # moving panel blue
FIX   = "#9aa3ab"   # fixed panel grey
HOOK  = "#e8590c"   # pawl orange
MOTOR = "#7048b6"   # motor purple
DIM   = "#1e8e3e"   # dimension green
STOP  = "#b02a2a"

fig, (axp, axf) = plt.subplots(2, 1, figsize=(13, 15),
                               gridspec_kw=dict(height_ratios=[1.15, 1.0], hspace=0.32))

# =========================================================
# PANEL 1 : PLAN VIEW (looking down)
# x = slide direction (door opens to the LEFT, -x)
# y = thickness: top of drawing = YARD, bottom = KITCHEN
# =========================================================
axp.set_title("PLAN VIEW — looking DOWN at the meeting stiles, door CLOSED\n"
              "This is the view in your close-up photo, rotated so we can draw on it",
              fontsize=14, weight="bold", loc="left")
# fixed panel band (yard side, y 0.55..0.95), from left edge to x=6.2 (its meeting stile end)
axp.add_patch(Rectangle((0, 0.58), 6.2, 0.34, facecolor=FIX, alpha=.55, edgecolor="k", lw=1.5))
axp.text(2.2, 0.75, "FIXED PANEL  (does not move)\nglass in yard-side track", ha="center", va="center", fontsize=11)
# fixed meeting stile (end of fixed panel) - darker
axp.add_patch(Rectangle((5.0, 0.58), 1.2, 0.34, facecolor=FIX, alpha=.95, edgecolor="k", lw=2))
axp.text(5.6, 0.50, "fixed\nstile", ha="center", va="top", fontsize=9)

# moving panel band (kitchen side, y 0.08..0.42), from its meeting stile x=4.4 to right edge
axp.add_patch(Rectangle((4.4, 0.08), 5.6, 0.34, facecolor=MOV, alpha=.55, edgecolor="k", lw=1.5))
axp.text(7.8, 0.25, "MOVING PANEL — glass in kitchen-side track\n(handle is on its far right end, off this drawing)",
         ha="center", va="center", fontsize=11)
# moving meeting stile (left end of moving panel)
axp.add_patch(Rectangle((4.4, 0.08), 1.2, 0.34, facecolor=MOV, alpha=.95, edgecolor="k", lw=2))
axp.text(5.0, 0.015, "moving stile", ha="center", va="top", fontsize=9)

axp.annotate("YARD / outside", xy=(0.15, 1.02), fontsize=11, weight="bold", color="#555")
axp.annotate("KITCHEN / inside", xy=(0.15, -0.14), fontsize=11, weight="bold", color="#555")

# slide arrow
axp.annotate("", xy=(3.1, 0.25), xytext=(4.35, 0.25),
             arrowprops=dict(arrowstyle="-|>", lw=3, color=MOV))
axp.text(3.65, 0.33, "door OPENS\nthis way", ha="center", fontsize=10, color=MOV, weight="bold")

# --- the pocket (gap in y between panels) ---
axp.add_patch(Rectangle((4.4, 0.42), 1.2, 0.16, facecolor="#ffe9a8", edgecolor=DIM, lw=1.5, hatch="//"))
axp.text(6.35, 0.50, "THE POCKET — empty gap behind\nthe moving stile (your photo 1)", fontsize=10, color="#7a5b00")

# --- hook / pawl, LOCKED (solid orange) ---
# pivot on fixed side, left of stile, in pocket plane y~0.50
pivot = (3.55, 0.50)
# arm: from pivot rightwards behind moving stile (along y=0.50, x 3.55 -> 5.05)
axp.plot([pivot[0], 5.02], [pivot[1], pivot[1]], color=HOOK, lw=9, solid_capstyle="butt", zorder=6)
# tip: turns toward kitchen across the OPENING-side face of moving stile (x ~5.02 -> y down to 0.10)
# NOTE: opening-side face of moving stile is its LEFT face at x=4.4 -- tip must sit LEFT of it.
# Correct geometry: tip crosses at x = 4.15 (left of stile face 4.4), arm passes left of stile, not behind it.
# Redraw: clear and draw correct hook:
axp.lines[-1].remove()
axp.plot([pivot[0], 4.15], [pivot[1], pivot[1]], color=HOOK, lw=9, solid_capstyle="butt", zorder=6)  # arm segment
axp.plot([4.15, 4.15], [0.50, 0.10], color=HOOK, lw=9, solid_capstyle="butt", zorder=6)  # tip across stile face
axp.add_patch(Circle(pivot, 0.075, facecolor=MOTOR, edgecolor="k", zorder=8))
axp.text(pivot[0], pivot[1]+0.17, "PIVOT\n(vertical shaft\nfrom motor above)", ha="center", fontsize=9.5, color=MOTOR, weight="bold")
axp.text(4.15, -0.13, "HOOK TIP — sits across the\nopening-side face of the moving stile.\nPanel sliding left runs INTO it.",
         ha="center", fontsize=9.5, color=HOOK, weight="bold")
axp.text(3.80, 0.60, "ARM — in the pocket,\nbehind the fixed stile", fontsize=9.5, color=HOOK)

# stop block: panel force goes into this, on fixed frame at pivot
axp.add_patch(Rectangle((3.30, 0.42), 0.16, 0.16, facecolor=STOP, edgecolor="k", zorder=7))
axp.text(2.55, 0.86, "STOP BLOCK (steel, screwed\nto fixed frame) — takes the load,\nmotor only moves the hook",
         fontsize=9.5, color=STOP, ha="center")

# --- hook, UNLOCKED (dashed, swung toward yard into fixed-panel plane) ---
axp.plot([pivot[0], pivot[0]], [pivot[1], 0.90], color=HOOK, lw=5, ls=(0, (4, 3)), zorder=5)
axp.plot([pivot[0], 3.95], [0.90, 0.90], color=HOOK, lw=5, ls=(0, (4, 3)), zorder=5)
axp.text(4.35, 0.97, "UNLOCKED (dashed): hook rotates ~90° up in this view,\ninto the fixed panel's plane — stile face is clear, door slides",
         fontsize=9.5, color=HOOK, ha="left")
arc = Arc(pivot, 0.85, 0.85, angle=0, theta1=5, theta2=85, color=HOOK, lw=2)
axp.add_patch(arc)
axp.annotate("", xy=(3.62, 0.90), xytext=(3.95, 0.86),
             arrowprops=dict(arrowstyle="-|>", lw=2, color=HOOK))

# manual release note
axp.text(8.6, 0.86, "MANUAL RELEASE: turn the same\nshaft by hand (tab under head jamb).\nRelease pull is in THIS rotation —\nperpendicular to the panel's push.",
         fontsize=9.5, ha="center",
         bbox=dict(boxstyle="round,pad=0.35", fc="#fff4e5", ec=HOOK))

# dimensions
def dim_h(ax, x0, x1, y, label, color=DIM, off=0.055):
    ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", lw=1.8, color=color))
    ax.text((x0+x1)/2, y+off, label, ha="center", fontsize=10, color=color, weight="bold")
def dim_v(ax, y0, y1, x, label, color=DIM):
    ax.annotate("", xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle="<->", lw=1.8, color=color))
    ax.text(x+0.12, (y0+y1)/2, label, ha="left", va="center", fontsize=10, color=color, weight="bold")

dim_v(axp, 0.42, 0.58, 5.85, "M1 = pocket depth\n(gap between panels) →\nsets hook thickness", )
dim_v(axp, 0.08, 0.42, 6.55, "M2 = moving stile\nthickness (front→back)", )
dim_h(axp, 4.4, 5.6, 1.12, "M3 = stile OVERLAP when closed (this X range)", off=0.03)

axp.set_xlim(-0.2, 10.4); axp.set_ylim(-0.30, 1.30)
axp.set_aspect("auto"); axp.axis("off")

# =========================================================
# PANEL 2 : FRONT VIEW (from kitchen, top of door only)
# =========================================================
axf.set_title("FRONT VIEW — from the kitchen, TOP of the door only (not to scale)",
              fontsize=14, weight="bold", loc="left")
# head jamb
axf.add_patch(Rectangle((0, 8.2), 10, 0.9, facecolor="#ddd", edgecolor="k", lw=1.5))
axf.text(5, 8.65, "HEAD JAMB / top frame — motor hides in the channel up here, wire runs inside it to the right jamb, then down to the LED supply + ESP",
         ha="center", fontsize=10.5)
# fixed panel (left)
axf.add_patch(Rectangle((0, 1.2), 4.6, 7.0, facecolor=FIX, alpha=.4, edgecolor="k", lw=1.5))
axf.text(2.3, 4.5, "FIXED\nPANEL", ha="center", fontsize=12)
# moving panel (right, in front)
axf.add_patch(Rectangle((3.6, 1.2), 6.4, 7.0, facecolor=MOV, alpha=.4, edgecolor="k", lw=2))
axf.text(7.6, 4.5, "MOVING PANEL\n(top rail shown;\nhandle is down at mid-height\non the right end)", ha="center", fontsize=12)
# meeting stile zone
axf.add_patch(Rectangle((3.6, 1.2), 1.1, 7.0, facecolor=MOV, alpha=.85, edgecolor="k", lw=2))
axf.text(4.15, 2.0, "moving\nstile", ha="center", fontsize=9, rotation=90)
# motor box above meeting stile
axf.add_patch(Rectangle((3.55, 8.2), 1.25, 0.9, facecolor=MOTOR, alpha=.85, edgecolor="k", lw=2, zorder=6))
axf.text(4.17, 9.35, "MOTOR\n(vertical shaft ↓)", ha="center", fontsize=9.5, color=MOTOR, weight="bold")
# hook hanging at top behind stile (hatched orange zone at top of moving stile)
axf.add_patch(Rectangle((3.62, 6.9), 1.06, 1.05, facecolor=HOOK, alpha=.75, edgecolor="k", lw=2, hatch="///", zorder=5))
axf.text(6.05, 7.45, "HOOK — only at the TOP ~100 mm of the stile,\nbehind it (plan view above shows how it catches)",
         fontsize=10, color=HOOK, weight="bold", ha="left")
# manual tab
axf.plot([4.8, 5.6], [8.2, 8.2], color=HOOK, lw=3)
axf.add_patch(Rectangle((5.6, 7.9), 0.55, 0.3, facecolor=HOOK, edgecolor="k", zorder=6))
axf.text(6.9, 8.05, "manual tab — just under the head jamb,\nadult height, flip by hand if power is dead",
         fontsize=10, color=HOOK, ha="left")
# contact sensor existing
axf.add_patch(Rectangle((4.9, 8.28), 0.35, 0.22, facecolor="white", edgecolor="k", zorder=7))
axf.text(5.35, 8.38, "your existing contact sensor sits near here (top centre)", fontsize=9, ha="left", color="#444")
# dimensions front
axf.annotate("", xy=(3.45, 7.0), xytext=(3.45, 8.2), arrowprops=dict(arrowstyle="<->", lw=1.8, color=DIM))
axf.text(3.38, 7.6, "M4 = clearance\nabove top rail\ninside channel", fontsize=10, color=DIM, weight="bold", ha="right", va="center")
axf.annotate("", xy=(9.85, 6.9), xytext=(9.85, 8.2), arrowprops=dict(arrowstyle="<->", lw=1.8, color=DIM))
axf.text(9.78, 7.55, "M5 = top rail\nheight", fontsize=10, color=DIM, weight="bold", ha="right", va="center")
axf.set_xlim(-0.2, 10.4); axf.set_ylim(0.9, 10.1); axf.axis("off")

fig.savefig("workspace/sliding-door-lock/diagram-schematic.png", dpi=170, bbox_inches="tight", facecolor="white")
print("schematic done")
