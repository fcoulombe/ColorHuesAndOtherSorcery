#!/usr/bin/env python3
"""Animated programmatic clips for Episode 5 — v2 visual standard (owner
feedback Nov 25, 2026): the diagram itself animates (no Ken Burns / zoompan),
each beat opens with its topic header as on-screen text (~3 s), and key
terms / labels / values are rendered on screen by this code (localizable —
no text is baked into any generated clip). Frames: PIL at 1280x720, 15 fps,
10 s per beat. Chromaticity geometry uses the exact CIE 1931 xy locus,
gamut primaries and white points from the episode brief."""
import os, subprocess, math, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.path import Path

HERE=os.path.dirname(os.path.abspath(__file__))
CLIPS=os.path.join(HERE,"clips"); FRAMES=os.path.join(HERE,"frames_anim")
os.makedirs(FRAMES,exist_ok=True)
W,H=1280,720; BG=(16,16,20); FG=(240,240,235); MUT=(175,175,170); ACC=(255,128,0)
ACC_TXT=(255,255,255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
LOCUS=[(0.174,0.005),(0.173,0.005),(0.171,0.005),(0.164,0.011),(0.157,0.018),(0.144,0.030),(0.124,0.058),(0.091,0.133),(0.045,0.295),(0.008,0.538),(0.014,0.750),(0.074,0.834),(0.155,0.806),(0.230,0.754),(0.302,0.692),(0.373,0.625),(0.444,0.555),(0.513,0.487),(0.575,0.424),(0.627,0.373),(0.665,0.335),(0.691,0.308),(0.707,0.293),(0.726,0.274),(0.735,0.265)]
WL=[380,400,420,440,450,460,470,480,490,500,510,520,530,540,550,560,570,580,590,600,610,620,630,650,700]
SRGB=[(0.640,0.330),(0.300,0.600),(0.150,0.060)]; ADOBE=[(0.640,0.330),(0.210,0.710),(0.150,0.060)]; REC=[(0.708,0.292),(0.170,0.797),(0.131,0.046)]
D65=(0.3127,0.3290); D50=(0.3457,0.3585)
# chromaticity mapping: xy -> pixel, diagram centred-left
OX,OY,SC=300,640,640
def P(x,y): return (OX+x*SC, OY-y*SC)
def xy2rgb(x,y):
    if y<1e-6: return (0,0,0)
    X=x/y; Y=1.0; Z=(1-x-y)/y
    r=3.2406*X-1.5372*Y-0.4986*Z; g=-0.9689*X+1.8758*Y+0.0415*Z; b=0.0557*X-0.2040*Y+1.0570*Z
    m=max(r,g,b,1e-6); r,g,b=r/m,g/m,b/m
    return tuple(int(255*max(0.0,c)**(1/2.2)) for c in (r,g,b))
def base_chroma():
    arr=np.zeros((H,W,3),dtype=np.uint8); arr[:]=BG
    path=Path(LOCUS); xs=np.arange(W)
    gx=(xs-OX)/SC
    for j in range(H):
        yy=(OY-j)/SC; pts=np.column_stack([gx,np.full_like(gx.astype(float),yy)])
        inside=path.contains_points(pts)
        for i in np.where(inside)[0]: arr[j,i]=xy2rgb(gx[i],yy)
    im=Image.fromarray(arr); return im
BASE=base_chroma(); BASE.save(os.path.join(HERE,"stills","chroma-base.png"))
def header(dr,text,t):
    if t<3.2:
        a=1.0 if t<2.6 else max(0.0,(3.2-t)/0.6)
        box=Image.new("RGBA",(W,92),(0,0,0,int(200*a))); ImageDraw.Draw(box)
        tmp=Image.new("RGBA",(W,H),(0,0,0,0)); tmp.paste(box,(0,24))
        td=ImageDraw.Draw(tmp); f=F(FB,44)
        td.text((36,44),text,font=f,fill=ACC_TXT+(int(255*a),))
        return tmp
    return None
def compose(base,draw_fn,t,head):
    im=base.copy(); dr=ImageDraw.Draw(im,"RGBA"); draw_fn(dr,t)
    ov=header(dr,head,t)
    if ov: im=Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB")
    return im
def tri_pts(tri): return [P(x,y) for x,y in tri]
def draw_tri(dr,tri,col,width=5,frac=1.0,dots=True):
    pts=tri_pts(tri); pts=pts+[pts[0]]
    # progressive perimeter
    segs=[]; total=0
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
def labels_rgb(dr,tri,dy=0):
    for (x,y),lab in zip(tri,["R","G","B"]):
        px,py=P(x,y); dr.text((px+16,py-14+dy),lab,font=F(FB,26),fill=FG)
FPS=15; N=150
def render(idx,draw_fn,head,base=None):
    fd=os.path.join(FRAMES,f"beat{idx}"); os.makedirs(fd,exist_ok=True)
    b=base if base is not None else Image.new("RGB",(W,H),BG)
    for k in range(N):
        t=k/FPS; im=compose(b,draw_fn,t,head); im.save(os.path.join(fd,f"{k:03d}.png"))
    out=os.path.join(CLIPS,f"beat{idx}.mp4")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",os.path.join(fd,"%03d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-r","30",out],check=True)
    print("animated clip",out)
def ease(u): return u*u*(3-2*u)
# ---- Beat 1: model vs space ----
def b1(dr,t):
    dr.text((60,150),"COLOR MODEL",font=F(FB,34),fill=FG)
    dr.text((60,200),"( 0.80 , 0.20 , 0.10 )",font=F(FB,40),fill=ACC_TXT)
    dr.text((60,258),"Numbers only — which color is it?",font=F(FR,26),fill=MUT)
    u=ease(min(1,max(0,(t-4.5)/2.5)))
    c1=tuple(int(a+(b-a)*u) for a,b in zip((150,60,40),(204,51,26)))
    c2=tuple(int(a+(b-a)*u) for a,b in zip((90,30,90),(204,51,26)))
    dr.rectangle([60,320,360,520],fill=c1,outline=(200,200,205),width=3)
    dr.rectangle([400,320,700,520],fill=c2,outline=(200,200,205),width=3)
    dr.text((60,540),"Device A",font=F(FR,24),fill=MUT); dr.text((400,540),"Device B",font=F(FR,24),fill=MUT)
    if t>4.5:
        dr.text((780,150),"COLOR SPACE",font=F(FB,34),fill=ACC_TXT)
        dr.text((780,205),"Model + primaries + white point",font=F(FR,27),fill=FG)
        for i,(lab,c) in enumerate([("R",(255,70,60)),("G",(80,255,120)),("B",(90,140,255))]):
            x=780+i*130; dr.ellipse([x,280,x+54,334],fill=c); dr.text((x+16,345),lab,font=F(FB,26),fill=FG)
        dr.ellipse([780,430,834,484],fill=(245,245,245)); dr.text((850,445),"White = D65",font=F(FR,26),fill=FG)
        if t>7: dr.text((780,540),"Now both devices agree ✓",font=F(FB,28),fill=(90,255,140))
# Beat 1 (Model vs space) is NOT rendered here anymore (Nov 28, 2026):
# its clip is a full-segment-length 30 fps grab sequence from
# make_beat1_grab.py (the b1 function above is the retired flicker page,
# kept for reference only — do not re-enable this render line).
# render(1,b1,"What is a Color Space?")
# ---- Beat 2: gamut ----
def b2(dr,t):
    draw_tri(dr,SRGB,(255,255,255),6,frac=min(1,t/3))
    if t>1: labels_rgb(dr,SRGB)
    if t>3:
        u=((t-3)%6)/6; ang=u*2*math.pi
        cx,cy=0.38+0.13*math.cos(ang),0.36+0.13*math.sin(ang)
        px,py=P(cx,cy); dr.ellipse([px-13,py-13,px+13,py+13],fill=(255,210,60),outline=(0,0,0),width=3)
        wts=[0.33+0.3*math.cos(ang),0.33+0.3*math.sin(ang),0.34-0.3*math.sin(ang)]
        dr.text((760,180),"Any color inside = a mix",font=F(FB,30),fill=FG)
        for i,(lab,c,v) in enumerate([("R",(255,70,60),wts[0]),("G",(80,255,120),wts[1]),("B",(90,140,255),wts[2])]):
            y=250+i*70; dr.text((760,y),lab,font=F(FB,28),fill=c); dr.rectangle([820,y+4,820+max(4,v*340),y+30],fill=c)
        dr.text((760,480),"Outside the triangle = out of gamut",font=F(FR,26),fill=MUT)
    dr.text((60,660),"CIE 1931 chromaticity — x →, y ↑",font=F(FR,22),fill=MUT)
# Beat 2 (Color Gamut) is NOT rendered by the loop-unit path anymore
# (Nov 29, 2026): the owner ran an A/B test (pilot-ab/) and chose
# Pilot A — a real photo's pixels streaming onto the filled locus —
# over the old b2 page above and over Pilot B (a 3D xyY solid slice,
# built for beat 3; not adopted — both pilots stay in pilot-ab/ as
# the A/B record). The renderer below IS that pilot, integrated:
# full segment length at true 30 fps, timed to the ASR word onsets,
# so build_umbrella.py never loops it. b2 above is the retired page,
# kept for reference only — do not re-enable its render line.
# render(2,b2,"Color Gamut",base=BASE)
#
# The photo (stills/photo-market.png, a generated market scene) is
# interpreted as a wide-gamut (Rec. 2020) image — the standard
# gamut-demo construction — so its most saturated cyans/greens/reds
# genuinely land outside the sRGB triangle; dot colours are the
# photo's own displayed colours. Staging (segment seconds; ASR
# onsets in pilot-ab/asr-onsets.json): photo fades in from 0.7 s;
# pixels stream 5.28 -> ~15.9 s ("That reachable set is its gamut");
# the sRGB triangle draws 10.50 -> 12.94 ("we draw the gamut as a
# triangle"); mix point + R/G/B bars 16.70 -> 20.96 ("by mixing its
# three primaries"); at 20.96 ("Every point outside") the triangle's
# interior veils down and the outside dots light up in their own
# colours; the x/y probe lands at 25.72 ("locate"), the x dashes +
# label at 29.15, the y dashes + label at 29.70.
PHOTO2=os.path.join(HERE,"stills","photo-market.png")
def _seg_dur(beat):
    out=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",os.path.join(HERE,"audio-umbrella",f"beat{beat}.mp3")],capture_output=True,text=True)
    return float(json.loads(out.stdout)["format"]["duration"])/0.92
def _cloud_dots():
    """Sample the photo once: per-dot photo position (fractions of
    the photo rect), chromaticity, displayed colour, in/out of the
    sRGB triangle. Deterministic (fixed seeds) — the same dot set
    the pilot used (11,000 dots)."""
    photo=Image.open(PHOTO2).convert("RGB")
    gw,gh=170,114
    small=photo.resize((gw,gh),Image.LANCZOS)
    px=np.asarray(small).astype(np.float64)/255.0
    lin=np.where(px<=0.04045,px/12.92,((px+0.055)/1.055)**2.4)
    R,G,B=lin[...,0],lin[...,1],lin[...,2]
    # Rec. 2020 -> XYZ (D65): the photo read as a wide-gamut image
    X=0.636958*R+0.144617*G+0.168881*B
    Y=0.262700*R+0.677998*G+0.059302*B
    Z=0.000000*R+0.028073*G+1.060985*B
    S=X+Y+Z; S[S<1e-9]=1e-9
    xs,ys=X/S,Y/S
    pts=np.column_stack([xs.ravel(),ys.ravel()])
    inside=Path(SRGB).contains_points(pts)
    in_locus=Path(LOCUS).contains_points(pts)
    cols=np.asarray(small).reshape(-1,3).astype(np.uint8)
    keep=in_locus&(cols.max(axis=1)>40)
    idx=np.where(keep)[0]
    rng=np.random.default_rng(7)
    if len(idx)>11000: idx=rng.choice(idx,11000,replace=False)
    exy=pts[idx]; ecol=cols[idx]; eins=inside[idx]
    # brightness lift so the dots read against the bright locus fill
    ecol=(255.0*(ecol.astype(np.float64)/255.0)**0.72).astype(np.uint8)
    gx=(idx%gw)/(gw-1); gy=(idx//gw)/(gh-1)
    return gx,gy,exy,ecol,eins
def _hdr2(im,text,t):
    if t>=3.2: return im
    a=1.0 if t<2.6 else max(0.0,(3.2-t)/0.6)
    ov=Image.new("RGBA",im.size,(0,0,0,0))
    box=Image.new("RGBA",(im.width,92),(0,0,0,int(200*a)))
    ov.paste(box,(0,24))
    td=ImageDraw.Draw(ov); td.text((36,44),text,font=F(FB,44),fill=ACC_TXT+(int(255*a),))
    return Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB")
def _stream2(draw_fn,dur,out):
    """Stream frames to ffmpeg (image2pipe) — true unique-frame
    30 fps, no frame files on disk (the pilot's mechanism)."""
    n=int(math.ceil(dur*30))+2
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","image2pipe","-framerate","30","-i","-","-an","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-crf","17",out],stdin=subprocess.PIPE)
    for k in range(n):
        draw_fn(k/30.0).save(p.stdin,"PNG")
        if k%300==0: print(f"beat2 frame {k}/{n}",flush=True)
    p.stdin.close(); p.wait()
    print("full-length clip",out)
def _base_chroma_wh(w,h,ox,oy,sc):
    """base_chroma() at an arbitrary stage geometry (portrait)."""
    arr=np.zeros((h,w,3),dtype=np.uint8); arr[:]=BG
    path=Path(LOCUS); xs=np.arange(w); gx=(xs-ox)/sc
    for j in range(h):
        yy=(oy-j)/sc; pts=np.column_stack([gx,np.full_like(gx.astype(float),yy)])
        inside=path.contains_points(pts)
        for i in np.where(inside)[0]: arr[j,i]=xy2rgb(gx[i],yy)
    return Image.fromarray(arr)
def _tri2(dr,tri,col,width,frac,P):
    """draw_tri() with an explicit xy->pixel mapping (portrait)."""
    pts=[P(x,y) for x,y in tri]; pts=pts+[pts[0]]
    segs=[]; total=0
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); segs.append((a,b,L)); total+=L
    target=total*frac; done=0
    for a,b,L in segs:
        if done>=target: break
        f=min(1.0,(target-done)/L); e=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
        dr.line([a,e],fill=col,width=width); done+=L
    if frac>=1.0:
        for (px,py),c in zip([P(x,y) for x,y in tri],[(255,70,60),(80,255,120),(90,140,255)]):
            dr.ellipse([px-11,py-11,px+11,py+11],fill=c,outline=(255,255,255),width=3)
def _lab2(dr,tri,P):
    for (x,y),lab in zip(tri,["R","G","B"]):
        px,py=P(x,y); dr.text((px+16,py-14),lab,font=F(FB,26),fill=FG)
def _cloud_draw(dots,base,L):
    """One orientation's draw(t) for the beat-2 pixel cloud. L is the
    layout: stage W/H, locus origin/scale, photo rect + caption
    point, the mix-bar rail, the out-of-gamut line spot, the footer,
    and the probe-label spots. Staging times are the pilot's."""
    gx,gy,exy,col,inside=dots
    col_out=np.clip(col.astype(np.float64)*1.4,0,255).astype(np.uint8)
    N=len(gx); W,H=L["W"],L["H"]
    def P2(x,y): return (L["OX"]+x*L["SC"],L["OY"]-y*L["SC"])
    ex=L["OX"]+exy[:,0]*L["SC"]; ey=L["OY"]-exy[:,1]*L["SC"]
    pr=L["photo"]
    sx=pr[0]+gx*pr[2]; sy=pr[1]+gy*pr[3]
    rng=np.random.default_rng(11)
    order=rng.random(N)
    t0=5.28+10.6*(order**0.85)          # stream window 5.28 -> ~15.9
    flight=0.85
    arc=rng.uniform(14,46,N)*rng.choice([-1,1],N)
    landed=np.zeros((H,W,3),dtype=np.uint8)
    stamped=np.zeros(N,dtype=bool)
    photo_full=Image.open(PHOTO2).convert("RGB").resize((pr[2],pr[3]),Image.LANCZOS)
    mix_pt=P2(0.38,0.36)
    def stamp(x,y,c,r=2):
        xi,yi=int(round(x)),int(round(y))
        x0,x1=max(0,xi-r),min(W,xi+r+1); y0,y1=max(0,yi-r),min(H,yi+r+1)
        if x1>x0 and y1>y0: landed[y0:y1,x0:x1]=c
    def draw(t):
        im=base.copy()
        # photo: in by 2.4 s, fades as its pixels leave
        flown=float(np.mean(t>t0+flight)) if t>5.0 else 0.0
        if t>0.7 and flown<0.99:
            a=ease((t-0.7)/1.7)*(1.0-ease(flown/0.98))
            if a>0.02:
                ph=photo_full.copy()
                if a<1.0: ph=Image.blend(Image.new("RGB",ph.size,BG),ph,a)
                im.paste(ph,(pr[0],pr[1]))
                dr0=ImageDraw.Draw(im)
                dr0.rectangle([pr[0]-2,pr[1]-2,pr[0]+pr[2]+2,pr[1]+pr[3]+2],outline=(120,120,128),width=2)
                if t<12.0: dr0.text(L["photo_cap"],"One photo — every colour in it",font=F(FR,25),fill=MUT)
        # stamp newly landed dots into the persistent layer
        new=(t>=t0+flight)&~stamped
        for i in np.where(new)[0]: stamp(ex[i],ey[i],col[i]); stamped[i]=True
        lay=Image.fromarray(landed)
        mask=Image.fromarray((landed.max(axis=2)>0).astype(np.uint8)*255)
        im.paste(lay,(0,0),mask)
        dr=ImageDraw.Draw(im,"RGBA")
        # in-flight dots
        fly=(t>=t0)&(t<t0+flight)
        for i in np.where(fly)[0]:
            u=ease((t-t0[i])/flight)
            mx=(sx[i]+ex[i])/2; my=(sy[i]+ey[i])/2-arc[i]
            x=(1-u)*(1-u)*sx[i]+2*(1-u)*u*mx+u*u*ex[i]
            y=(1-u)*(1-u)*sy[i]+2*(1-u)*u*my+u*u*ey[i]
            c=tuple(int(v) for v in col[i])
            dr.ellipse([x-2.5,y-2.5,x+2.5,y+2.5],fill=c)
        # sRGB triangle on the narration's cue (10.50 -> 12.94)
        if t>=10.50:
            _tri2(dr,SRGB,(255,255,255),6,frac=min(1,(t-10.50)/2.44),P=P2)
            if t>=12.94: _lab2(dr,SRGB,P2)
        # mix point + R/G/B bars (16.70 -> 20.96)
        if 16.70<=t<20.96:
            ang=(t-16.70)*1.5
            wts=[0.33+0.3*math.cos(ang),0.33+0.3*math.sin(ang),0.34-0.3*math.sin(ang)]
            dr.ellipse([mix_pt[0]-13,mix_pt[1]-13,mix_pt[0]+13,mix_pt[1]+13],fill=(255,210,60),outline=(0,0,0),width=3)
            dr.text(L["head_xy"],"Any color inside = a mix",font=F(FB,30),fill=FG)
            for i,(lab,c,v) in enumerate([("R",(255,70,60),wts[0]),("G",(80,255,120),wts[1]),("B",(90,140,255),wts[2])]):
                y=L["bar_ys"][i]
                dr.text((L["bar_label_x"],y),lab,font=F(FB,28),fill=c)
                dr.rectangle([L["bar_x"],y+4,L["bar_x"]+max(4,v*340),y+30],fill=c)
        # outside dots lit (from 20.96): the triangle's interior is
        # veiled down and the outside dots light up in their own
        # colours, pulsing — no rings (in the pilot they merged into
        # a white band where the cloud hugs the triangle edges).
        if t>=20.96:
            dr.polygon([P2(x,y) for x,y in SRGB],fill=(10,10,14,115))
            out_idx=np.where(~inside)[0]
            if t<24.13:
                pulse=0.5+0.5*math.sin((t-20.96)*4.2); r=2.7+0.8*pulse
            else:
                r=3.0
            for i in out_idx:
                c=tuple(int(v) for v in col_out[i])
                dr.ellipse([ex[i]-r,ey[i]-r,ex[i]+r,ey[i]+r],fill=c)
            _tri2(dr,SRGB,(255,255,255),5,frac=1.0,P=P2)
            _lab2(dr,SRGB,P2)
            dr.text(L["s5_xy"],"Outside the triangle = out of gamut",font=F(FR,26),fill=(255,190,170))
        # x/y probe (point at 25.72, x at 29.15, y at 29.70)
        if t>=25.72:
            px,py=mix_pt
            dr.ellipse([px-13,py-13,px+13,py+13],fill=(255,210,60),outline=(0,0,0),width=3)
            if t>=29.15:
                for yy in range(int(py)+18,L["dash_down"],14):
                    dr.line([px,yy,px,min(yy+7,L["dash_down"])],fill=(255,210,60),width=3)
                dr.text((px+L["x_lab_dx"],L["x_lab_y"]),"x = 0.38",font=F(FB,27),fill=(255,210,60))
            if t>=29.70:
                for xx in range(L["dash_left"],int(px)-18,14):
                    dr.line([xx,py,min(xx+7,int(px)-18),py],fill=(255,210,60),width=3)
                dr.text((L["y_lab_x"],py-44),"y = 0.36",font=F(FB,27),fill=(255,210,60))
        if L["footer_xy"]: dr.text(L["footer_xy"],"CIE 1931 chromaticity — x →, y ↑",font=F(FR,22),fill=MUT)
        return _hdr2(im,"Color Gamut",t)
    return draw
_LAND2=dict(W=W,H=H,OX=OX,OY=OY,SC=SC,photo=(745,168,500,333),photo_cap=(745,515),
            head_xy=(760,180),bar_label_x=760,bar_x=820,bar_ys=(250,320,390),
            s5_xy=(760,480),footer_xy=(60,660),dash_down=664,x_lab_dx=-52,x_lab_y=672,
            dash_left=66,y_lab_x=66)
# portrait: native 720x1280 restage (the beat-1 pattern) — locus fit
# to the portrait width, photo in the top zone, the mix bars and the
# out-of-gamut line in the zone the photo vacates, probe labels at
# the diagram's foot; content y 148-1001, bottom zone left clear.
_PORT2=dict(W=720,H=1280,OX=150,OY=952,SC=540,photo=(150,148,420,280),photo_cap=(150,442),
            head_xy=(90,180),bar_label_x=90,bar_x=150,bar_ys=(235,305,375),
            s5_xy=(90,180),footer_xy=None,dash_down=966,x_lab_dx=-50,x_lab_y=974,
            dash_left=168,y_lab_x=168)
def render_beat2():
    dots=_cloud_dots()
    dur=_seg_dur(2)+0.5   # full segment length + headroom (beats 1/5 pattern): never looped
    _stream2(_cloud_draw(dots,BASE,_LAND2),dur,os.path.join(CLIPS,"beat2.mp4"))
    os.makedirs(os.path.join(CLIPS,"portrait"),exist_ok=True)
    pbase=_base_chroma_wh(720,1280,_PORT2["OX"],_PORT2["OY"],_PORT2["SC"])
    _stream2(_cloud_draw(dots,pbase,_PORT2),dur,os.path.join(CLIPS,"portrait","beat2.mp4"))
render_beat2()
# ---- Beat 3: the chromaticity diagram ----
def b3(dr,t):
    n=len(LOCUS); frac=min(1,t/5); m=max(2,int(n*frac))
    pts=[P(x,y) for x,y in LOCUS[:m]]; dr.line(pts,fill=(255,255,255),width=7,joint="curve")
    if frac>=1: dr.line([pts[-1],pts[0]],fill=(200,120,255),width=7)
    wl=WL[min(m-1,n-1)]
    dr.text((760,170),f"{wl} nm",font=F(FB,52),fill=ACC_TXT)
    dr.text((760,240),"Pure spectral light,",font=F(FR,28),fill=FG); dr.text((760,280),"one wavelength at a time",font=F(FR,28),fill=FG)
    if t>5.5:
        dr.text((760,360),"The line of purples",font=F(FR,28),fill=(200,120,255))
    # Owner ruling (Nov 29, 2026): NO gamut triangle in this beat —
    # the diagram itself is the subject and a triangle inside it is
    # confusing; triangles belong to the gamut beats (2 and 5). The
    # closing narration sentence stays as words only, over the bare
    # diagram. (The line is also split in two: at FB 27 it measures
    # 590 px from x=760 and overflowed the right edge of the frame.)
    if t>8:
        dr.text((760,430),"Every gamut lives inside —",font=F(FB,27),fill=FG)
        dr.text((760,466),"none fills it",font=F(FB,27),fill=FG)
    dr.text((60,660),"The chromaticity diagram: every color humans can see",font=F(FB,24),fill=FG)
# Beat 3 is NOT rendered by the loop-unit path anymore (Nov 29,
# 2026): render_beat3() at the bottom of this file renders it at
# full segment length with the Ep4 mapping sequence accompanying
# the diagram. b3 above is the retired 10 s page, kept for
# reference only — do not re-enable this render line.
# render(3,b3,"The Chromaticity Diagram",base=BASE)
# ---- Beat 4: primaries compare ----
def b4(dr,t):
    if t<3.5:
        draw_tri(dr,SRGB,(255,210,60),6); labels_rgb(dr,SRGB)
        dr.text((760,180),"sRGB",font=F(FB,44),fill=(255,210,60))
        dr.text((760,240),"G  (0.30, 0.60)",font=F(FR,28),fill=FG)
    elif t<7.5:
        u=ease((t-3.5)/3)
        g=(0.300+(0.210-0.300)*u,0.600+(0.710-0.600)*u)
        tri=[SRGB[0],g,SRGB[2]]; draw_tri(dr,SRGB,(255,210,60),3)
        draw_tri(dr,tri,(255,255,255),6); labels_rgb(dr,tri)
        dr.text((760,180),"Adobe RGB",font=F(FB,44),fill=ACC_TXT)
        # QA fix (Nov 26): print Adobe's fixed green primary, NOT the
        # interpolated animating value (mid-transition frames previously
        # read e.g. "G (0.25, 0.66)", which is not any real primary).
        dr.text((760,240),"G  (0.21, 0.71)",font=F(FR,28),fill=FG)
        dr.text((760,300),"Greener green → bigger gamut",font=F(FR,27),fill=FG)
    else:
        # QA fix (Nov 26): Rec. 2020 phase REMOVED — the narration never
        # mentions Rec. 2020. Hold the finished Adobe RGB comparison.
        draw_tri(dr,SRGB,(255,210,60),3); draw_tri(dr,ADOBE,(255,255,255),5)
        labels_rgb(dr,ADOBE)
        dr.text((760,180),"Adobe RGB",font=F(FB,44),fill=ACC_TXT)
        dr.text((760,240),"G  (0.21, 0.71)",font=F(FR,28),fill=FG)
        dr.text((760,300),"Greener green → bigger gamut",font=F(FR,27),fill=FG)
        dr.text((760,360),"Same RGB model —",font=F(FR,27),fill=MUT); dr.text((760,398),"different primaries, different space",font=F(FR,27),fill=MUT)
render(4,b4,"Primary Colors",base=BASE)
# ---- Beat 5: white points ----
PL=[(0.447,0.407),(0.405,0.391),(0.373,0.373),(0.3457,0.3585),(0.3127,0.3290),(0.283,0.297),(0.264,0.268)]
def b5(dr,t):
    pp=[P(x,y) for x,y in PL]; dr.line(pp,fill=(255,255,255),width=4,joint="curve")
    u=0.5+0.5*math.sin(t*0.9)
    wx=D50[0]+(D65[0]-D50[0])*u; wy=D50[1]+(D65[1]-D50[1])*u
    # skew triangle slightly with white
    tri=[(x+(wx-0.33)*0.25,y+(wy-0.344)*0.25) for x,y in SRGB]
    draw_tri(dr,tri,(255,255,255),4)
    px,py=P(wx,wy); dr.ellipse([px-16,py-16,px+16,py+16],fill=(255,240,200),outline=(0,0,0),width=4)
    for (pt,lab,c) in [(D65,"D65",(255,255,255)),(D50,"D50",(255,180,80))]:
        qx,qy=P(*pt); dr.ellipse([qx-8,qy-8,qx+8,qy+8],fill=c); dr.text((qx+14,qy-12),lab,font=F(FB,24),fill=c)
    K=int(5000+1500*u)
    dr.text((760,170),f"{K} K",font=F(FB,52),fill=ACC_TXT)
    dr.text((760,240),"D50 · 5000 K · warm",font=F(FR,27),fill=(255,180,80))
    dr.text((760,285),"D65 · 6500 K · daylight",font=F(FR,27),fill=FG)
    dr.text((760,360),"White is a definition —",font=F(FR,27),fill=MUT); dr.text((760,398),"the color of a heated black body",font=F(FR,27),fill=MUT)
    if t>7.5: dr.text((760,470),"Wrong white → wrong colors",font=F(FB,28),fill=(255,90,80))
# Beat 6 is NOT rendered by the loop-unit path anymore (Nov 29,
# 2026): render_beat6() at the bottom of this file renders it at
# full segment length with the black-body heating sequence.
# b5 above is the retired 10 s page (its white point oscillated
# D50<->D65 — the loop the owner objected to), kept for reference
# only — do not re-enable this render line.
# render(6,b5,"White Points",base=BASE)
# ---- Beat 6: transfer functions ----
def b6(dr,t):
    panels=[("OETF",0.45,"Camera: scene light → signal"),("EOTF",2.2,"Display: signal → light"),("OOTF",1.15,"Scene light → displayed light")]
    for k,(lab,g,note) in enumerate(panels):
        x0=45+k*415; y0=170; cw,ch=370,380
        dr.rectangle([x0,y0,x0+cw,y0+ch],outline=(130,130,140),width=3)
        dr.text((x0,y0-58),lab,font=F(FB,36),fill=ACC_TXT)
        frac=min(1,max(0,(t-0.7*k)/4))
        pts=[]
        for i in range(int(cw*frac)+1):
            tt=i/cw; v=tt**g; pts.append((x0+i,y0+ch-v*ch))
        if len(pts)>1: dr.line(pts,fill=(255,128,0),width=7,joint="curve")
        if pts:
            ex,ey=pts[-1]; dr.ellipse([ex-11,ey-11,ex+11,ey+11],fill=(255,210,60))
        dr.text((x0,y0+ch+18),note,font=F(FR,21),fill=MUT)
    if t>7: dr.text((45,650),"OOTF = OETF + EOTF — usually non-linear",font=F(FB,28),fill=FG)
# Beat 7 is NOT rendered by the loop-unit path anymore (Nov 29,
# 2026): render_beat7() at the bottom of this file renders it at
# full segment length with the light -> sensor -> bytes sequence.
# b6 above is the retired 10 s page, kept for reference only —
# do not re-enable this render line.
# render(7,b6,"Transfer Function")
# Beat 5 (Remapping is geometry, added Nov 26, 2026) is NOT rendered here:
# its clip is a full-segment-length 30 fps diagram from make_beat5_diagram.py.
print("all animated clips done")


# ================================================================
# Beats 3 / 6 / 7 accompaniment rework (Nov 29, 2026 — owner:
# "content is awesome but the videos are less than impressive.
# instead of looping the current sequences over and over, accompany
# them with cooler sequences"). All three beats are now FULL
# segment-length, true unique-frame 30 fps renders (the
# render_beat2 pattern, _stream2), so build_umbrella's loop_fc
# takes its passthrough path — nothing loops, no loop joins.
# The diagrams still carry the facts; the new sequences accompany
# them (the Ep4 beat-3 pattern: footage/process first, diagram
# carrying the explanation). Staging is timed to ASR word onsets
# (faster-whisper small.en on audio-umbrella/beatN.mp3; segment
# seconds = raw / 0.92).
# ================================================================
import shutil
GEN_DIR = os.path.join(HERE, "gen")
EP4_GEN = os.path.join(HERE, "..", "ep4-lms-pantone-xyz", "gen")
GEN_LAB = "media-generation-ep4-beat3-lab-0-e474290b-b261-498c-ba47-e8a2d610a53f.mp4"
GEN_PLOT = "media-generation-ep4-beat3-plotting-0-fdf61d8f-db85-4652-906e-12e17ec4e3c5.mp4"

def _ensure_gen():
    """The Ep4 beat-3 generated footage, reused (not regenerated)
    for Ep5 beat 3 — copied into this episode's gen/ so the episode
    stays self-contained."""
    os.makedirs(GEN_DIR, exist_ok=True)
    for fn in (GEN_LAB, GEN_PLOT):
        dst = os.path.join(GEN_DIR, fn)
        if not os.path.exists(dst):
            shutil.copyfile(os.path.join(EP4_GEN, fn), dst)

def _gen_frames(genfile, tag):
    """Extract a generated clip at 30 fps, 1280x720 JPEG frames
    (Ep4 make_beat3's method). The source is 24 fps native; fps=30
    is the standard conform the build itself applies — NOT the old
    15 fps extraction that caused the Ep4 beat-2 frame-doubling."""
    fd = os.path.join(FRAMES, f"gen3{tag}")
    os.makedirs(fd, exist_ok=True)
    if not os.path.exists(os.path.join(fd, "001.jpg")):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                        os.path.join(GEN_DIR, genfile),
                        "-vf", "fps=30,scale=1280:720", "-q:v", "3",
                        os.path.join(fd, "%03d.jpg")], check=True)
    return fd

class _Seq:
    """Sequential frame loader for an extracted gen-clip frame dir
    (Ep4 make_beat3's loader)."""
    def __init__(self, fd):
        self.fd = fd
        self.cache = {}
        self.last = sorted(os.listdir(fd))[-1]
    def at(self, t):
        k = max(1, int(round(t * 30)) + 1)
        if k not in self.cache:
            p = os.path.join(self.fd, f"{k:03d}.jpg")
            if not os.path.exists(p):  # past the end: hold last frame
                p = os.path.join(self.fd, self.last)
            self.cache = {k: Image.open(p).convert("RGB")}
        return self.cache[k]

# ---- Planckian helpers (beats 6): standard CIE Planckian-locus
# chromaticities, log-T interpolation; colours via the episode's
# own xy2rgb so the glow matches the diagram's colour math. ----
BB = [(1000, (0.6527, 0.3444)), (1200, (0.6257, 0.3586)),
      (1500, (0.5857, 0.3931)), (1800, (0.5490, 0.4079)),
      (2000, (0.5267, 0.4133)), (2500, (0.4770, 0.4137)),
      (3000, (0.4369, 0.4041)), (3500, (0.4053, 0.3909)),
      (4000, (0.3805, 0.3768)), (4500, (0.3610, 0.3639)),
      (5000, (0.3451, 0.3516)), (5500, (0.3320, 0.3411)),
      (6000, (0.3221, 0.3318)), (6500, (0.3135, 0.3237)),
      (7000, (0.3064, 0.3166)), (8000, (0.2952, 0.3048)),
      (10000, (0.2807, 0.2884)), (12000, (0.2719, 0.2779)),
      (20000, (0.2590, 0.2610))]

def _bb_xy(T):
    T = max(BB[0][0], min(BB[-1][0], T))
    for (t0, p0), (t1, p1) in zip(BB, BB[1:]):
        if t0 <= T <= t1:
            u = (math.log(T) - math.log(t0)) / (math.log(t1) - math.log(t0))
            return (p0[0] + (p1[0] - p0[0]) * u,
                    p0[1] + (p1[1] - p0[1]) * u)
    return BB[-1][1]

def _bb_rgb(T):
    return xy2rgb(*_bb_xy(T))

def _lerp3(a, b, u):
    return tuple(int(round(a[i] + (b[i] - a[i]) * u)) for i in range(3))

def _pline_frac(dr, pts, col, width, frac):
    """Progressive polyline: draw `frac` of the total path length."""
    segs = []
    total = 0.0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, L))
        total += L
    target = total * frac
    done = 0.0
    for a, b, L in segs:
        if done >= target:
            break
        f = min(1.0, (target - done) / L) if L else 1.0
        e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        dr.line([a, e], fill=col, width=width)
        done += L

# ---- Beat 3: the chromaticity diagram — the Ep4 XYZ mapping
# sequence accompanies the beat (owner's direction): the 1931 lab
# (scientists at the colour-matching apparatus) and the plotting
# hands first, then the triangle-free diagram. Dec 6, 2026
# TERMINOLOGY RESTRUCTURE (owner correction): the diagram is the
# chromaticity diagram; the spectral locus is ONLY its curved
# edge, and the straight edge is the line of purples — the old
# narration named the whole shoehorn "the spectral locus". New
# staging (segment seconds; sentence onsets from silencedetect on
# the re-recorded take, raw/0.92): lab over "Now meet the map
# underneath every gamut: the chromaticity diagram" (0.0) into
# "Every color a human eye can see has a place on it" (5.70);
# crossfade 8.2-9.0; plotting hands over the coordinates sentence
# and "Plot them all, and they fill that strange shoehorn shape"
# (13.20); crossfade centred on "Its curved edge is the spectral
# locus" (17.37); the diagram then stands as the MAP first (axis
# labels + the footer naming the diagram), the curved edge traces
# over "pure spectral light, one wavelength at a time" (19.17-
# 22.77) with the locus named beside the trace; the purple line
# draws on "The straight edge is the line of purples" (24.08-
# 25.58, label from 25.7); the closing lines land on "Every gamut
# triangle lives inside this shoehorn" (31.22) — words only, NO
# triangle (owner ruling, Nov 29, 2026, kept). ----
def _draw_beat3():
    _ensure_gen()
    lab = _Seq(_gen_frames(GEN_LAB, "lab"))
    plot = _Seq(_gen_frames(GEN_PLOT, "plot"))
    XF1 = (8.2, 9.0)
    XF2 = (16.97, 17.77)
    TRACE_T0, TRACE_T1 = 19.17, 22.77
    PURP_T0, PURP_T1 = 24.08, 25.58
    PURP_LAB_T = 25.7
    CLOSE_T = 31.22

    def diagram(t):
        im = BASE.copy()
        dr = ImageDraw.Draw(im, "RGBA")
        # The map first: axis labels + the footer naming the
        # diagram are on screen for the whole diagram phase.
        dr.text((782, 612), "x →", font=F(FR, 22), fill=MUT)
        dr.text((268, 84), "y ↑", font=F(FR, 22), fill=MUT)
        dr.text((60, 660), "The chromaticity diagram: every color humans can see",
                font=F(FB, 24), fill=FG)
        u = min(1, max(0, (t - TRACE_T0) / (TRACE_T1 - TRACE_T0)))
        if u > 0:
            n = len(LOCUS)
            m = max(2, int(n * u))
            pts = [P(x, y) for x, y in LOCUS[:m]]
            if len(pts) > 1:
                dr.line(pts, fill=(255, 255, 255), width=7, joint="curve")
            wl = WL[min(m - 1, n - 1)]
            dr.text((760, 170), f"{wl} nm", font=F(FB, 52), fill=ACC_TXT)
            dr.text((760, 240), "The spectral locus", font=F(FB, 30), fill=FG)
            dr.text((760, 282), "Pure spectral light,", font=F(FR, 28), fill=FG)
            dr.text((760, 318), "one wavelength at a time", font=F(FR, 28), fill=FG)
        u2 = min(1, max(0, (t - PURP_T0) / (PURP_T1 - PURP_T0)))
        if u2 > 0:
            a = P(*LOCUS[-1])
            b = P(*LOCUS[0])
            e = (a[0] + (b[0] - a[0]) * u2, a[1] + (b[1] - a[1]) * u2)
            dr.line([a, e], fill=(200, 120, 255), width=7)
        if t > PURP_LAB_T:
            dr.text((760, 380), "The line of purples",
                    font=F(FB, 28), fill=(200, 120, 255))
        if t > CLOSE_T:
            dr.text((760, 450), "Every gamut lives inside —",
                    font=F(FB, 27), fill=FG)
            dr.text((760, 486), "none fills it", font=F(FB, 27), fill=FG)
        return im

    def draw(t):
        if t < XF1[0]:
            im = lab.at(t)
        elif t < XF1[1]:
            im = Image.blend(lab.at(t), plot.at(t - XF1[0]),
                             ease((t - XF1[0]) / 0.8))
        elif t < XF2[0]:
            im = plot.at(t - XF1[0])
        elif t < XF2[1]:
            im = Image.blend(plot.at(t - XF1[0]), diagram(t),
                             ease((t - XF2[0]) / 0.8))
        else:
            im = diagram(t)
        return _hdr2(im, "The Chromaticity Diagram", t)
    return draw

def render_beat3():
    _stream2(_draw_beat3(), _seg_dur(3) + 0.5,
             os.path.join(CLIPS, "beat3.mp4"))

# ---- Beat 6: white points — a black body heats up (owner's
# direction). Diagram (Planckian locus, D50/D65) opens; on "D65
# means white like average daylight, at 6500 Kelvin" (9.70, "6500"
# at 13.50) the scene crossfades to a dark metal slug heating from
# near-dark to a 6500 K daylight-white glow, the temperature
# readout counting with it; on "D50 is warmer, at 5000 Kelvin"
# (16.59, "5000" at 18.35) the slug eases down to a 5000 K warm
# glow; on "Those numbers are colour temperatures: the colour of
# a black body heated until it glows" (20.52-25.28) the diagram
# returns and a point travels the Planckian curve 1800 -> 10000 K
# with the glow disc + readout, then settles at D65 for the
# closing passage; "Wrong white -> wrong colors" lands on its
# narration (34.74). Glow colours are real Planckian colours
# (BB table + xy2rgb); the diagram point rides the episode's own
# PL polyline. ----
_PL_T = [1800, 2500, 3200, 5000, 6500, 8000, 10000]

def _pl_xy(T):
    T = max(_PL_T[0], min(_PL_T[-1], T))
    for i in range(len(_PL_T) - 1):
        if _PL_T[i] <= T <= _PL_T[i + 1]:
            u = (math.log(T) - math.log(_PL_T[i])) / \
                (math.log(_PL_T[i + 1]) - math.log(_PL_T[i]))
            a, b = PL[i], PL[i + 1]
            return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
    return PL[-1]

_GLOW = {}
_GLOW_GRID = None

def _glow_sprite(T):
    """Radial glow sprite (RGB uint8, alpha float) for a black body
    at T, cached in 50 K buckets."""
    global _GLOW_GRID
    key = int(round(T / 50.0))
    if key in _GLOW:
        return _GLOW[key]
    if _GLOW_GRID is None:
        yy, xx = np.mgrid[0:460, 0:760]
        _GLOW_GRID = ((xx - 380) / 380.0) ** 2 + ((yy - 230) / 230.0) ** 2
    a = np.clip(1.0 - _GLOW_GRID, 0, 1) ** 1.8
    col = np.array(_bb_rgb(T), dtype=np.float32) / 255.0
    spr = (a[..., None] * col[None, None, :] * 255).astype(np.uint8)
    _GLOW[key] = (spr, a.astype(np.float32))
    return _GLOW[key]

def _slug_T(t):
    """Slug temperature over the slug scene (segment seconds):
    heats 900 -> 6500 K arriving on the spoken "6500" (13.50),
    holds through the D65 sentence, eases 6500 -> 5000 K arriving
    on the spoken "5000" (18.35), holds to the scene end (21.3)."""
    if t < 13.5:
        u = ease(min(1, max(0, (t - 10.5) / 3.0)))
        return math.exp(math.log(900) +
                        (math.log(6500) - math.log(900)) * u)
    if t < 16.59:
        return 6500.0
    if t < 18.35:
        u = ease((t - 16.59) / 1.76)
        return math.exp(math.log(6500) +
                        (math.log(5000) - math.log(6500)) * u)
    return 5000.0

def _slug(t):
    T = _slug_T(t)
    col = _bb_rgb(T)
    heat = min(1, max(0, (T - 800) / 5700))       # brightness ramp
    mix = min(1, max(0, (T - 800) / 1500))        # metal -> glow colour
    im = Image.new("RGB", (W, H), (12, 12, 16))
    spr, alp = _glow_sprite(T)
    arr = np.asarray(im).astype(np.float32)
    arr[180:640, 260:1020] += spr.astype(np.float32) * \
        alp[..., None] * (0.05 + 0.95 * heat * heat)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(im)
    # stand + grate
    dr.rectangle([430, 470, 850, 486], fill=(52, 52, 60))
    for gx in range(450, 850, 50):
        dr.line([gx, 486, gx, 540], fill=(52, 52, 60), width=6)
    dr.rectangle([470, 540, 810, 552], fill=(40, 40, 46))
    # the slug: cold metal grey warming into the black-body colour
    body = _lerp3((58, 58, 64),
                  tuple(int(c * (0.35 + 0.65 * heat)) for c in col), mix)
    core = _lerp3((74, 74, 82),
                  tuple(int(min(255, c * (0.55 + 0.65 * heat)))
                        for c in col), mix)
    dr.rounded_rectangle([440, 378, 840, 470], 20, fill=body)
    dr.rounded_rectangle([470, 392, 810, 440], 14, fill=core)
    # temperature readout (white) + what the temperature means
    if abs(T - 6500) < 80:
        lab, lc = "D65 · daylight", FG
    elif abs(T - 5000) < 80:
        lab, lc = "D50 · warmer", FG
    else:
        lab, lc = "Black body", MUT
    txt = f"{int(round(T / 10.0) * 10)} K"
    f = F(FB, 58)
    dr.text((1200 - dr.textlength(txt, font=f), 110), txt,
            font=f, fill=ACC_TXT)
    f2 = F(FR, 27)
    dr.text((1200 - dr.textlength(lab, font=f2), 190), lab,
            font=f2, fill=lc)
    dr.text((60, 660), "Colour temperature — the colour of a heated black body",
            font=F(FR, 24), fill=MUT)
    return im

def _wp_diagram(t):
    """The beat's Planckian diagram (b5's layout, oscillation
    removed): phase A settles at D65; phase C travels the curve
    and settles back."""
    im = BASE.copy()
    dr = ImageDraw.Draw(im, "RGBA")
    draw_tri(dr, SRGB, (255, 255, 255), 4)
    pp = [P(x, y) for x, y in PL]
    frac = min(1, max(0, (t - 0.5) / 2.5))
    if frac >= 1:
        dr.line(pp, fill=(255, 255, 255), width=4, joint="curve")
    else:
        _pline_frac(dr, pp + [pp[0]], (255, 255, 255), 4, frac)
    settled = t < 10.5 or t > 26.85
    if settled:
        a = 1.0 if t < 10.5 else min(1, (t - 26.85) / 0.8)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for (pt, lab, c, dy) in [(D65, "D65", (255, 255, 255), 4),
                                 (D50, "D50", (255, 180, 80), -28)]:
            qx, qy = P(*pt)
            od.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=c + (255,))
            od.text((qx + 14, qy + dy), lab, font=F(FB, 24),
                    fill=c + (255,))
        od.text((760, 240), "D50 · 5000 K · warm", font=F(FR, 27),
                fill=(255, 180, 80, 255))
        od.text((760, 285), "D65 · 6500 K · daylight", font=F(FR, 27),
                fill=FG + (255,))
        od.text((760, 360), "White is a definition —", font=F(FR, 27),
                fill=MUT + (255,))
        od.text((760, 398), "the color of a heated black body",
                font=F(FR, 27), fill=MUT + (255,))
        if a < 1:
            ov.putalpha(ov.getchannel("A").point(lambda v: int(v * a)))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        dr = ImageDraw.Draw(im, "RGBA")
    if t < 10.5:
        # the chosen white point resting at D65 ("white is a
        # chosen point", 6.09)
        px, py = P(*D65)
        dr.ellipse([px - 16, py - 16, px + 16, py + 16],
                   fill=(255, 240, 200), outline=(0, 0, 0), width=4)
    if 21.3 <= t <= 27.65:
        if t < 25.3:
            u = ease(min(1, (t - 21.3) / 4.0))
            T = math.exp(math.log(1800) +
                         (math.log(10000) - math.log(1800)) * u)
            pos = _pl_xy(T)
            col = _bb_rgb(T)
            px, py = P(*pos)
            dr.ellipse([px - 13, py - 13, px + 13, py + 13],
                       fill=col, outline=(255, 255, 255), width=3)
            dr.ellipse([766, 276, 834, 344], fill=col,
                       outline=(200, 200, 205), width=2)
            dr.text((760, 170), f"{int(round(T / 10.0) * 10)} K",
                    font=F(FB, 52), fill=ACC_TXT)
            dr.text((760, 240), "A black body, heated",
                    font=F(FR, 27), fill=MUT)
        else:
            u = ease(min(1, (t - 25.3) / 1.55))
            a_xy = _pl_xy(10000)
            pos = (a_xy[0] + (D65[0] - a_xy[0]) * u,
                   a_xy[1] + (D65[1] - a_xy[1]) * u)
            px, py = P(*pos)
            dr.ellipse([px - 13, py - 13, px + 13, py + 13],
                       fill=(255, 240, 200), outline=(0, 0, 0), width=3)
    if t >= 34.74:
        dr.text((782, 470), "Wrong white → wrong colors",
                font=F(FB, 28), fill=(255, 90, 80))
    return im

def _draw_beat6():
    XF1 = (9.7, 10.5)
    XF2 = (20.5, 21.3)

    def draw(t):
        if t < XF1[0]:
            im = _wp_diagram(t)
        elif t < XF1[1]:
            im = Image.blend(_wp_diagram(t), _slug(t),
                             ease((t - XF1[0]) / 0.8))
        elif t < XF2[0]:
            im = _slug(t)
        elif t < XF2[1]:
            im = Image.blend(_slug(t), _wp_diagram(t),
                             ease((t - XF2[0]) / 0.8))
        else:
            im = _wp_diagram(t)
        return _hdr2(im, "White Points", t)
    return draw

def render_beat6():
    _stream2(_draw_beat6(), _seg_dur(6) + 0.5,
             os.path.join(CLIPS, "beat6.mp4"))

# ---- Beat 7: transfer function — light -> electricity -> bytes
# (owner's direction). The three-curve panels open the beat
# (frames stagger in; the OETF curve traces on "How light becomes
# a signal", 3.35); on "In the camera, the OETF" (6.93) the scene
# crossfades to a programmatic sensor: photons rain into six
# pixel wells, electrons accumulate as charge (fill + dots), a
# readout sweep converts each well's charge to its byte value
# (decimal + binary) on "turns scene light into a picture signal"
# (13.00-14.80), and an ADC staircase quantizes the brightest
# well's charge into its code. On "the EOTF" (17.52) the panels
# return: the EOTF curve traces on "turning the signal back into
# light" (20.22-21.70), the OOTF curve on "you get the OOTF"
# (24.91) through "displayed light" (28.85), and the footer lands
# on "usually non-linear" (29.26). ----
_PROF = [0.95, 0.70, 0.45, 0.80, 0.30, 0.55]
_VALS = [int(round(p * 255)) for p in _PROF]

def _sensor_setup():
    """Deterministic photon stream: per well, photons spawn over
    local 0.8-4.8 s and land 0.5 s later; landing order sets each
    photon's electron slot and landing height."""
    rng = np.random.default_rng(5)
    wells = []
    for i, p in enumerate(_PROF):
        n = int(round(126 * p))
        land = np.sort(rng.uniform(1.3, 5.3, n))
        spawn = land - 0.5
        xoff = rng.uniform(-30, 30, n)
        wells.append((spawn, land, xoff))
    return wells

_SENSOR_WELLS = _sensor_setup()

def _sensor(lt):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((70, 58), "In the camera — the OETF", font=F(FB, 27), fill=FG)
    dr.text((70, 120), "Scene light", font=F(FR, 22), fill=MUT)
    dr.text((120, 424), "sensor", font=F(FR, 22), fill=MUT)
    dr.line([196, 435, 282, 435], fill=MUT, width=3)
    dr.polygon([(282, 435), (268, 428), (268, 442)], fill=MUT)
    x0s = [300 + i * 110 for i in range(6)]
    cxs = [x + 46 for x in x0s]
    # charge fills + electrons landed so far
    for i, (spawn, land, xoff) in enumerate(_SENSOR_WELLS):
        x = x0s[i]
        cnt = int(np.sum(land <= lt))
        if cnt > 0:
            h = 196 * cnt / 126.0
            dr.rectangle([x + 4, 540 - h, x + 88, 540],
                         fill=(32, 64, 110))
            for j in range(cnt):
                gx = x + 10 + (j % 7) * 10.5
                gy = 528 - (j // 7) * 10.5
                dr.ellipse([gx - 3, gy - 3, gx + 3, gy + 3],
                           fill=(140, 210, 255))
    # photons in flight
    for i, (spawn, land, xoff) in enumerate(_SENSOR_WELLS):
        x = x0s[i]
        fly = (spawn <= lt) & (lt < land)
        for j in np.where(fly)[0]:
            u = (lt - spawn[j]) / 0.5
            y_land = 540 - 196 * ((j + 1) / 126.0) - 8
            px = x + 46 + xoff[j]
            py = 100 + (y_land - 100) * u
            dr.ellipse([px - 3, py - 3, px + 3, py + 3],
                       fill=(255, 220, 120))
            dr.line([px, py - 14, px, py - 5], fill=(255, 220, 120),
                    width=2)
    # well walls + slab
    for x in x0s:
        dr.line([x, 334, x, 540], fill=(150, 150, 160), width=4)
        dr.line([x + 92, 334, x + 92, 540], fill=(150, 150, 160),
                width=4)
        dr.line([x, 540, x + 92, 540], fill=(150, 150, 160), width=4)
    dr.rectangle([280, 540, 962, 568], fill=(38, 38, 46),
                 outline=(90, 90, 100), width=2)
    # readout sweep + byte values ("turns scene light into a
    # picture signal", local 5.3-7.1)
    if lt >= 5.3:
        sx = cxs[0] + (cxs[-1] - cxs[0]) * min(1, (lt - 5.3) / 1.8)
        if lt < 7.8:  # the sweep line fades out once readout is done
            sa = 150 if lt < 7.1 else int(150 * (7.8 - lt) / 0.7)
            dr.line([sx, 320, sx, 556], fill=(255, 255, 255, sa),
                    width=3)
        for i, cx in enumerate(cxs):
            if sx >= cx:
                v = _VALS[i]
                s1 = str(v)
                f1 = F(FB, 30)
                dr.text((cx - dr.textlength(s1, font=f1) / 2, 592),
                        s1, font=f1, fill=FG)
                s2 = format(v, "08b")
                f2 = F(FR, 21)
                dr.text((cx - dr.textlength(s2, font=f2) / 2, 632),
                        s2, font=f2, fill=MUT)
    # ADC staircase (local 6.7-7.9) + the brightest well's code
    if lt >= 6.7:
        ox, oy, sw, sh, steps = 1010, 540, 220, 240, 8
        dr.line([ox, oy, ox, oy - sh - 16], fill=(120, 120, 130),
                width=3)
        dr.line([ox, oy, ox + sw + 16, oy], fill=(120, 120, 130),
                width=3)
        dr.text((ox, 230), "Picture signal", font=F(FB, 24), fill=FG)
        dr.text((ox, 262), "Charge → code", font=F(FR, 19), fill=MUT)
        pts = []
        for k in range(steps):
            pts.append((ox + k * sw / steps, oy - k * sh / steps))
            pts.append((ox + (k + 1) * sw / steps, oy - k * sh / steps))
            pts.append((ox + (k + 1) * sw / steps,
                        oy - (k + 1) * sh / steps))
        _pline_frac(dr, pts, (255, 210, 60), 4,
                    min(1, (lt - 6.7) / 1.2))
        if lt >= 7.9:
            dx = ox + 0.95 * sw
            dy = oy - sh
            for xx in range(int(ox) + 6, int(dx), 14):
                dr.line([xx, dy, xx + 7, dy], fill=(255, 210, 60),
                        width=2)
            for yy in range(int(dy) + 10, oy, 14):
                dr.line([dx, yy, dx, yy + 7], fill=(255, 210, 60),
                        width=2)
            dr.ellipse([dx - 8, dy - 8, dx + 8, dy + 8],
                       fill=(255, 210, 60), outline=(0, 0, 0), width=2)
    return im

def _panels7(t, oetf, eotf, ootf, footer_a):
    """The beat's three transfer-curve panels (b6's layout) with
    per-curve trace fractions and a footer fade."""
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    panels = [("OETF", 0.45, "Camera: scene light → signal", oetf),
              ("EOTF", 2.2, "Display: signal → light", eotf),
              ("OOTF", 1.15, "Scene light → displayed light", ootf)]
    for k, (lab, g, note, frac) in enumerate(panels):
        x0 = 45 + k * 415
        y0 = 170
        cw, ch = 370, 380
        a = 1.0 if t >= 6.93 else min(1, max(0, (t - 0.3 - 0.25 * k) / 0.8))
        if a <= 0:
            continue
        per = [(x0, y0), (x0 + cw, y0), (x0 + cw, y0 + ch),
               (x0, y0 + ch), (x0, y0)]
        _pline_frac(dr, per, (130, 130, 140), 3, a)
        od.text((x0, y0 - 58), lab, font=F(FB, 36),
                fill=ACC_TXT + (int(255 * a),))
        od.text((x0, y0 + ch + 18), note, font=F(FR, 21),
                fill=MUT + (int(255 * a),))
        if frac > 0:
            pts = []
            n = max(2, int(cw * frac))
            for i in range(n + 1):
                tt = i / cw
                pts.append((x0 + i, y0 + ch - (tt ** g) * ch))
            if len(pts) > 1:
                dr.line(pts, fill=(255, 128, 0), width=7, joint="curve")
            ex, ey = pts[-1]
            dr.ellipse([ex - 11, ey - 11, ex + 11, ey + 11],
                       fill=(255, 210, 60))
    if footer_a > 0:
        od.text((45, 650), "OOTF = OETF + EOTF — usually non-linear",
                font=F(FB, 28), fill=FG + (int(255 * footer_a),))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    return im

def _draw_beat7():
    XF1 = (6.93, 7.73)
    XF2 = (16.7, 17.5)

    def panels(t):
        if t < 6.93:
            return _panels7(t, min(1, max(0, (t - 3.35) / 3.55)),
                            0, 0, 0.0)
        return _panels7(t, 1, min(1, max(0, (t - 19.3) / 2.4)),
                        min(1, max(0, (t - 25.3) / 3.6)),
                        min(1, max(0, (t - 29.26) / 0.7)))

    def draw(t):
        if t < XF1[0]:
            im = panels(t)
        elif t < XF1[1]:
            im = Image.blend(panels(t), _sensor(t - XF1[0]),
                             ease((t - XF1[0]) / 0.8))
        elif t < XF2[0]:
            im = _sensor(t - XF1[0])
        elif t < XF2[1]:
            im = Image.blend(_sensor(t - XF1[0]), panels(t),
                             ease((t - XF2[0]) / 0.8))
        else:
            im = panels(t)
        return _hdr2(im, "Transfer Function", t)
    return draw

def render_beat7():
    _stream2(_draw_beat7(), _seg_dur(7) + 0.5,
             os.path.join(CLIPS, "beat7.mp4"))

render_beat3()
render_beat6()
render_beat7()
