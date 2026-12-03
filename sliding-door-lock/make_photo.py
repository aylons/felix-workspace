#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
src="workspace/user/files/104571_3_dq27.jpg"
im=Image.open(src).convert("RGB")
W,H=im.size
B=330
canvas=Image.new("RGB",(W,H+B),"white")
canvas.paste(im,(0,0))
d=ImageDraw.Draw(canvas,"RGBA")
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
def label(x,y,text,fill,size=36,leader=None):
    f=F(FB,size)
    tmp=ImageDraw.Draw(Image.new("RGB",(10,10)))
    bb=tmp.multiline_textbbox((0,0),text,font=f,spacing=6)
    w,h=bb[2]-bb[0],bb[3]-bb[1]; pad=15
    d.rounded_rectangle([x,y,x+w+2*pad,y+h+2*pad],radius=16,fill=fill)
    d.multiline_text((x+pad,y+pad-4),text,font=f,fill="white",spacing=6)
    if leader:
        sx,sy,tx,ty=leader
        d.line([sx,sy,tx,ty],fill=fill,width=9)
        d.ellipse([tx-13,ty-13,tx+13,ty+13],fill=fill,outline="white",width=4)
    return (x,y,x+w+2*pad,y+h+2*pad)
OR=(232,89,12,235); BL=(38,102,178,235); GY=(70,70,70,235); PU=(112,72,182,235); GR=(19,115,51,235)
# hook overlay on top of stile end face
d.rounded_rectangle([768,968,884,1190],radius=10,fill=(232,89,12,110),outline=(232,89,12),width=9)
label(40,55,"HEAD JAMB — motor hides\nin the channel below this trim",GY,leader=(430,225,430,875))
label(40,690,"FIXED PANEL\n(behind, does not move)",GY,leader=(300,825,330,1235))
label(845,110,"PIVOT — up in the channel,\nbehind the moving stile.\nShaft from motor above.",PU,size=34,leader=(1000,300,818,958))
label(905,1330,"MOVING PANEL (front)\n— nothing is added to it",BL,leader=(1250,1470,1250,1620))
label(880,1790,"HOOK (orange, top only) —\nswings in from behind,\ncovers this end face",OR,leader=(1010,1790,838,1200))
label(40,1710,"THE POCKET — dark slit: gap\nbehind the moving stile.\nThis gap = M1 (caliper here)",GR,leader=(430,1710,768,1130))
d.text((40,H+28),"YOUR PHOTO — top of meeting stile, door closed",font=F(FB,40),fill="black")
d.text((40,H+95),"Orange / purple = the ONLY new parts, all on the fixed side.",font=F(FR,36),fill="black")
d.text((40,H+150),"Blue = moving panel: no holes, no wires, no parts on it.",font=F(FR,36),fill="black")
d.text((40,H+205),"Grey = frame / fixed panel. Green = where to measure M1.",font=F(FR,36),fill="black")
d.text((40,H+260),"Same colours and names as the plan-view schematic.",font=F(FR,36),fill="black")
canvas.save("workspace/sliding-door-lock/diagram-photo.png")
print("photo v2 done", canvas.size)
