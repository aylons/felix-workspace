#!/usr/bin/env python3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

MOV="#3b82c4"; FIX="#9aa3ab"; HOOK="#e8590c"; MOTOR="#7048b6"; DIM="#137333"; STOP="#b02a2a"
def lbl(ax,x,y,s,**kw):
    ax.text(x,y,s,fontsize=kw.pop("fontsize",11),ha=kw.pop("ha","center"),va=kw.pop("va","center"),
            bbox=dict(boxstyle="round,pad=0.3",fc="white",ec="0.6",alpha=0.92),**kw)

# ================= PLAN VIEW =================
fig,ax=plt.subplots(figsize=(13,8.5))
ax.set_title("PLAN VIEW — looking DOWN at the meeting stiles, door CLOSED (not to scale)\n"
             "Same spot as your close-up photo of the top of the door",fontsize=15,weight="bold",loc="left",pad=14)
# panels
ax.add_patch(Rectangle((0,4.0),6.2,1.4,facecolor=FIX,alpha=.45,edgecolor="k",lw=1.6))
ax.add_patch(Rectangle((5.0,4.0),1.2,1.4,facecolor=FIX,alpha=.95,edgecolor="k",lw=2.2))
ax.text(2.4,4.7,"FIXED PANEL\nglass, yard-side track",ha="center",va="center",fontsize=12)
ax.text(5.6,4.7,"fixed\nstile",ha="center",va="center",fontsize=10,weight="bold")
ax.add_patch(Rectangle((4.4,1.8),5.6,1.4,facecolor=MOV,alpha=.45,edgecolor="k",lw=1.6))
ax.add_patch(Rectangle((4.4,1.8),1.2,1.4,facecolor=MOV,alpha=.95,edgecolor="k",lw=2.2))
ax.text(7.9,2.5,"MOVING PANEL\nglass, kitchen-side track\nhandle at its far right end (off drawing)",ha="center",va="center",fontsize=12)
ax.text(5.0,2.5,"moving\nstile",ha="center",va="center",fontsize=10,weight="bold",color="white")
# pocket strip
ax.add_patch(Rectangle((0,3.2),10,0.8,facecolor="#fff3bf",alpha=.55,edgecolor=DIM,lw=1.2,ls="--"))
ax.add_patch(Rectangle((4.4,3.2),1.2,0.8,facecolor="#ffe066",alpha=.9,edgecolor=DIM,lw=1.8,hatch="//"))
lbl(ax,8.1,3.6,"THE POCKET = gap between the panels\n(yellow). Behind the moving stile = hatched.",fontsize=10.5,color="#7a5b00")
ax.text(0.15,5.62,"YARD / outside",fontsize=12,weight="bold",color="#555")
ax.text(0.15,1.45,"KITCHEN / inside",fontsize=12,weight="bold",color="#555")
# mount plate + pivot
ax.add_patch(Rectangle((3.22,3.28),0.56,0.64,facecolor="#ced4da",edgecolor=STOP,lw=2.2,zorder=6))
pivot=(3.5,3.6)
ax.add_patch(Circle(pivot,0.11,facecolor=MOTOR,edgecolor="k",zorder=9))
lbl(ax,1.75,3.6,"PIVOT + MOUNT\nvertical shaft from motor above",fontsize=10,color=MOTOR)
ax.annotate("",xy=(3.25,3.6),xytext=(2.75,3.6),arrowprops=dict(arrowstyle="->",lw=1.6,color=MOTOR))
lbl(ax,1.95,2.95,"STOP: mount is steel, screwed\nto fixed frame — it takes the\npanel's push, not the motor",fontsize=10,color=STOP)
# hook locked
ax.plot([3.5,4.15],[3.6,3.6],color=HOOK,lw=11,solid_capstyle="butt",zorder=7)
ax.plot([4.15,4.15],[3.6,1.95],color=HOOK,lw=11,solid_capstyle="butt",zorder=7)
lbl(ax,4.15,1.02,"HOOK TIP (orange) — across the opening-side\nface of the moving stile. Panel sliding left hits it.",fontsize=10.5,color=HOOK)
ax.annotate("",xy=(4.15,1.75),xytext=(4.15,1.35),arrowprops=dict(arrowstyle="->",lw=1.8,color=HOOK))
ax.text(3.82,4.18,"ARM (in pocket)",fontsize=9.5,color=HOOK,ha="center",weight="bold")
# hook unlocked dashed: rotate about pivot to point up (+y)
ax.plot([3.5,3.5],[3.6,5.15],color=HOOK,lw=6,ls=(0,(5,3)),zorder=6)
ax.plot([3.5,4.15],[5.15,5.15],color=HOOK,lw=6,ls=(0,(5,3)),zorder=6)
lbl(ax,5.15,5.62,"UNLOCKED (dashed orange): hook swings ~90°\ninto the fixed panel's plane — stile is clear",fontsize=10.5,color=HOOK)
ax.annotate("",xy=(3.85,5.05),xytext=(5.0,5.5),arrowprops=dict(arrowstyle="->",lw=1.4,color=HOOK))
ax.add_patch(plt.matplotlib.patches.Arc(pivot,1.5,1.5,theta1=0,theta2=90,color=HOOK,lw=2))
ax.annotate("",xy=(3.5,4.35),xytext=(3.78,4.28),arrowprops=dict(arrowstyle="-|>",lw=2,color=HOOK))
# direction note (arrow omitted on purpose - hook tip label states it)
# dimensions
ax.annotate("",xy=(6.05,3.2),xytext=(6.05,4.0),arrowprops=dict(arrowstyle="<->",lw=2,color=DIM))
lbl(ax,6.42,4.35,"M1",fontsize=11,color=DIM,weight="bold")
ax.annotate("",xy=(6.35,1.8),xytext=(6.35,3.2),arrowprops=dict(arrowstyle="<->",lw=2,color=DIM))
lbl(ax,6.35,1.48,"M2",fontsize=11,color=DIM,weight="bold")
ax.annotate("",xy=(5.0,5.95),xytext=(5.6,5.95),arrowprops=dict(arrowstyle="<->",lw=2,color=DIM))
lbl(ax,4.35,5.95,"M3 →",fontsize=11,color=DIM,weight="bold")
ax.set_xlim(-0.3,10.6); ax.set_ylim(0.55,6.5); ax.axis("off"); ax.set_aspect("equal")
fig.savefig("workspace/sliding-door-lock/diagram-plan.png",dpi=170,bbox_inches="tight",facecolor="white")
plt.close(fig)

# ================= FRONT VIEW =================
fig,ax=plt.subplots(figsize=(13,8))
ax.set_title("FRONT VIEW — from the kitchen, TOP of the door only (not to scale)",fontsize=15,weight="bold",loc="left",pad=12)
ax.add_patch(Rectangle((0,5.9),10,0.8,facecolor="#dee2e6",edgecolor="k",lw=1.6))
ax.text(0.2,6.3,"HEAD JAMB",fontsize=11,weight="bold",ha="left")
ax.text(9.8,6.3,"wire inside frame → LED supply + ESP",fontsize=9.5,ha="right",style="italic")
ax.add_patch(Rectangle((0,0.6),4.6,5.3,facecolor=FIX,alpha=.4,edgecolor="k",lw=1.5))
ax.text(1.7,3.0,"FIXED\nPANEL",ha="center",fontsize=13)
ax.add_patch(Rectangle((3.6,0.6),6.4,5.3,facecolor=MOV,alpha=.35,edgecolor="k",lw=2))
ax.plot([3.6,10],[5.0,5.0],color=MOV,lw=2)
ax.text(7.6,3.2,"MOVING PANEL\ntop rail = band above the line\nhandle is at mid-height, right end",ha="center",fontsize=12)
ax.add_patch(Rectangle((3.6,0.6),1.1,5.3,facecolor=MOV,alpha=.8,edgecolor="k",lw=2))
ax.text(4.15,2.2,"moving stile",ha="center",fontsize=10,rotation=90,color="white",weight="bold")
# motor in head channel above stile
ax.add_patch(Rectangle((3.5,5.92),1.3,0.76,facecolor=MOTOR,alpha=.9,edgecolor="k",lw=2,zorder=6))
lbl(ax,1.95,7.3,"MOTOR — inside head channel,\nshaft points DOWN to the hook",fontsize=10.5,color=MOTOR)
ax.annotate("",xy=(3.9,6.72),xytext=(3.1,7.12),arrowprops=dict(arrowstyle="->",lw=1.6,color=MOTOR))
# hook zone at top of stile
ax.add_patch(Rectangle((3.63,4.95),1.04,0.9,facecolor=HOOK,alpha=.8,edgecolor="k",lw=2,hatch="///",zorder=5))
lbl(ax,6.6,5.45,"HOOK — top ~100 mm of the stile only,\nBEHIND it (see plan view)",fontsize=10.5,color=HOOK)
ax.annotate("",xy=(4.7,5.4),xytext=(5.35,5.45),arrowprops=dict(arrowstyle="->",lw=1.6,color=HOOK))
# manual tab + sensor on jamb face
ax.add_patch(Rectangle((5.35,6.05),0.6,0.35,facecolor=HOOK,edgecolor="k",zorder=6))
lbl(ax,7.7,7.3,"MANUAL TAB on jamb face —\nflip by hand, power dead or not",fontsize=10.5,color=HOOK)
ax.annotate("",xy=(5.7,6.45),xytext=(6.9,7.1),arrowprops=dict(arrowstyle="->",lw=1.6,color=HOOK))
ax.add_patch(Rectangle((8.15,6.08),0.4,0.28,facecolor="white",edgecolor="k",zorder=6))
ax.text(8.62,6.22,"existing sensor",fontsize=9.5,ha="left",color="#444")
# dims
ax.annotate("",xy=(3.3,5.9),xytext=(3.3,6.7),arrowprops=dict(arrowstyle="<->",lw=2,color=DIM))
lbl(ax,2.55,6.3,"M4",fontsize=11,color=DIM,weight="bold")
ax.text(1.55,5.5,"= clearance above top rail,\ninside the channel",fontsize=9.5,color=DIM,ha="center")
ax.annotate("",xy=(9.8,5.0),xytext=(9.8,5.9),arrowprops=dict(arrowstyle="<->",lw=2,color=DIM))
lbl(ax,9.05,5.45,"M5",fontsize=11,color=DIM,weight="bold")
ax.text(9.0,4.72,"= top rail height",fontsize=10,color=DIM,ha="center")
ax.set_xlim(-0.3,10.4); ax.set_ylim(0.3,7.9); ax.axis("off"); ax.set_aspect("equal")
fig.savefig("workspace/sliding-door-lock/diagram-front.png",dpi=170,bbox_inches="tight",facecolor="white")
print("v2 done")
