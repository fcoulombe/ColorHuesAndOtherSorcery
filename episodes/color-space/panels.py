#!/usr/bin/env python3
"""Portrait frames + captions for Episode 5 — Color Space (720x1280).

PORTRAIT CONTENT PARITY (owner flag, Nov 29, 2026): the below-card panel
must carry the SAME diagram as the landscape clip in the card above it —
same filled chromaticity diagram, same triangles, same white points — never a
re-drawn flat/outline version (the old chroma() drew a dark-slate outline
locus that appears nowhere in the landscape episode; the remapping panel
even showed the Adobe triangle where the landscape morphs to Rec. 2020,
and the transfer panel had no curves at all). Layout discipline: the
card occupies y 158-536; below-card content lives in y 548-848 ONLY —
the burned caption box (MarginV 330) can reach up to y~858, so nothing
may be drawn at y 849-1029 (the divider hairline at y 1030 predates this
and sits below the caption zone)."""
import math
import os
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
PANELS=os.path.join(HERE,"panels"); os.makedirs(PANELS,exist_ok=True)
W,H=720,1280; BG=(16,16,20); FG=(240,240,235); MUT=(170,170,165); ACC=(255,128,0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FD="/usr/share/fonts/truetype/dejavu"; FB=f"{FD}/DejaVuSans-Bold.ttf"; FR=f"{FD}/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
TITLES=["Model vs Space","Color Gamut","The Chromaticity Diagram","Primary Colors","Remapping Is Geometry","White Points: White Is a Definition","Transfer Function"]
NARR=[
"A color model is just an idea: a way to write a color as a tuple of numbers. Three numbers for R G B. But numbers alone do not tell a screen what to show. A color space pins that model down. It defines the exact primaries, and the exact white, so the same numbers mean the same color on a real device, every time. Some spaces are even physical: a book of printed swatches, each with a name and a number, that you match by eye.",
"Once a space is defined, it can only reach some colors, not all of them. That reachable set is its gamut. For a three primary system, we draw the gamut as a triangle. Every point inside the triangle is a color the space can reproduce, by mixing its three primaries in different amounts. Every point outside is out of reach. Two coordinates are enough to locate any color the triangle contains: its x and y on the diagram.",
"Now meet the map underneath every gamut: the chromaticity diagram. Every color a human eye can see has a place on it, fixed by two coordinates: its x and its y. Plot them all, and they fill that strange shoehorn shape. Its curved edge is the spectral locus: pure spectral light, one wavelength at a time. The straight edge is the line of purples: the two ends mixed, which no single wavelength can make. Every gamut triangle lives inside this shoehorn, and none can ever fill it.",
"Primaries are the ingredients: the three lights, or colorants, that everything else is mixed from. Change a primary, and you change the whole triangle. s R G B and Adobe R G B use the same R G B model, and share their red and blue primaries. But Adobe R G B chooses a greener, more saturated green primary. That one corner pulls outward, the triangle grows, and the space can reproduce vivid greens and cyans that s R G B simply cannot reach.",
"Moving a color from one color space to another sounds abstract, but picture it as geometry. A color is a point in a three-dimensional space, and a gamut is a volume — on a chromaticity diagram, its shadow is a triangle. Remapping picks up the whole volume and carries it into the new space: stretched, rotated, sheared. Between two RGB spaces, that move is a three by three matrix. Points that land outside the new volume have no home: they get clipped, or compressed back in. And there is a catch when the new gamut is bigger. Your code values are a grid: at eight bits, two hundred fifty-six steps per axis. Spread that grid over a bigger volume, and each step covers more color. The smaller space's colors end up using only a fraction of the codes — effectively fewer bits per color, coarser quantization, banding closer than you think. That is why wide-gamut conversions belong in sixteen bit, or floating point.",
"White sounds obvious, until you have to define it. In a color space, white is a chosen point, not a fact of nature. D sixty five means white like average daylight, at six thousand five hundred kelvin. D fifty is warmer, at five thousand kelvin. Those numbers are color temperatures: the color of a black body heated until it glows. Choose daylight as your white, then correct a photo shot under orange indoor light, and the whole image fights you. Wrong white, wrong colors.",
"Finally, a space needs a transfer function: how light becomes a signal, and back again. In the camera, the O E T F, the opto electronic transfer function, turns scene light into a picture signal. In the display, the E O T F does the reverse, turning the signal back into light. Put the two together and you get the O O T F, scene light all the way to displayed light, usually non linear by design. Next time, we go deep on transfer functions.",
]
DISPLAY=[t.replace("s R G B","sRGB").replace("Adobe R G B","Adobe RGB").replace("R G B","RGB").replace("O E T F","OETF").replace("E O T F","EOTF").replace("O O T F","OOTF") for t in NARR]
LOCUS=[(0.174,0.005),(0.173,0.005),(0.171,0.005),(0.164,0.011),(0.157,0.018),(0.144,0.030),(0.124,0.058),(0.091,0.133),(0.045,0.295),(0.008,0.538),(0.014,0.750),(0.074,0.834),(0.155,0.806),(0.230,0.754),(0.302,0.692),(0.373,0.625),(0.444,0.555),(0.513,0.487),(0.575,0.424),(0.627,0.373),(0.665,0.335),(0.691,0.308),(0.707,0.293),(0.726,0.274),(0.735,0.265)]
SRGB=[(0.640,0.330),(0.300,0.600),(0.150,0.060)]; ADOBE=[(0.640,0.330),(0.210,0.710),(0.150,0.060)]
REC=[(0.708,0.292),(0.170,0.797),(0.131,0.046)]
D65=(0.3127,0.3290); D50=(0.3457,0.3585)
PL=[(0.447,0.407),(0.405,0.391),(0.373,0.373),(0.3457,0.3585),(0.3127,0.3290),(0.283,0.297),(0.264,0.268)]
# Planckian chromaticities for the beat-6 panel legend (the same
# standard table as make_clips.py's BB; log-T interpolation).
_BB_PANEL=[(1000,(0.6527,0.3444)),(1500,(0.5857,0.3931)),(2000,(0.5267,0.4133)),(2500,(0.4770,0.4137)),(3000,(0.4369,0.4041)),(4000,(0.3805,0.3768)),(5000,(0.3451,0.3516)),(6500,(0.3135,0.3237)),(8000,(0.2952,0.3048)),(10000,(0.2807,0.2884)),(20000,(0.2590,0.2610))]
def _bb_xy_panel(T):
    T=max(_BB_PANEL[0][0],min(_BB_PANEL[-1][0],T))
    for (t0,p0),(t1,p1) in zip(_BB_PANEL,_BB_PANEL[1:]):
        if t0<=T<=t1:
            u=(math.log(T)-math.log(t0))/(math.log(t1)-math.log(t0))
            return (p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u)
    return _BB_PANEL[-1][1]
def _contains(poly,pts):
    """Point-in-polygon test (vectorized even-odd ray casting).
    Replaces matplotlib.path.Path.contains_points — matplotlib was
    the only non-PIL/numpy dependency on the owner's Mac build path
    and his Mac has no matplotlib (build failure Nov 29, 2026), so it
    was removed at the source. Verified against matplotlib on every
    input this module feeds it: identical on the 53,628-point locus
    raster grid and on the sRGB cloud test; the photo cloud differs
    on exactly one pixel whose chromaticity sits within 1.6e-16 of
    the locus edge (a last-ulp coin flip in either implementation),
    which reshuffles beat 2's seeded 4,000-dot subsample — same
    cloud, same colours, statistically identical dot placement."""
    poly=np.asarray(poly,dtype=np.float64)
    x=pts[:,0]; y=pts[:,1]
    inside=np.zeros(len(pts),dtype=bool)
    for i in range(len(poly)):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%len(poly)]
        with np.errstate(divide="ignore",invalid="ignore"):
            xint=x1+(y-y1)*(x2-x1)/(y2-y1)
        inside^=((y1>y)!=(y2>y))&(x<xint)
    return inside
# Banner fit (owner flag, Nov 29, 2026): the portrait banner text
# must sit inside SAFE side margins. The files themselves did not
# overflow the 720 frame, but social players scale the 720x1280
# video to fill taller phone screens and crop ~9% off each side —
# the beat titles (worst: beat 6, ink to x=694) and the masthead
# (ink from x=36) landed in that crop zone and read as clipped on
# the published Reel. One mechanism for every banner line: shrink
# the font until the line fits SAFE_W, drawn from SAFE_X, so all
# banner ink lives within x 72..648 on every beat.
SAFE_X=72; SAFE_W=W-2*SAFE_X
def _fit(dr,text,path,size):
    f=F(path,size)
    while dr.textlength(text,font=f)>SAFE_W and size>18:
        size-=1; f=F(path,size)
    return f
def base(idx):
    im=Image.new("RGB",(W,H),BG); dr=ImageDraw.Draw(im)
    dr.text((SAFE_X,34),"COLOR, HUES, AND OTHER SORCERY",font=_fit(dr,"COLOR, HUES, AND OTHER SORCERY",FB,25),fill=ACC_TXT)
    dr.text((SAFE_X,72),"Episode 5 \u00b7 Color Space",font=_fit(dr,"Episode 5 \u00b7 Color Space",FR,24),fill=MUT)
    title=TITLES[idx]
    dr.text((SAFE_X,108),title,font=_fit(dr,title,FB,37),fill=FG)
    dr.rounded_rectangle([24,158,696,536],14,outline=(70,70,76),width=3)
    dr.line([36,1030,684,1030],fill=(60,60,66),width=2)
    return im,dr
# ---- chromaticity recap: the SAME filled chromaticity diagram as
# the landscape clips (make_clips.py base_chroma / xy2rgb), drawn once at
# panel scale and pasted into each frame. Geometry: xy origin at
# (COX, COY), CSC px per unit; the locus patch spans y 548-795, inside
# the below-card zone (548-848) and clear of the caption box (~858+).
COX,COY,CSC=251,795,290
def _xy2rgb(x,y):
    if y<1e-6: return (0,0,0)
    X=x/y; Y=1.0; Z=(1-x-y)/y
    r=3.2406*X-1.5372*Y-0.4986*Z; g=-0.9689*X+1.8758*Y+0.0415*Z; b=0.0557*X-0.2040*Y+1.0570*Z
    m=max(r,g,b,1e-6); r,g,b=r/m,g/m,b/m
    return tuple(int(255*max(0.0,c)**(1/2.2)) for c in (r,g,b))
_PATCH=None
def _locus_patch():
    """Filled-diagram raster for xy x in [0,0.75], y in [0,0.85] at CSC —
    pixel-identical colour math to the landscape base_chroma()."""
    global _PATCH
    if _PATCH is not None: return _PATCH
    pw,ph=round(0.75*CSC),round(0.85*CSC)
    gx=(np.arange(pw)+0.5)*0.75/pw
    arr=np.zeros((ph,pw,3),dtype=np.uint8); arr[:]=BG
    for j in range(ph):
        yy=0.85-(j+0.5)*0.85/ph
        pts=np.column_stack([gx,np.full(pw,yy)])
        inside=_contains(LOCUS,pts)
        for i in np.where(inside)[0]: arr[j,i]=_xy2rgb(gx[i],yy)
    _PATCH=Image.fromarray(arr)
    return _PATCH
def _P(x,y): return (COX+x*CSC,COY-y*CSC)
_CLOUD=None
def _cloud_dots_panel():
    """Beat 2's pixel cloud at panel scale: the photo's colours
    plotted at their chromaticities — the same Rec. 2020 read of
    stills/photo-market.png as make_clips.py's beat-2 cloud —
    subsampled for the small patch. Returns (x, y, colour, inside)
    tuples in the clip's settled state: inside dots veiled (x0.6),
    outside dots lit (x1.4)."""
    global _CLOUD
    if _CLOUD is not None: return _CLOUD
    _CLOUD=[]
    path=os.path.join(HERE,"stills","photo-market.png")
    if not os.path.exists(path): return _CLOUD
    photo=Image.open(path).convert("RGB")
    gw,gh=170,114
    small=photo.resize((gw,gh),Image.LANCZOS)
    px=np.asarray(small).astype(np.float64)/255.0
    lin=np.where(px<=0.04045,px/12.92,((px+0.055)/1.055)**2.4)
    R,G,B=lin[...,0],lin[...,1],lin[...,2]
    X=0.636958*R+0.144617*G+0.168881*B
    Y=0.262700*R+0.677998*G+0.059302*B
    Z=0.000000*R+0.028073*G+1.060985*B
    S=X+Y+Z; S[S<1e-9]=1e-9
    pts=np.column_stack([(X/S).ravel(),(Y/S).ravel()])
    cols=np.asarray(small).reshape(-1,3).astype(np.uint8)
    keep=_contains(LOCUS,pts)&(cols.max(axis=1)>40)
    idx=np.where(keep)[0]
    rng=np.random.default_rng(7)
    if len(idx)>4000: idx=rng.choice(idx,4000,replace=False)
    ins=_contains(SRGB,pts[idx])
    lift=255.0*(cols[idx].astype(np.float64)/255.0)**0.72
    for (x,y),c,i in zip(pts[idx],lift,ins):
        cc=tuple(int(v) for v in (c*0.6 if i else np.clip(c*1.4,0,255)))
        _CLOUD.append((float(x),float(y),cc,bool(i)))
    return _CLOUD
def chroma(im,dr,triangles=(),whites=(),planckian=False,cloud=False):
    patch=_locus_patch()
    im.paste(patch,(COX,COY-patch.height))
    dr=ImageDraw.Draw(im)
    if cloud:
        for x,y,c,ins in _cloud_dots_panel():
            px,py=_P(x,y)
            if ins: dr.rectangle([px-1,py-1,px+1,py+1],fill=c)
            else: dr.ellipse([px-2,py-2,px+2,py+2],fill=c)
    cols=[(255,70,60),(80,255,120),(90,140,255)]
    if planckian:
        pp=[_P(x,y) for x,y in PL]; dr.line(pp,fill=(255,255,255),width=3,joint="curve")
    for tri in triangles:
        tp=[_P(x,y) for x,y in tri]; dr.line(tp+[tp[0]],fill=(255,255,255),width=4,joint="curve")
        for (px,py),c in zip(tp,cols): dr.ellipse([px-8,py-8,px+8,py+8],fill=c,outline=(255,255,255),width=3)
    for (wx,wy),c in whites:
        px,py=_P(wx,wy); dr.ellipse([px-7,py-7,px+7,py+7],fill=c,outline=(0,0,0),width=2)
    return dr
FOOT1,FOOT2=802,830  # below-card annotation slots (bottom edge ~854)
def p1(im,dr):
    dr.text((48,566),"MODEL: abstract tuples of numbers",font=F(FB,28),fill=FG)
    dr.text((48,610),"( 0.8 , 0.2 , 0.1 )  \u2014 just numbers",font=F(FR,27),fill=MUT)
    dr.text((48,662),"SPACE: model + primaries + white",font=F(FB,28),fill=ACC_TXT)
    dr.text((48,706),"= the same color, on real devices",font=F(FR,27),fill=FG)
    dr.text((48,752),"Or physical: a book of printed swatches",font=F(FR,23),fill=MUT)
    for i,c in enumerate([(200,30,30),(240,140,30),(240,210,40),(40,180,80),(40,120,220),(130,60,200)]):
        x=48+i*104; dr.rectangle([x,784,x+88,840],fill=c,outline=(90,90,96),width=2)
def p2(im,dr):
    # Mirror the landscape clip's settled end state (Nov 29, 2026 —
    # the pixel-cloud beat): the photo's cloud on the filled diagram,
    # the sRGB triangle over it, and the x/y probe on the mix point.
    dr=chroma(im,dr,triangles=[SRGB],cloud=True)
    px,py=[int(v) for v in _P(0.38,0.36)]
    for xx in range(COX,px-10,9): dr.line([xx,py,xx+5,py],fill=(255,210,60),width=2)
    for yy in range(py+10,COY,9): dr.line([px,yy,px,yy+5],fill=(255,210,60),width=2)
    dr.ellipse([px-7,py-7,px+7,py+7],fill=(255,210,60),outline=(0,0,0),width=2)
    dr.text((48,FOOT1),"Inside = reproducible \u00b7 outside = out of reach",font=F(FR,24),fill=FG)
    dr.text((48,FOOT2),"Probe point: x = 0.38 \u00b7 y = 0.36",font=F(FR,24),fill=(255,210,60))
def p3(im,dr):
    # Owner ruling (Nov 29, 2026): NO gamut triangle in this beat's
    # panel either — the diagram itself is the subject; the triangle
    # belongs to the gamut beats (p2 / p_remap keep theirs). The
    # footer stays as words, echoing the narration's closing line.
    # Nov 29, 2026 (accompaniment rework): the landscape card now
    # opens with the 1931 colour-matching sequence (Ep4's lab +
    # plotting footage) before the diagram — FOOT1 mirrors that
    # mapping story; the ruling line moves to FOOT2, unchanged.
    # Dec 6, 2026 (terminology restructure): the panel names the
    # diagram's two edges in the free zone left of the patch — the
    # curved edge is the spectral locus, the straight edge is the
    # line of purples; the diagram as a whole is never called the
    # locus (owner correction).
    dr=chroma(im,dr)
    dr.text((48,596),"Curved edge:",font=F(FR,20),fill=MUT)
    dr.text((48,622),"Spectral locus",font=F(FB,21),fill=FG)
    dr.text((48,672),"Straight edge:",font=F(FR,20),fill=MUT)
    dr.text((48,698),"Line of purples",font=F(FB,21),fill=(200,120,255))
    dr.text((48,FOOT1),"Plotted from matching experiments in 1931",font=F(FR,24),fill=FG)
    dr.text((48,FOOT2),"All visible colors \u2014 no triangle fills it",font=F(FR,24),fill=ACC_TXT)
def p4(im,dr):
    dr=chroma(im,dr,triangles=[ADOBE])
    tp=[_P(x,y) for x,y in SRGB]; dr.line(tp+[tp[0]],fill=(255,210,60),width=3,joint="curve")
    dr.text((48,FOOT1),"White: Adobe RGB \u00b7 yellow: sRGB",font=F(FR,24),fill=FG)
    dr.text((48,FOOT2),"One greener primary \u2192 bigger gamut",font=F(FR,24),fill=ACC_TXT)
def p_remap(im,dr):
    # Landscape beat 5 morphs sRGB -> Rec. 2020 (NOT Adobe — fixed
    # Nov 29, 2026; the old panel drew the Adobe triangle here).
    dr=chroma(im,dr,triangles=[SRGB,REC])
    dr.text((48,FOOT1),"The volume moves: stretched, rotated, sheared",font=F(FR,24),fill=FG)
    dr.text((48,FOOT2),"Bigger gamut + same bits \u2192 coarser steps",font=F(FR,24),fill=ACC_TXT)
def p5(im,dr):
    dr=chroma(im,dr,triangles=[SRGB],whites=[(D65,(255,255,255)),(D50,(255,180,80))],planckian=True)
    # Mirror the landscape card's black-body heating sequence
    # (Nov 29, 2026 accompaniment rework): a small legend in the
    # free zone left of the locus patch — glow dots in the real
    # Planckian colours (same table as make_clips.py's BB) at the
    # temperatures the sequence passes through.
    dr.text((48,560),"A black body,",font=F(FR,20),fill=MUT)
    dr.text((48,584),"heated:",font=F(FR,20),fill=MUT)
    for (T,yy) in [(1800,630),(5000,680),(10000,730)]:
        c=_xy2rgb(*_bb_xy_panel(T))
        dr.ellipse([48,yy,70,yy+22],fill=c,outline=(200,200,205),width=2)
        dr.text((82,yy),f"{T} K",font=F(FR,20),fill=FG)
    dr.text((48,FOOT1),"D65 \u00b7 6500 K \u00b7 daylight white",font=F(FB,24),fill=FG)
    dr.text((48,FOOT2),"D50 \u00b7 5000 K \u00b7 warmer white",font=F(FB,24),fill=(255,180,80))
def p6(im,dr):
    # The landscape beat's actual diagram: the three transfer-curve
    # panels (same gammas, same notes) — the old panel was a text-only
    # list with no curves at all (fixed Nov 29, 2026). Nov 29, 2026
    # (accompaniment rework): the OETF note now names the process
    # the card's new sensor sequence shows — light into charge
    # (electrons in the wells), charge out as byte values.
    panels6=[("OETF",0.45,("Camera:","Light \u2192 charge \u2192 bytes")),("EOTF",2.2,("Display:","Signal \u2192 light")),("OOTF",1.15,("Scene light \u2192","displayed light"))]
    for k,(lab,g,note) in enumerate(panels6):
        x0=24+k*232; y0=600; cw,ch=208,158
        dr.text((x0,y0-34),lab,font=F(FB,30),fill=ACC_TXT)
        dr.rectangle([x0,y0,x0+cw,y0+ch],outline=(130,130,140),width=3)
        pts=[]
        for i in range(cw+1):
            tt=i/cw; pts.append((x0+i,y0+ch-(tt**g)*ch))
        dr.line(pts,fill=(255,128,0),width=5,joint="curve")
        ex,ey=pts[-1]; dr.ellipse([ex-7,ey-7,ex+7,ey+7],fill=(255,210,60))
        for li,ln in enumerate(note):
            tw=dr.textlength(ln,font=F(FR,19))
            dr.text((x0+(cw-tw)/2,y0+ch+10+li*24),ln,font=F(FR,19),fill=MUT)
    dr.text((48,820),"OOTF = OETF + EOTF \u2014 usually non-linear",font=F(FB,21),fill=FG)
PANELS_FN=[p1,p2,p3,p4,p_remap,p5,p6]
for i in range(7):
    im,dr=base(i); PANELS_FN[i](im,dr); im.save(os.path.join(PANELS,f"beat{i+1}.png"))
print("frames done")
def ass_time(t):
    h=int(t//3600); m=int((t%3600)//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter SemiBold,40,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,1,0,0,2,36,36,330,1
Style: CapBox,Inter SemiBold,40,&H66000000,&H000000FF,&H00000000,&H00000000,0,0,1,0,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
# ------------------------------------------------------------------
# Caption text system (pilot, Nov 27, 2026 — owner: the burned-in
# portrait captions broke sentences mid-phrase, e.g. a cue reading
# "own way. And the standards keep evolving. If you don't define",
# and the DejaVu Bold was hard to read).
#
# Rules now:
#   * a cue NEVER crosses a sentence boundary; a sentence too long
#     for one cue breaks only at a clause boundary (comma / semicolon
#     / colon / em dash; a conjunction is the fallback) — never
#     mid-phrase. make_subtitles.py imports split_sentences() and
#     cue_chunks() from here, so the SRTs and the burned .ass carry
#     identical cue texts.
#   * the font is Inter SemiBold, bundled at build-tools/fonts/
#     (SIL OFL 1.1, LICENSE-Inter.txt beside it) so the VM and the
#     Mac render identical captions: libass gets it via the subtitles
#     filter's fontsdir (wired in build_umbrella.py); PIL measures
#     with it by path (CAP_FONT_PATH).
#   * white text sits on a semi-transparent black ROUNDED box: an ASS
#     drawing event (layer 0) under each cue (layer 1), sized from
#     PIL measurements of the cue's own display lines — the cue text
#     carries explicit \N breaks at exactly those lines, and
#     WrapStyle 2 stops libass re-wrapping them.
FONT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "build-tools", "fonts"))
CAP_FONT_PATH = os.path.join(FONT_DIR, "Inter-SemiBold.ttf")
CAP_FONT_NAME = "Inter SemiBold"
CAP_SIZE = 40
CAP_MARGIN_LR = 36
CAP_MARGIN_V = 330  # raised from 54 (Nov 28, 2026): social safe zone — at 54 the
# caption box sat in the bottom ~55 px of the 720x1280 frame, inside the
# Reels / TikTok / Shorts UI band; 330 puts the box bottom at ~305 px above
# the frame bottom, clearing the ~300 px UI zone (same fix as ep1/ep2; frame
# grabs in verify-cappos/). The Cap style's MarginV in HDR above must stay
# EQUAL to this value — the box geometry is derived from it.
CAP_MAXW = W - 2 * CAP_MARGIN_LR      # 648 px of text width
CAP_MAX_CHARS = 84                    # per cue (~2 lines, SRT convention)
CAP_ZH_CHARS = 36                     # CJK: no spaces; ~2 lines of glyphs
BOX_PAD_X, BOX_PAD_Y, BOX_R = 22, 13, 14
LINE_PITCH = 52                       # libass line advance at CAP_SIZE (measured)

_cap_font = None
_cap_draw = None


def _capf():
    global _cap_font, _cap_draw
    if _cap_font is None:
        _cap_font = ImageFont.truetype(CAP_FONT_PATH, CAP_SIZE)
        _cap_draw = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    return _cap_font


def cap_lines(text):
    """Wrap `text` into the display lines the caption style will use
    (greedy word wrap at CAP_MAXW, measured with the bundled font)."""
    f = _capf()
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if _cap_draw.textlength(t, font=f) <= CAP_MAXW:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def split_sentences(text):
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+|(?<=[.!?][\"\u201d])\s+", text.strip()) if s.strip()]
    merged = []
    for s in parts:  # keep quoted speech whole: rejoin fragments split inside a quote
        if merged and (merged[-1].count('"') + merged[-1].count("\u201c")) % 2 == 1:
            merged[-1] += " " + s
        else:
            merged.append(s)
    return merged


_CONJ = {
    "en": ("because", "while", "when", "which", "who", "that", "and", "but", "or", "so", "if", "as"),
    "fr": ("parce", "lorsque", "quand", "qui", "que", "et", "mais", "ou", "si", "comme"),
    "es": ("porque", "cuando", "que", "y", "pero", "o", "si", "como"),
    "it": ("perché", "quando", "che", "e", "ma", "o", "se", "come"),
    "pt": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pt-br": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pt-pt": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pa": (),
    "zh": (),
}


def _clause_pieces(sentence):
    """Split a sentence at clause punctuation, keeping the punctuation
    attached to the piece it ends. CJK punctuation included."""
    return [p for p in re.split(
        r"(?<=[,;:\uFF0C\uFF1B\uFF1A\u3001])\s+|(?<=\u2014)\s+|(?<=\u2014\u2014)",
        sentence) if p]


def _fits(t, cap, measure):
    return len(t) <= cap and (measure is None or measure(t) <= 2)


def _split_long(piece, cap, lang, measure):
    """One clause piece that alone exceeds the cue limits: break it at
    a conjunction if one leaves a fitting head, else at the word
    boundary that fills the cue best. Never mid-word."""
    out, rest = [], piece
    conj = _CONJ.get(lang, ())
    while rest and not _fits(rest, cap, measure):
        words = [(m.start(), m.group(0)) for m in re.finditer(r"\S+", rest)]
        cpos = [s for s, w in words if s > 0 and w.strip(",;:.!?").lower() in conj]
        spos = [s for s, w in words if s > 0]
        cut = None
        for pool in (cpos, spos):
            good = [b for b in pool if _fits(rest[:b].rstrip(), cap, measure)]
            if good:
                cut = good[-1]
                break
        if cut is None:
            if cpos or spos:
                cut = (cpos or spos)[0]
            elif lang == "zh":
                cut = cap  # no boundaries at all: character cut (not hit by Ep1's texts)
            else:
                break
        if cut >= len(rest):
            break
        out.append(rest[:cut].rstrip())
        rest = rest[cut:].lstrip()
    if rest:
        out.append(rest)
    return out


def cue_chunks(sentence, lang="en", measure=None):
    """Caption cues for ONE sentence: the sentence stays whole if it
    fits a cue; otherwise consecutive clause pieces are packed up to
    the cue limits. `measure(text) -> line count` (PIL) may add a
    2-line cap on top of the character cap."""
    cap = CAP_ZH_CHARS if lang == "zh" else CAP_MAX_CHARS
    if _fits(sentence, cap, measure):
        return [sentence]
    pieces = []
    for p in _clause_pieces(sentence):
        pieces.extend([p] if _fits(p, cap, measure) else _split_long(p, cap, lang, measure))
    joiner = "" if lang == "zh" else " "
    chunks, cur = [], ""
    for p in pieces:
        cand = (cur + joiner + p) if cur else p
        if cur and not _fits(cand, cap, measure):
            chunks.append(cur)
            cur = p
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def _rrect_path(x0, y0, x1, y1, r):
    """ASS drawing path for a rounded rectangle (cubic corners)."""
    k = r * 0.5523
    f = lambda v: f"{v:.0f}"
    return (
        f"m {f(x0 + r)} {f(y0)} l {f(x1 - r)} {f(y0)} "
        f"b {f(x1 - r + k)} {f(y0)} {f(x1)} {f(y0 + r - k)} {f(x1)} {f(y0 + r)} "
        f"l {f(x1)} {f(y1 - r)} "
        f"b {f(x1)} {f(y1 - r + k)} {f(x1 - r + k)} {f(y1)} {f(x1 - r)} {f(y1)} "
        f"l {f(x0 + r)} {f(y1)} "
        f"b {f(x0 + r - k)} {f(y1)} {f(x0)} {f(y1 - r + k)} {f(x0)} {f(y1 - r)} "
        f"l {f(x0)} {f(y0 + r)} "
        f"b {f(x0)} {f(y0 + r - k)} {f(x0 + r - k)} {f(y0)} {f(x0 + r)} {f(y0)}")



def write_ass(idx, dur):
    """Caption file for beat idx (0-based) timed to the real segment
    length. Cues are sentence/clause chunks (cue_chunks); each cue is
    preceded by its rounded backing-box drawing, sized from the PIL-
    measured display lines the cue text carries as \\N breaks."""
    chunks = []
    for s in split_sentences(DISPLAY[idx]):
        chunks.extend(cue_chunks(s, "en", measure=lambda t: len(cap_lines(t))))
    total = sum(len(c.split()) for c in chunks)
    lines, t = [], 0.0
    for c in chunks:
        d = dur * len(c.split()) / total
        disp = cap_lines(c)
        tw = max(_cap_draw.textlength(ln, font=_capf()) for ln in disp)
        bw = tw + 2 * BOX_PAD_X
        bh = len(disp) * LINE_PITCH + BOX_PAD_Y
        x0 = (W - bw) / 2
        y1 = H - CAP_MARGIN_V + 12 + BOX_PAD_Y
        y0 = y1 - bh
        box = ("{\\an7\\pos(0,0)\\p1}" + _rrect_path(x0, y0, x0 + bw, y1, BOX_R)
               + "{\\p0}")
        lines.append(f"Dialogue: 0,{ass_time(t)},{ass_time(t + d)},CapBox,,0,0,0,,{box}")
        lines.append(f"Dialogue: 1,{ass_time(t)},{ass_time(t + d)},Cap,,0,0,0,,"
                     + "\\N".join(disp))
        t += d
    path = os.path.join(PANELS, f"beat{idx + 1}.ass")
    with open(path, "w") as f:
        f.write(HDR + "\n".join(lines) + "\n")
    return path


if __name__=="__main__": pass
