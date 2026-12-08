#!/usr/bin/env python3
"""Animated programmatic clips for Episode 14 — BT Standards.
Visual standard: diagram itself animates, no Ken Burns. Chromaticity uses
exact CIE 1931 locus + primaries from source.md table (same approach as
ep5 make_clips.py). PIL 1280x720, 30 fps. Beats 1-2: 10 s clips (beat 1's
production clip comes from make_beat1_diagram.py, full segment length).
Beats 3-6 (Nov 26, 2026 restructure): FULL segment-length renders, never
looped — beats 3-4 tell the 601/709/2020/2100 family as one continuous
timeline story; beat 5 is BT.1886 alone; beat 6 is H.273/CICP alone."""
import os, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.path import Path

HERE=os.path.dirname(os.path.abspath(__file__))
CLIPS=os.path.join(HERE,"clips"); FRAMES=os.path.join(HERE,"frames_anim"); STILLS=os.path.join(HERE,"stills")
for d in (CLIPS,FRAMES,STILLS): os.makedirs(d,exist_ok=True)
W,H=1280,720; BG=(16,16,20); FG=(240,240,235); MUT=(175,175,170); ACC=(255,128,0); ACC_TXT=(255,255,255)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
LOCUS=[(0.174,0.005),(0.173,0.005),(0.171,0.005),(0.164,0.011),(0.157,0.018),(0.144,0.030),(0.124,0.058),(0.091,0.133),(0.045,0.295),(0.008,0.538),(0.014,0.750),(0.074,0.834),(0.155,0.806),(0.230,0.754),(0.302,0.692),(0.373,0.625),(0.444,0.555),(0.513,0.487),(0.575,0.424),(0.627,0.373),(0.665,0.335),(0.691,0.308),(0.707,0.293),(0.726,0.274),(0.735,0.265)]
T601=[(0.640,0.330),(0.290,0.600),(0.150,0.060)]
T709=[(0.640,0.330),(0.300,0.600),(0.150,0.060)]
T2020=[(0.708,0.292),(0.170,0.797),(0.131,0.046)]
D65=(0.3127,0.3290)
OX,OY,SC=270,650,660
def P(x,y): return (OX+x*SC, OY-y*SC)
def xy2rgb(x,y):
    if y<1e-6: return (0,0,0)
    X=x/y; Y=1.0; Z=(1-x-y)/y
    r=3.2406*X-1.5372*Y-0.4986*Z; g=-0.9689*X+1.8758*Y+0.0415*Z; b=0.0557*X-0.2040*Y+1.0570*Z
    m=max(r,g,b,1e-6); r,g,b=r/m,g/m,b/m
    return tuple(int(255*max(0.0,c)**(1/2.2)) for c in (r,g,b))
def base_chroma():
    arr=np.zeros((H,W,3),dtype=np.uint8); arr[:]=BG
    path=Path(LOCUS); xs=np.arange(W); gx=(xs-OX)/SC
    for j in range(H):
        yy=(OY-j)/SC; pts=np.column_stack([gx,np.full_like(gx.astype(float),yy)])
        inside=path.contains_points(pts)
        for i in np.where(inside)[0]: arr[j,i]=xy2rgb(gx[i],yy)
    return Image.fromarray(arr)
BASE=base_chroma(); BASE.save(os.path.join(STILLS,"chroma-base.png"))
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def tri_pts(tri): return [P(x,y) for x,y in tri]
def draw_tri(dr,tri,col,width=5,frac=1.0,dots=True):
    pts=tri_pts(tri); pts=pts+[pts[0]]; segs=[]; total=0
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); segs.append((a,b,L)); total+=L
    target=total*frac; done=0
    for a,b,L in segs:
        if done>=target: break
        f=min(1.0,(target-done)/L); e=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
        dr.line([a,e],fill=col,width=width); done+=L
    if dots and frac>=1.0:
        for (px,py),c in zip(tri_pts(tri),[(255,70,60),(80,255,120),(90,140,255)]):
            dr.ellipse([px-11,py-11,px+11,py+11],fill=c,outline=(255,255,255),width=3)
def labels(dr,tri,coords=True):
    for (x,y),lab in zip(tri,["R","G","B"]):
        px,py=P(x,y); dr.text((px+16,py-14),lab,font=F(FB,26),fill=FG)
        if coords: dr.text((px+16,py+16),f"({x:.3f}, {y:.3f})",font=F(FR,20),fill=(255,235,180))
def d65(dr):
    px,py=P(*D65); dr.ellipse([px-9,py-9,px+9,py+9],fill=(255,255,255),outline=(0,0,0),width=3)
    dr.text((px+14,py-30),"D65  (0.3127, 0.3290)",font=F(FB,22),fill=(255,255,255))
def timeline(dr,t,active):
    yrs=[(1982,"601"),(1995,"709"),(2012,"2020"),(2016,"2100")]
    x0,x1,y=90,1190,672; dr.line([x0,y,x1,y],fill=(120,120,130),width=4)
    for yr,lab in yrs:
        x=x0+(yr-1980)/(2018-1980)*(x1-x0)
        on=(lab==active); r=13 if on else 8; col=ACC if on else (150,150,160)
        tcol=ACC_TXT if on else (150,150,160)
        dr.ellipse([x-r,y-r,x+r,y+r],fill=col)
        dx=-4 if lab=="2020" else -22
        dr.text((x+dx,y-42),str(yr),font=F(FB,20 if on else 18),fill=tcol)
        dx2=0 if lab=="2020" else -18
        dr.text((x+dx2,y+14),lab,font=F(FR,18),fill=tcol)
def side(dr,lines,x=790):
    y=150
    for txt,col,sz,bold in lines:
        dr.text((x,y),txt,font=F(FB if bold else FR,sz),fill=col); y+=sz+16
# --- helpers for the full-length restructure clips (beats 3-6) ---
import json as _json
ATEMPO=0.92
def seg_dur(beat):
    out=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",os.path.join(HERE,"audio-umbrella",f"beat{beat}.mp3")],capture_output=True,text=True)
    return float(_json.loads(out.stdout)["format"]["duration"])/ATEMPO
def render_pipe(idx,draw_fn,seconds,base=None):
    """Full-length render: PIL frames piped straight to ffmpeg (no PNG
    files on disk), 30 fps, exactly `seconds` long."""
    if os.environ.get("ONLY") and idx not in [int(v) for v in os.environ["ONLY"].split(",")]:
        print("skip",idx); return
    b=base if base is not None else Image.new("RGB",(W,H),BG)
    n=int(round(seconds*FPS)); out=os.path.join(CLIPS,f"beat{idx}.mp4")
    cmd=["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-r","30",out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for k in range(n):
        im=b.copy(); dr=ImageDraw.Draw(im); draw_fn(dr,k/FPS); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    print("clip",out,seconds)
def d65_name(dr):
    px,py=P(*D65); dr.ellipse([px-9,py-9,px+9,py+9],fill=(255,255,255),outline=(0,0,0),width=3)
    dr.text((px+14,py-12),"D65",font=F(FB,22),fill=(255,255,255))
def pill(dr,x,y,w,h,txt,col=ACC,txtcol=None,sz=19):
    dr.rounded_rectangle([x,y,x+w,y+h],h//2,fill=(16,16,20),outline=col,width=2)
    fnt=F(FB,sz); tw=dr.textlength(txt,font=fnt)
    dr.text((x+(w-tw)/2,y+(h-sz)/2-3),txt,font=fnt,fill=txtcol or FG)
def card(dr,x,y,w,h,title,tcol,lines,slide=1.0,ttxt=None):
    dx=int((1-ease(slide))*70); x+=dx
    dr.rounded_rectangle([x,y,x+w,y+h],12,fill=(24,24,30),outline=tcol,width=3)
    dr.text((x+18,y+12),title,font=F(FB,29),fill=ttxt or tcol)
    yy=y+52
    for txt,col,sz in lines:
        dr.text((x+18,yy),txt,font=F(FR,sz),fill=col); yy+=sz+7
def labels_r(dr,tri):
    """labels() variant for the family clips: the R primary's letter and
    coordinates go LEFT of the dot so they are not clipped by the cards."""
    for (x,y),lab in zip(tri,["R","G","B"]):
        px,py=P(x,y)
        if lab=="R":
            dr.text((px-36,py-14),lab,font=F(FB,26),fill=FG)
            dr.text((px-168,py+16),f"({x:.3f}, {y:.3f})",font=F(FR,20),fill=(255,235,180))
        else:
            dr.text((px+16,py-14),lab,font=F(FB,26),fill=FG)
            dr.text((px+16,py+16),f"({x:.3f}, {y:.3f})",font=F(FR,20),fill=(255,235,180))
FPS=30; N=300
def render(idx,draw_fn,base=None):
    if os.environ.get("ONLY") and idx not in [int(v) for v in os.environ["ONLY"].split(",")]:
        print("skip",idx); return
    fd=os.path.join(FRAMES,f"beat{idx}"); os.makedirs(fd,exist_ok=True)
    b=base if base is not None else Image.new("RGB",(W,H),BG)
    for k in range(N):
        t=k/FPS; im=b.copy(); dr=ImageDraw.Draw(im); draw_fn(dr,t); im.save(os.path.join(fd,f"{k:03d}.png"))
    out=os.path.join(CLIPS,f"beat{idx}.mp4")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",os.path.join(fd,"%03d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-r","30",out],check=True)
    print("clip",out)
# Beat1: BT meaning + 4 pinned specs appear sequentially
def b1(dr,t):
    dr.text((60,120),"BT  =  BROADCAST TELEVISION",font=F(FB,46),fill=ACC_TXT)
    dr.text((60,185),"ITU-R Recommendations — one shared specification",font=F(FR,28),fill=FG)
    items=[("RESOLUTION","How many pixels"),("FRAME RATE","How many pictures / second"),("COLOR PRIMARIES","Which red, green, blue"),("TRANSFER FUNCTION","How light becomes a signal")]
    for i,(a,bb) in enumerate(items):
        if t<1.2+i*1.6: break
        y=260+i*105; dr.rounded_rectangle([60,y,900,y+84],12,outline=ACC,width=3)
        dr.text((84,y+14),a,font=F(FB,30),fill=FG); dr.text((84,y+50),bb,font=F(FR,23),fill=MUT)
    if t>8: dr.text((60,640),"Same numbers everywhere  →  it plays everywhere",font=F(FB,28),fill=(90,255,140))
# NOTE: beat 1's production clip is rendered by make_beat1_diagram.py
# (full segment length) — do NOT render(1, b1) here or it would clobber it.
# Beat2: one picture — the gamut triangle is the hero, D65 fixed.
# No numeric coordinates on screen (owner note, Nov 26, 2026: the exact
# numbers are not meaningful to a viewer): R/G/B letters only, and D65
# is named, never numbered.
def b2_d65(dr):
    px,py=P(*D65); dr.ellipse([px-9,py-9,px+9,py+9],fill=(255,255,255),outline=(0,0,0),width=3)
    dr.text((px+14,py-12),"D65",font=F(FB,22),fill=(255,255,255))
def b2(dr,t):
    draw_tri(dr,T709,(255,255,255),6,frac=min(1,t/3.5)); b2_d65(dr)
    if t>3.5: labels(dr,T709,coords=False)
    side(dr,[("The gamut triangle",ACC_TXT,30,True),("Three primaries, joined up",FG,25,False),("Every reproducible color",FG,25,False),("Lives inside it",FG,25,False),("",FG,10,False),("White point",ACC_TXT,30,True),("D65 — same in every standard",FG,25,False),("The daylight white",MUT,25,False)])
    dr.text((60,690-24),"CIE 1931 chromaticity — the map of all visible colors",font=F(FR,22),fill=MUT)
render(2,b2,base=BASE)
# === Restructure (Nov 26, 2026): beats 3-4 = ONE family story =========
# Shared layout: chromaticity diagram left (base transform), package
# pills top-right, standard cards right, year timeline along the bottom.
# Numeric labels ride the morphing primaries (owner kept them); D65 is
# named only, never numbered (beat 2's treatment).
PKG=[("Primaries"," + white point"),("Resolution",""),("Frame rate",""),("Scanning",""),("Bit depth",""),("Transfer"," + matrix")]
def pkg_pills(dr,t,D,dim=False):
    for i,(a,bb) in enumerate(PKG):
        if not dim and t < D*(0.05+i*0.038): continue
        x=796+(i%2)*226; y=150+(i//2)*52
        col=(110,110,120) if dim else ACC
        pill(dr,x,y,218,42,a+bb,col=col,txtcol=(150,150,158) if dim else FG,sz=16)
def caption_low(dr,txt,col=FG,sz=24):
    fnt=F(FB,sz); tw=dr.textlength(txt,font=fnt)
    dr.text(((W-tw)/2,632),txt,font=fnt,fill=col)
def name_chip(dr,x,y,w,name,sub,edge,a):
    """Timed name plate for a spoken standard designation (Dec 5, 2026):
    dark rounded chip in the family clips' card language — designation in
    bold white, small caption under it, outline in the standard's card
    colour — fading/rising in with alpha a (0..1)."""
    if a<=0: return
    def _b(c1,c2): return tuple(int(c1[i]+(c2[i]-c1[i])*a) for i in range(3))
    y=y+int((1-ease(a))*10)
    dr.rounded_rectangle([x,y,x+w,y+84],10,fill=_b(BG,(26,26,34)),outline=_b(BG,edge),width=3)
    dr.text((x+24,y+11),name,font=F(FB,30),fill=_b(BG,FG))
    dr.text((x+24,y+51),sub,font=F(FR,18),fill=_b(BG,MUT))
D3=seg_dur(3)
def b3n(dr,t):
    u=t/D3
    d65_name(dr)
    pkg_pills(dr,t,D3)
    # triangle state: none -> 601 (trace .30-.42) -> morph to 709 (.58-.72)
    if u<0.30:
        pass
    elif u<0.42:
        draw_tri(dr,T601,(255,210,60),6,frac=(u-0.30)/0.12)
    elif u<0.58:
        draw_tri(dr,T601,(255,210,60),6); labels_r(dr,T601)
    elif u<0.72:
        v=ease((u-0.58)/0.14)
        tri=[(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v) for a,b in zip(T601,T709)]
        draw_tri(dr,T601,(120,120,130),3); draw_tri(dr,tri,(255,255,255),6); labels_r(dr,tri)
    else:
        draw_tri(dr,T709,(255,255,255),6); labels_r(dr,T709)
    # cards
    if u>=0.30:
        lines=[("720 × 486 / 576 lines",FG,24),("Interlaced · 25 / 29.97 fps",FG,24),("8-bit · standard definition",MUT,24)] if u>=0.44 else []
        card(dr,800,304,440,146,"Rec. 601 — 1982",(255,210,60),lines,slide=min(1,(u-0.30)/0.06))
    if u>=0.58:
        lines=[]
        if u>=0.74: lines=[("1920 × 1080 · 16:9",FG,24),("Progressive · 24–60 fps",FG,24)]
        if u>=0.86: lines=lines+[("sRGB: same primaries + white point",(90,255,140),24)]
        card(dr,800,458,440,146,"Rec. 709 — 1990s",(0,220,255),lines,slide=min(1,(u-0.58)/0.06))
    timeline(dr,t,"601" if 0.30<=u<0.58 else ("709" if u>=0.58 else ""))
render_pipe(3,b3n,D3+0.15,base=BASE)
D4=seg_dur(4)
def b4n(dr,t):
    u=t/D4
    d65_name(dr)
    # (no package pills here — beat 3 established them; the right column
    # carries the dimmed earlier cards instead)
    # dimmed earlier cards
    for j,(lab,sub) in enumerate([("Rec. 601 — SD","1982"),("Rec. 709 — HD","1990s")]):
        y=150+j*58
        dr.rounded_rectangle([800,y,1240,y+50],10,fill=(20,20,25),outline=(90,90,100),width=2)
        dr.text((818,y+13),f"{lab}   ·   {sub}",font=F(FR,21),fill=(150,150,158))
    # triangle: 709 -> morph to 2020 (.16-.40) -> hold 2020
    if u<0.16:
        draw_tri(dr,T709,(255,255,255),6); labels_r(dr,T709)
    elif u<0.40:
        v=ease((u-0.16)/0.24)
        tri=[(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v) for a,b in zip(T709,T2020)]
        draw_tri(dr,T709,(120,120,130),3); draw_tri(dr,tri,(0,220,255),6); labels_r(dr,tri)
    else:
        draw_tri(dr,T2020,(0,220,255),6); labels_r(dr,T2020)
    if u>=0.05:
        lines=[]
        if u>=0.24: lines=[("3840 × 2160 · 7680 × 4320",FG,24),("Progressive only · up to 120 fps",FG,24),("10 / 12-bit",FG,24)]
        if u>=0.44: lines=lines+[("Primaries on the spectral locus",ACC_TXT,24)]
        card(dr,800,268,440,178,"Rec. 2020 — 2012",ACC,lines,slide=min(1,(u-0.05)/0.06),ttxt=ACC_TXT)
    # Rec.2100 name chip (Dec 5, 2026): the narration names Rec.2100 at
    # 21.0 s but its card does not land until u 0.58 (~29.2 s) — only the
    # timeline's bare "2100" is on screen at the mention. The chip holds
    # the card's slot from the spoken mention until the card slides in;
    # it is drawn BEFORE the card block so the card paints over it.
    _a=ease((t-21.0)/0.35)
    if t>28.7: _a=min(_a,1-ease((t-28.7)/0.7))
    name_chip(dr,800,452,440,"Rec.2100","HDR television",(90,255,140),_a)
    if u>=0.58:
        lines=[("Same gamut · same frame rates",FG,24),("Brightness redefined: PQ · HLG",FG,24),("HDR television",MUT,24)] if u>=0.72 else []
        card(dr,800,452,440,160,"Rec. 2100 — 2016",(90,255,140),lines,slide=min(1,(u-0.58)/0.06))
        if u>=0.72:
            # brightness gradient bar inside the 2100 card's foot:
            # the one axis this generation redefines
            bx0,bx1,by=818,1222,596
            fw=int((bx1-bx0)*min(1,(u-0.72)/0.16))
            for i in range(fw):
                v=i/(bx1-bx0); dr.line([bx0+i,by,bx0+i,by+10],fill=(int(60+195*v),int(40+110*v),int(20+40*v)))
    # (no closing caption: the final tableau — all four cards, the wide
    # triangle, 2100 lit on the timeline — already says it)
    timeline(dr,t,"2020" if 0.05<=u<0.58 else ("2100" if u>=0.58 else ""))
render_pipe(4,b4n,D4+0.15,base=BASE)
# === Beat 5: BT.1886 alone — the SDR reference display curve ==========
D5=seg_dur(5)
def b5n(dr,t):
    u=t/D5
    x0,y0,cw,ch=110,200,680,400
    dr.text((850,190),"BT.1886",font=F(FB,44),fill=ACC_TXT)
    # Rec.709 name chip (Dec 5, 2026): the beat opens by naming Rec.709
    # (ASR onset 0.67 s) but only BT.1886 is on screen — chip the name
    # under the BT.1886 column for the first sentence (out before s2).
    _a=ease((t-0.67)/0.35)
    if t>5.9: _a=min(_a,1-ease((t-5.9)/0.6))
    name_chip(dr,850,612,370,"Rec.709","The HDTV standard",(0,220,255),_a)
    lines5=[("Reference display curve",FG,27,0.16),("For SDR — the display side",FG,27,0.22),
            ("γ ≈ 2.4",ACC_TXT,30,0.30),("With a black-level offset",FG,27,0.38),
            ("The CRT studio monitor's",MUT,25,0.62),("Response, written down",MUT,25,0.68)]
    yy=252
    for txt,col,sz,on in lines5:
        if u>=on: dr.text((850,yy),txt,font=F(FB if col==ACC_TXT else FR,sz),fill=col)
        yy+=sz+14
    # closing pair lives under the plot, clear of the magnifier inset
    if u>=0.86: dr.text((110,624),"Brightness in → brightness out",font=F(FR,25),fill=FG)
    if u>=0.92: dr.text((110,658),"Nothing about color",font=F(FR,25),fill=MUT)
    dr.rectangle([x0,y0,x0+cw,y0+ch],outline=(130,130,140),width=3)
    dr.text((x0,y0-40),"Brightness out",font=F(FR,22),fill=MUT)
    dr.text((x0+cw-110,y0+ch+12),"Signal in",font=F(FR,22),fill=MUT)
    # in = out reference
    dr.line([x0,y0+ch,x0+cw,y0],fill=(110,110,118),width=3)
    dr.text((x0+cw-238,y0+16),"In = out (no change)",font=F(FR,20),fill=(150,150,158))
    # BT.1886 curve: gamma 2.4 with black offset b (curve leaves the
    # signal axis at x=b, the standard's black-level lift)
    b=0.045; frac=min(1,max(0,(u-0.30)/0.38)); pts=[]
    for i in range(int(cw*frac)+1):
        v=i/cw
        yv=((v-b)/(1-b))**2.4 if v>b else 0.0
        pts.append((x0+i,y0+ch-yv*ch))
    if len(pts)>1: dr.line(pts,fill=ACC,width=7)
    if pts and frac>=1: ex,ey=pts[-1]; dr.ellipse([ex-11,ey-11,ex+11,ey+11],fill=(255,210,60))
    if u>=0.68:
        # magnifier inset: the first 12% of the curve, stretched
        ix0,iy0,iw,ih=850,520,370,150
        dr.line([x0+int(0.12*cw),y0+ch,ix0,iy0+ih],fill=(120,120,130),width=2)
        dr.rectangle([x0,y0+ch-int(0.12*ch),x0+int(0.12*cw),y0+ch],outline=(255,210,60),width=2)
        dr.rounded_rectangle([ix0,iy0,ix0+iw,iy0+ih],10,fill=(22,22,28),outline=(255,210,60),width=2)
        dr.text((ix0+14,iy0+10),"Near black, magnified",font=F(FB,20),fill=(255,210,60))
        ymax=((0.12-b)/(1-b))**2.4
        ip=[]
        for i in range(iw-28+1):
            v=(i/(iw-28))*0.12
            yv=((v-b)/(1-b))**2.4 if v>b else 0.0
            ip.append((ix0+14+i,iy0+ih-24-yv/ymax*(ih-70)))
        if len(ip)>1: dr.line(ip,fill=ACC,width=4)
        bx=ix0+14+int((b/0.12)*(iw-28))
        dr.line([bx,iy0+40,bx,iy0+ih-24],fill=(90,255,140),width=2)
        dr.text((bx+8,iy0+ih-52),"Offset",font=F(FR,19),fill=(90,255,140))
render_pipe(5,b5n,D5+0.15)
# === Beat 6: H.273 / CICP alone — the labelling dictionary =============
# (Beat 6 moved OUT of this episode Dec 3, 2026 — its take survives as
# audio-umbrella/beat6-held-h273.bak.mp3 — so D6 is 0 and the beat-6
# render below is skipped; the guard keeps this file runnable for the
# five beats the episode still has.)
D6=seg_dur(6) if os.path.exists(os.path.join(HERE,"audio-umbrella","beat6.mp3")) else 0
def _lerp(a,b,w): return tuple(int(a[i]+(b[i]-a[i])*w) for i in range(3))
def b6n(dr,t):
    u=t/D6
    # video file card (left)
    fx0,fy0,fx1,fy1=60,180,560,520
    dr.rounded_rectangle([fx0,fy0,fx1,fy1],14,fill=(24,24,30),outline=FG,width=3)
    dr.rectangle([fx0,fy0,fx1,fy0+52],fill=(38,38,46))
    dr.text((fx0+18,fy0+14),"clip.mp4 — H.265 stream",font=F(FB,24),fill=FG)
    dr.text((fx0+18,fy0+66),"The numbers themselves:",font=F(FR,22),fill=MUT)
    dr.text((fx0+18,fy0+96),"Pixels, codes, nothing about",font=F(FR,22),fill=MUT)
    dr.text((fx0+18,fy0+124),"What the codes mean…",font=F(FR,22),fill=MUT)
    tags=[("Primaries","9 · Rec.2020",0.26),("Transfer","16 · PQ",0.36),("Matrix","9 · BT.2020 YCbCr",0.46)]
    for i,(a,bb,on) in enumerate(tags):
        if u<on: continue
        y=fy0+168+i*44
        dr.rounded_rectangle([fx0+18,y,fx1-18,y+38],8,outline=(90,255,140),width=2)
        dr.text((fx0+32,y+8),a,font=F(FB,20),fill=FG)
        dr.text((fx0+250,y+8),bb,font=F(FR,20),fill=(90,255,140))
    if u>=0.56: dr.text((fx0+18,fy1-36),"H.273 code points — carried in the file",font=F(FB,20),fill=ACC_TXT)
    # player window (right): a little scene, wrong until the tags land
    px0,py0,px1,py1=640,180,1220,520
    dr.rounded_rectangle([px0,py0,px1,py1],14,fill=(10,10,14),outline=(130,130,140),width=3)
    w=1-min(1,max(0,(u-0.30)/0.30))  # 1 = fully wrong -> 0 = correct
    sky=_lerp((70,150,235),(150,160,150),w); sun=_lerp((255,205,60),(190,190,170),w); grs=_lerp((70,180,80),(120,140,90),w)
    dr.rectangle([px0+14,py0+14,px1-14,py0+190],fill=sky)
    dr.ellipse([px0+430,py0+44,px0+510,py0+124],fill=sun)
    dr.rectangle([px0+14,py0+190,px1-14,py1-58],fill=grs)
    dr.rectangle([px0+120,py0+150,px0+220,py0+242],fill=_lerp((200,70,60),(150,130,120),w))
    dr.rectangle([px0+120,py0+150,px0+220,py0+242],outline=(0,0,0),width=2)
    if u<0.60:
        dr.text((px0+18,py1-46),"No tags: the player guesses",font=F(FB,23),fill=(255,120,110))
    else:
        dr.text((px0+18,py1-46),"Tags read: shown as intended",font=F(FB,23),fill=(90,255,140))
    if u>=0.76:
        pill(dr,640,548,580,42,"Player reads:  Rec.2020 · PQ · BT.2020 matrix",col=(90,255,140),sz=19)
        caption_low(dr,"One dictionary for every standard in the family",sz=23)
if D6: render_pipe(6,b6n,D6+0.15)
print("all clips done")
