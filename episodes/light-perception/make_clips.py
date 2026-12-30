#!/usr/bin/env python3
"""Animated programmatic clips for Episode 34 — Light and Perception.
Visual standard: the diagram itself animates (pulses travel, curves trace,
markers move, values update); no Ken Burns. PIL frames 1280x720, 30 fps,
10 s per beat. Headers are added by build.py, not baked here.

Dec 17, 2026 cinematic rework (owner-approved proof, following the
Dec 14, 2026 Ep20-23 / Ep28-29 wirings): beat 3 (cones) is now carried
by a generated cinematic plate, clips/plate-landscape.mp4 (10 s,
1280x720, 24 fps — one continuous landscape starting as monochrome
moonlight and blooming into full saturated color as dawn rises),
read through a PlateReader (ffmpeg rawvideo pipe — PIL + numpy +
stdlib only, so the Mac build runs this unchanged); programmatic
overlays carry the information on top. The drawn cone version is
kept below as _b3_diagram (unused). All other beats unchanged."""
import os, subprocess, math, json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE=os.path.dirname(os.path.abspath(__file__))
CLIPS=os.path.join(HERE,"clips"); FRAMES=os.path.join(HERE,"frames_anim")
os.makedirs(CLIPS,exist_ok=True); os.makedirs(FRAMES,exist_ok=True)
W,H=1280,720; BG=(16,16,20); FG=(240,240,235); MUT=(175,175,170); ACC=(255,128,0); ACC_TXT=(255,255,255)
RED=(255,70,60); GRN=(80,255,120); BLU=(90,140,255); CYAN=(90,200,255); GOLD=(255,210,60)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
FPS=30; N=300
ONLY={int(a) for a in sys.argv[1:] if a.isdigit()}
def render(idx,fn,nframes=N):
    if ONLY and idx not in ONLY:
        print("skip beat",idx); return
    fd=os.path.join(FRAMES,f"beat{idx}"); os.makedirs(fd,exist_ok=True)
    for k in range(nframes):
        fn(k/FPS).save(os.path.join(fd,f"{k:03d}.png"))
    out=os.path.join(CLIPS,f"beat{idx}.mp4")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",os.path.join(fd,"%03d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-r","30",out],check=True)
    print("clip",out)
def base(): return Image.new("RGB",(W,H),BG)
def wl_rgb(wl):
    # approximate wavelength->rgb 380-700
    if wl<440: r,g,b=(440-wl)/60,0,1
    elif wl<490: r,g,b=0,(wl-440)/50,1
    elif wl<510: r,g,b=0,1,(510-wl)/20
    elif wl<580: r,g,b=(wl-510)/70,1,0
    elif wl<645: r,g,b=1,(645-wl)/65,0
    else: r,g,b=1,0,0
    return tuple(int(255*max(0,min(1,c))) for c in (r,g,b))
# ------------------------------------------------------------------
# Generated cinematic plate (Dec 17, 2026 rework): a 10 s, 24 fps
# generated clip in clips/ (plate-landscape.mp4 — monochrome
# moonlight blooming into full saturated color at dawn). Frames are
# pulled from ffmpeg over a rawvideo pipe — PIL + numpy + stdlib
# only, so the Mac build runs this unchanged. (PlateReader mirrors
# Ep20's, tail cache included.)
class PlateReader:
    """Sequential frame source for one plate clip.

    The render loop asks for frames in increasing source-time order,
    so frames are streamed from an ffmpeg rawvideo pipe and only ever
    read forward. From `tail_from` seconds on, every frame read is
    also cached in memory: a plate tail looped with crossfades jumps
    back inside that window, and the cache serves those jumps (a pipe
    cannot rewind). Asking for a time before the stream head, outside
    the cache, restarts the pipe.
    """

    def __init__(self, path, tail_from=None):
        self.path = path
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=avg_frame_rate,width,height",
             "-show_entries", "format=duration", "-of", "json", path],
            capture_output=True, text=True)
        info = json.loads(out.stdout)
        st = info["streams"][0]
        self.w, self.h = int(st["width"]), int(st["height"])
        try:
            num, den = st["avg_frame_rate"].split("/")
            self.fps = float(num) / float(den)
        except Exception:
            self.fps = 24.0
        if not (1.0 < self.fps < 120.0):
            self.fps = 24.0
        self.n = max(1, int(round(float(info["format"]["duration"])
                                  * self.fps)))
        self.tail_idx = None if tail_from is None \
            else int(round(tail_from * self.fps))
        self.cache = {}
        self.proc = None
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _start(self):
        if self.proc is not None:
            try:
                self.proc.kill()
            except Exception:
                pass
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-i", self.path, "-f", "rawvideo",
             "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.next_idx = 0
        self.cur_idx = -1
        self.cur_img = None

    def _read_next(self):
        raw = self.proc.stdout.read(self.w * self.h * 3)
        if len(raw) < self.w * self.h * 3:
            return None
        img = Image.frombytes("RGB", (self.w, self.h), raw)
        idx = self.next_idx
        self.next_idx += 1
        self.cur_idx, self.cur_img = idx, img
        if self.tail_idx is not None and idx >= self.tail_idx:
            self.cache[idx] = img
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx in self.cache:
            return self.cache[idx]
        if idx == self.cur_idx:
            return self.cur_img
        if self.proc is None or idx < self.next_idx:
            self._start()
        while self.next_idx <= idx:
            if self._read_next() is None:
                break
        return self.cur_img


_PLATES = {}


def _plate(name, tail_from=None):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name), tail_from)
    return _PLATES[name]


def _bottom_band():
    """Soft black gradient band across the lower frame: transparent
    above y=515, ramping to alpha 150 by y=575, holding to y=685,
    feathering out by y=718. Keeps the overlay text legible over the
    bright plate (the dawn sky and its reflection fill the lower
    frame in the plate's second half). Mirrors Ep20's band, extended
    downward: this plate's tail is bright daylight water right to
    the frame's bottom edge, and the stack's last row sits at
    y=664."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 515:
            a = 0.0
        elif y < 575:
            a = (y - 515) / 60.0
        elif y <= 685:
            a = 1.0
        elif y < 718:
            a = 1.0 - (y - 685) / 33.0
        else:
            a = 0.0
        prof[y] = a * 150.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")


BAND = _bottom_band()

_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def _text_a(im, xy, text, font, fill, alpha=1.0):
    """Centred text with an alpha fade, alpha-composited onto the
    RGBA frame (mirrors Ep20's text_a, anchor="mm" only)."""
    if alpha <= 0:
        return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font,
                             fill=fill + (255,))
    if alpha < 0.999:
        tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    im.alpha_composite(tmp, (int(x - w / 2), int(y - h / 2)))


def _paste_alpha(im, layer, alpha):
    if alpha <= 0.01:
        return
    if alpha < 0.999:
        layer = layer.copy()
        layer.putalpha(layer.split()[3].point(lambda v: int(v * alpha)))
    im.alpha_composite(layer, (0, 0))


def _fade(t, start, dur=0.6):
    return ease((t - start) / dur) if t >= start else 0.0
# Header-pill gate (M1 fix, Dec 27, 2026 sweep): build_umbrella
# overlays the topic header pill for the first ~2.9 s of every beat;
# a beat-start headline drawn from t=0 ghosts through the pill and
# its orange rule strikes through the glyphs. Beat-start headlines
# hold invisible (fill mixed to BG) until the pill clears.
HDR_CLEAR=3.0
def hdr_gate(t):
    if t<HDR_CLEAR-0.5: return 0.0
    if t>=HDR_CLEAR: return 1.0
    return ease((t-(HDR_CLEAR-0.5))/0.5)
# ---- Beat 1: visual system flow ----
# Dec 26, 2026 rework (owner): the original drove the pulse with
# u=(t%3.4)/3.4, so the ball crossed all five stages every 3.4 s and
# the detect/transduce/interpret highlight cycled with it — the same
# journey repeated ~8 times over the beat while the narration walks
# the stages once. The clip is now rendered at the FULL beat length
# (the build loops 10 s clips up to the narration length; a
# full-length clip passes through unlooped) and the pulse makes ONE
# journey, dwelling at each stage while its sentence plays. Anchors
# are the real phrase boundaries measured from the narration
# (silence detection on audio-umbrella/beat1.mp3; raw times / 0.92 =
# the atempo'd beat timeline the build and captions use): S1 "starts
# as light ... picture of the world" 0-8.0 · S2 "two halves"
# 8.6-9.6 · S3 optical half 10.1-14.8 ("gathers light and focuses"
# from 13.1) · S4 neural half from 15.6 ("detects" 19.5, "converts"
# 20.9, "interprets" 22.8, "mental model" 24.2). A stage, once
# reached, stays lit; the progress underlines and the phase chain
# advance with the pulse and never reset.
def _b1_dur():
    try:
        o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",os.path.join(HERE,"audio-umbrella","beat1.mp3")],capture_output=True,text=True)
        return float(json.loads(o.stdout)["format"]["duration"])/0.92
    except Exception:
        return 27.26
B1_DUR=_b1_dur(); B1_FRAMES=int(B1_DUR*FPS)+3
def _mixc(c1,c2,u):
    u=min(1,max(0,u)); return tuple(int(c1[i]+(c2[i]-c1[i])*u) for i in range(3))
def _lvl(t,pts):
    if t<=pts[0][0]: return pts[0][1]
    for (t0,v0),(t1,v1) in zip(pts,pts[1:]):
        if t<=t1: return v0+(v1-v0)*(t-t0)/(t1-t0)
    return pts[-1][1]
B1_PATH=[(0.0,175),(10.14,175),(12.11,405),(16.99,405),(19.47,645),(20.30,645),(21.60,875),(22.76,875),(23.90,1095),(B1_DUR,1095)]
def _b1_x(t):
    if t<=B1_PATH[0][0]: return B1_PATH[0][1]
    for (t0,x0),(t1,x1) in zip(B1_PATH,B1_PATH[1:]):
        if t<=t1:
            return x0+(x1-x0)*ease((t-t0)/(t1-t0)) if t1>t0 else x1
    return B1_PATH[-1][1]
def b1(t):
    im=base(); dr=ImageDraw.Draw(im)
    stages=[("LIGHT",(255,230,120)),("CORNEA + LENS",(200,220,255)),("RETINA",(255,150,150)),("OPTIC NERVE",(200,255,200)),("VISUAL CORTEX",(220,180,255))]
    xs=[70,300,540,770,990]
    act=[0.0,12.11,19.47,21.60,23.90]
    # group headers: S2 names the two halves in turn (optical first,
    # then neural); the optical half leads S3, the neural half S4.
    opt=_lvl(t,[(0,0.35),(8.61,0.35),(9.10,1.0),(9.80,0.60),(10.14,1.0),(15.62,1.0),(17.0,0.45),(B1_DUR,0.45)])
    neu=_lvl(t,[(0,0.35),(9.30,0.35),(9.80,0.85),(10.14,0.40),(15.62,0.40),(16.60,1.0),(B1_DUR,1.0)])
    dr.text((70,180),"OPTICAL SYSTEM",font=F(FB,26),fill=_mixc((95,100,110),CYAN,opt)); dr.text((70,215),"Gathers + focuses light",font=F(FR,24),fill=_mixc((110,110,108),MUT,opt))
    dr.text((770,180),"NEURAL SYSTEM",font=F(FB,26),fill=_mixc((95,100,110),ACC_TXT,neu)); dr.text((770,215),"Detects \u2192 transduces \u2192 interprets",font=F(FR,24),fill=_mixc((110,110,108),MUT,neu))
    # incoming light rays at the LIGHT stage while S1/S2 play; gone
    # once the pulse takes over the story at S3
    rf=ease((t-0.4)/1.2)*(1-ease((t-9.6)/0.7))
    if rf>0.01:
        rc=_mixc(BG,(255,230,120),0.8*rf)
        for dy in (-30,0,30):
            dr.line([8,332+dy*2,64,332+dy],fill=rc,width=4)
    # stage boxes: dim until the pulse reaches them, lit for good after
    for (lab,c),x,a in zip(stages,xs,act):
        on=1.0 if t>=a else 0.0
        oc=_mixc(_mixc(BG,c,0.45),c,on)
        if on: dr.rounded_rectangle([x,270,x+210,380],14,fill=_mixc(BG,c,0.10))
        dr.rounded_rectangle([x,270,x+210,380],14,outline=oc,width=4)
        tw=dr.textlength(lab,font=F(FB,19)); dr.text((x+(210-tw)/2,315),lab,font=F(FB,19),fill=FG if on else MUT)
        if on: dr.line([x,395,x+210,395],fill=c,width=5)
    # focusing rays: light converges through the lens to a focal point
    # at the retina's edge, for "gathers light and focuses it into
    # the eye" (13.1) until the neural half takes over (15.6)
    ff=ease((t-13.11)/0.9)*(1-ease((t-15.62)/0.7))
    if ff>0.01:
        fc=_mixc(BG,(255,230,120),0.75*ff)
        for dy in (-34,0,34):
            dr.line([282,332+dy,405,332],fill=fc,width=3)
            dr.line([405,332,556,332],fill=fc,width=3)
        dr.ellipse([550,326,562,338],fill=_mixc(BG,(255,240,170),ff))
    # the pulse: one journey, dwelling at each stage for its sentence;
    # it rides the box's lower lane (cy=357) so a dwelling pulse never
    # sits on the stage label
    px=_b1_x(t)
    dr.ellipse([px-20,337,px+20,377],fill=(110,88,18))
    dr.ellipse([px-15,342,px+15,372],fill=(196,158,36))
    dr.ellipse([px-11,346,px+11,368],fill=GOLD,outline=(255,255,255),width=2)
    # the result line lands with "building a mental model" (24.2)
    dr.text((70,480),"The result: a mental model of the world",font=F(FB,32),fill=_mixc((72,72,78),FG,ease((t-24.22)/1.1)))
    phases=["detect","transduce","interpret"]
    ptimes=[19.47,20.94,23.90]
    cur=-1
    for i,pt in enumerate(ptimes):
        if t>=pt: cur=i
    # phase row positions are MEASURED, not fixed offsets: with the
    # old fixed +170 the arrow after TRANSDUCE landed on the word's
    # last letters, and the arrow shaft crossing the C made it read
    # as a G ("TRANSDUGE", owner flag Dec 27, 2026). Each arrow now
    # sits in the clear gap after its word, so every C reads clean.
    pf=F(FB,30); gap=42; aw=dr.textlength("\u2192",font=pf)
    prow=[]; px=70
    for p in phases:
        w=dr.textlength(p.upper(),font=pf); prow.append((px,w)); px+=w+gap+aw+gap
    for i,(p,(x,w)) in enumerate(zip(phases,prow)):
        col=(215,215,208) if i<cur else (ACC_TXT if i==cur else MUT)
        dr.text((x,545),p.upper(),font=pf,fill=col)
        if i<2: dr.text((x+w+gap,545),"\u2192",font=pf,fill=MUT)
    return im
render(1,b1,B1_FRAMES)
# ---- Beats 2-3: shared eye scene (cross-section) ----
def mix(c1,c2,u):
    u=min(1,max(0,u)); return tuple(int(c1[i]+(c2[i]-c1[i])*u) for i in range(3))
def add_glow(im,draw_fn,blur=12):
    # soft light pass: draw bright shapes on black, blur, screen-blend
    ov=Image.new("RGB",(W,H),(0,0,0)); d=ImageDraw.Draw(ov); draw_fn(d)
    ov=ov.resize((W//2,H//2)).filter(ImageFilter.GaussianBlur(blur)).resize((W,H))
    return ImageChops.screen(im,ov)
EYE_C=(620,238); EYE_R=172; PUPIL=(486,238); LENS=(528,238); SPOT=(770,238)
def draw_eye(dr,wall,iris_col,lens_col,retina_col):
    x,y=EYE_C; r=EYE_R
    dr.ellipse([x-r,y-r,x+r,y+r],fill=wall,outline=(130,138,155),width=3)
    # optic nerve stub exiting the back
    dr.rectangle([x+r-8,y-13,x+r+62,y+13],fill=wall,outline=(130,138,155),width=2)
    # retina: arc lining the back of the eye
    m=20; dr.arc([x-r+m,y-r+m,x+r-m,y+r-m],-68,68,fill=retina_col,width=17)
    # lens
    dr.ellipse([LENS[0]-24,LENS[1]-62,LENS[0]+24,LENS[1]+62],fill=lens_col,outline=(215,224,238),width=2)
    # iris + pupil
    dr.ellipse([PUPIL[0]-21,PUPIL[1]-60,PUPIL[0]+21,PUPIL[1]+60],fill=iris_col)
    dr.ellipse([PUPIL[0]-9,PUPIL[1]-30,PUPIL[0]+9,PUPIL[1]+30],fill=(5,5,8))
    # cornea: bulging arc at the front
    dr.arc([x-r-38,y-96,x-r+74,y+96],122,238,fill=(175,198,228),width=4)
def beam_poly():
    # tapered band: source -> pupil -> lens (waist) -> focal spot on retina
    return [(108,194),(486,212),(528,236),(770,233),(770,243),(528,240),(486,264),(108,282)]
def cell_wave(t,i,start0,step,rise):
    a=ease((t-(start0+i*step))/rise)
    return a*(0.90+0.10*math.sin(t*1.8+i*0.7)) if a>0 else 0.0
# ---- Beat 2: rods / night ----
def b2(t):
    im=Image.new("RGB",(W,H),(9,13,28)); dr=ImageDraw.Draw(im)
    draw_eye(dr,(26,34,54),(96,116,148),(118,138,172),(96,118,158))
    # moon (crescent) at the beam's source
    dr.ellipse([34,208,94,268],fill=(208,220,240))
    dr.ellipse([52,196,112,256],fill=(9,13,28))
    beam_a=ease(min(1,t/1.6))*0.9; bcol=(165,198,238)
    def beam(d):
        d.polygon(beam_poly(),fill=tuple(int(c*beam_a) for c in bcol))
        d.ellipse([SPOT[0]-15,SPOT[1]-15,SPOT[0]+15,SPOT[1]+15],fill=tuple(int(c*beam_a) for c in bcol))
        d.ellipse([30,204,98,272],fill=tuple(int(c*0.35*beam_a) for c in bcol))
    im=add_glow(im,beam,blur=10); dr=ImageDraw.Draw(im)
    # crisp inner cone: lens -> focal spot on the retina
    cc=mix((9,13,28),bcol,0.45*beam_a)
    dr.line([LENS[0],LENS[1]-34,SPOT[0],SPOT[1]],fill=cc,width=3)
    dr.line([LENS[0],LENS[1]+34,SPOT[0],SPOT[1]],fill=cc,width=3)
    dr.ellipse([SPOT[0]-7,SPOT[1]-7,SPOT[0]+7,SPOT[1]+7],fill=mix((9,13,28),bcol,0.85*beam_a))
    # magnified retina strip: tall slender rods lighting up in a wave
    ybase=656; dr.line([110,ybase,1170,ybase],fill=(90,100,120),width=3)
    acts=[]
    for i in range(26):
        x=140+i*40; a=cell_wave(t,i,0.9,0.14,0.8); acts.append((x,a))
        fill=mix((46,54,72),(186,216,248),a)
        dr.rounded_rectangle([x-9,ybase-104,x+9,ybase],7,fill=fill,outline=(95,105,125),width=1)
        dr.line([x-9,ybase-70,x+9,ybase-70],fill=(95,105,125),width=1)
    def flares(d):
        for x,a in acts:
            if a>0.02: d.ellipse([x-17,ybase-118,x+17,ybase-84],fill=tuple(int(c*0.75*a) for c in (150,190,235)))
    im=add_glow(im,flares,blur=12); dr=ImageDraw.Draw(im)
    dr.text((110,458),"RETINA \u2014 MAGNIFIED",font=F(FR,20),fill=(150,160,180))
    tw=dr.textlength("RODS",font=F(FB,34)); dr.text((1170-tw,448),"RODS",font=F(FB,34),fill=(190,214,245))
    dr.text((110,676),"Brightness + motion \u2014 no color",font=F(FR,20),fill=(140,170,205))
    return im
render(2,b2)
# ---- Beat 3: cones / daylight — cinematic plate (Dec 17, 2026 rework) ----
# The rods-to-cones plate carries the beat: one continuous landscape
# that starts as monochrome moonlight (the rods' world of beat 2) and
# blooms into full saturated color as dawn rises (the cones taking
# over). Source-time map over the 10 s clip: the monochrome head is
# slowed and held under the opening (source 0-1.5 s over clip
# 0-3 s), the bloom plays through as the photopic narration lands
# (source 1.5-8.5 s over clip 3-8 s), and the saturated tail slows
# to a near-hold for the trichromacy close (source 8.5-9.9 s over
# clip 8-10 s). The map is monotonic, so the PlateReader only ever
# reads forward; the build's loop crossfades cover the clip joins.
# Programmatic overlays carry the information over a soft lower
# band, timed to the narration's cues within the clip: the scotopic
# label rides the monochrome head and crossfades to the photopic
# label as the bloom starts; the cone-type and trichromacy lines
# land in the beat's second half. The drawn version is kept below
# as _b3_diagram (unused).
def _plate_src(t):
    if t < 3.0:
        return t * 0.5
    if t < 8.0:
        return 1.5 + (t - 3.0) * 1.4
    return 8.5 + (t - 8.0) * 0.7

def b3(t):
    fr = _plate("plate-landscape.mp4").frame(_plate_src(t))
    if (fr.width, fr.height) != (W, H):
        fr = fr.resize((W, H), Image.BILINEAR)
    im = fr.convert("RGBA")
    _paste_alpha(im, BAND, _fade(t, 0.3, 0.7))
    # overlay stack over the band, last row at y=664; rows keep
    # their slots as lines fade, so the stack never jumps
    rows = [
        ("From Rods to Cones", _fade(t, 0.4), 30, True, FG),
        ("Scotopic vision \u2014 brightness only, no color",
         _fade(t, 0.4) * (1.0 - _fade(t, 3.0)), 22, False, MUT),
        ("Photopic vision \u2014 color and sharp detail",
         _fade(t, 3.8), 22, True, FG),
        ("Three cone types \u2014 L \u00b7 M \u00b7 S",
         _fade(t, 6.2), 22, True, FG),
        ("Trichromacy \u2014 the basis of human color",
         _fade(t, 8.4), 22, False, MUT),
    ]
    # the scotopic and photopic labels share one slot (they crossfade)
    slots = [(rows[0], 532), (rows[1], 576), (rows[2], 576),
             (rows[3], 620), (rows[4], 664)]
    for (text, alpha, size, bold, fill), y in slots:
        _text_a(im, (W / 2, y), text, F(FB if bold else FR, size),
                fill, alpha)
    return im.convert("RGB")
# ---- Beat 3: cones / daylight — drawn version (pre-plate, unused) ----
def _b3_diagram(t):
    im=Image.new("RGB",(W,H),(20,18,15)); dr=ImageDraw.Draw(im)
    draw_eye(dr,(43,38,33),(96,148,224),(214,224,238),(178,96,74))
    # sun at the beam's source, with short rays
    sc=(66,238)
    for k in range(8):
        a=k*math.pi/4+0.39
        dr.line([sc[0]+38*math.cos(a),sc[1]+38*math.sin(a),sc[0]+52*math.cos(a),sc[1]+52*math.sin(a)],fill=GOLD,width=3)
    dr.ellipse([sc[0]-30,sc[1]-30,sc[0]+30,sc[1]+30],fill=GOLD)
    beam_a=ease(min(1,t/1.1)); bcol=(255,238,205)
    def beam(d):
        d.polygon(beam_poly(),fill=tuple(int(c*0.85*beam_a) for c in bcol))
        d.ellipse([SPOT[0]-16,SPOT[1]-16,SPOT[0]+16,SPOT[1]+16],fill=tuple(int(c*beam_a) for c in bcol))
        d.ellipse([sc[0]-34,sc[1]-34,sc[0]+34,sc[1]+34],fill=tuple(int(c*0.4*beam_a) for c in GOLD))
        # spectrum hint: three colored rays converging through the lens to the spot
        for c,dy in [(RED,-30),(GRN,0),(BLU,30)]:
            d.line([(108,238+dy),(486,238+dy//2),SPOT],fill=tuple(int(v*0.8*beam_a) for v in c),width=5)
    im=add_glow(im,beam,blur=10); dr=ImageDraw.Draw(im)
    # crisp inner cone + spectrum rays: lens -> focal spot on the retina
    cc=mix((20,18,15),bcol,0.45*beam_a)
    dr.line([LENS[0],LENS[1]-34,SPOT[0],SPOT[1]],fill=cc,width=3)
    dr.line([LENS[0],LENS[1]+34,SPOT[0],SPOT[1]],fill=cc,width=3)
    dr.ellipse([SPOT[0]-7,SPOT[1]-7,SPOT[0]+7,SPOT[1]+7],fill=mix((20,18,15),bcol,0.85*beam_a))
    for c,dy in [(RED,-26),(GRN,0),(BLU,26)]:
        dr.line([(108,238+dy),(486,238+dy//2),SPOT],fill=mix((20,18,15),c,0.55*beam_a),width=2)
    # magnified retina strip: tapered cones flaring in L / M / S colors
    ybase=656; dr.line([110,ybase,1170,ybase],fill=(110,102,92),width=3)
    cols=[RED,GRN,BLU]; acts=[]
    for i in range(24):
        x=150+i*42; c=cols[i%3]; a=cell_wave(t,i,0.8,0.13,0.7); acts.append((x,c,a))
        unlit=mix((30,28,26),c,0.22); lit=mix(c,(255,255,255),0.35)
        fill=mix(unlit,lit,a)
        dr.polygon([(x-11,ybase),(x+11,ybase),(x+4,ybase-94),(x-4,ybase-94)],fill=fill,outline=mix(unlit,lit,0.6))
        dr.ellipse([x-5,ybase-98,x+5,ybase-88],fill=fill)
    def flares(d):
        for x,c,a in acts:
            if a>0.02: d.ellipse([x-18,ybase-110,x+18,ybase-76],fill=tuple(int(v*0.8*a) for v in c))
    im=add_glow(im,flares,blur=12); dr=ImageDraw.Draw(im)
    dr.text((110,458),"RETINA \u2014 MAGNIFIED",font=F(FR,20),fill=MUT)
    tw=dr.textlength("CONES",font=F(FB,34)); dr.text((1170-tw,448),"CONES",font=F(FB,34),fill=FG)
    dr.text((110,676),"Three channels \u2014 L \u00b7 M \u00b7 S \u2014 color + fine detail",font=F(FR,20),fill=MUT)
    return im
render(3,b3)
# ---- Beat 4: LMS -> RGB bars ----
def b4(t):
    im=base(); dr=ImageDraw.Draw(im)
    dr.text((60,110),"ONE COLOR, THREE NUMBERS",font=F(FB,34),fill=_mixc(BG,FG,hdr_gate(t)))
    sw=(255,170,40); dr.rectangle([60,170,300,330],fill=sw,outline=(230,230,235),width=3)
    dr.text((60,345),"The light",font=F(FR,24),fill=MUT)
    vals=[("L",RED,0.92),("M",GRN,0.62),("S",BLU,0.18)]
    for i,(lab,c,v) in enumerate(vals):
        y=180+i*120; target=v*ease(t/3)
        dr.text((400,y+8),lab,font=F(FB,36),fill=c)
        dr.rectangle([470,y+6,470+target*420,y+44],fill=c)
        dr.text((910,y+8),f"{target:.2f}",font=F(FB,30),fill=FG)
    # mapping phase (owner rework, Dec 27, 2026): the original drew
    # the R/G/B letters on the same row as the "Maps to" line (the R
    # landed on "Maps", the G doubled the line's own G), floated the
    # B far above its bar, and grew the bars from y=690 straight
    # through the caption at y=660. Now the staging is sequential and
    # nothing shares space: the line fades in alone at y=500, then
    # the bars grow up from a baseline at y=648 — clear above the
    # caption — with each letter riding directly on its bar's top.
    if t>4:
        fa=ease((t-4)/0.6)
        dr.text((400,500),"\u2192  Maps to  R G B",font=F(FB,34),fill=_mixc(BG,ACC_TXT,fa))
        dr.line([390,648,1000,648],fill=_mixc(BG,(90,90,98),fa),width=2)
        grow=ease((t-4.6)/2)
        if grow>0:
            for i,(lab,c,v) in enumerate(vals):
                x=400+i*240; hgt=v*grow*68
                dr.rectangle([x,648-hgt,x+110,648],fill=c)
                letter=lab.replace("L","R").replace("M","G").replace("S","B")
                lw=dr.textlength(letter,font=F(FB,26))
                dr.text((x+(110-lw)/2,648-hgt-34),letter,font=F(FB,26),fill=_mixc(BG,c,grow))
    dr.text((60,660),"LMS = the visual system's input color space",font=F(FB,26),fill=MUT)
    return im
render(4,b4)
# ---- Beat 5: EM spectrum ----
def b5(t):
    im=base(); dr=ImageDraw.Draw(im)
    dr.text((60,110),"THE ELECTROMAGNETIC SPECTRUM",font=F(FB,34),fill=_mixc(BG,FG,hdr_gate(t)))
    x0,x1,y=80,1200,300
    # full bar log scale: radio .. gamma, visible tiny slice at ~62%
    dr.rectangle([x0,y,x1,y+70],fill=(35,35,45),outline=(120,120,130),width=2)
    vx0=x0+(x1-x0)*0.60; vx1=x0+(x1-x0)*0.66
    for j in range(int(vx1-vx0)):
        dr.line([vx0+j,y,vx0+j,y+70],fill=wl_rgb(400+j/(vx1-vx0)*300))
    dr.rectangle([vx0,y-8,vx1,y+78],outline=GOLD,width=4)
    for lab,fx in [("radio",0.03),("infrared",0.47),("VISIBLE",0.63),("ultraviolet",0.76),("X-ray",0.93)]:
        fnt=F(FB,24) if lab=="VISIBLE" else F(FR,24)
        dr.text((x0+(x1-x0)*fx-30,y+95),lab,font=fnt,fill=GOLD if lab=="VISIBLE" else MUT)
    # zoomed visible band
    zy=490; dr.text((80,440),"VISIBLE BAND \u2014 zoomed",font=F(FB,26),fill=ACC_TXT)
    for j in range(1120):
        dr.line([80+j,zy,80+j,zy+70],fill=wl_rgb(400+j/1120*300))
    u=(t%8)/8; mx=80+u*1120; wl=400+u*300
    dr.polygon([(mx,zy-26),(mx-11,zy-4),(mx+11,zy-4)],fill=(255,255,255))
    dr.text((min(mx-40,1080),zy+90),f"{wl:.0f} nm",font=F(FB,36),fill=FG)
    return im
render(5,b5)
# ---- Beat 6: black body ----
def bb_rgb(K):
    # Tanner Helland approx
    t=K/100.0
    r=255 if t>=66 else 329.698727446*((t-60)**0.1332047592) if t>60 else 255
    g=99.4708025861*math.log(t)-161.1195681661 if t<=66 else 288.1221695283*((t-60)**-0.0755148492)
    b=0 if t<19 else (255 if t>=66 else 138.5177312231*math.log(t-10)-305.0447927307)
    return tuple(int(max(0,min(255,v))) for v in (r,g,b))
def bb_hot(K):
    # bb_rgb is well-behaved up to ~6600 K; above that its red channel pins
    # at 255 and the result goes magenta. Clamp it there and blend toward
    # blue-white for the 6600-12000 K range instead.
    if K<=6600: return bb_rgb(K)
    u=min(1,(K-6600)/5400)
    return mix(bb_rgb(6600),(186,206,255),u)
def b6(t):
    im=base(); dr=ImageDraw.Draw(im)
    dr.text((60,110),"BLACK BODY \u2014 heating up",font=F(FB,34),fill=_mixc(BG,FG,hdr_gate(t)))
    # temperature: eased LOG ramp 800 K -> 12000 K over 7.5 s, then hold at
    # top \u2014 log spacing gives every regime (ember, candle, tungsten,
    # daylight, blue-white) its share of the clip
    K=800*(12000/800)**ease(min(1,t/7.5))
    col=bb_hot(K)
    # radiated brightness grows steeply with temperature (dull ember -> blaze)
    bf=max(0.10,min(1,(K-500)/2400))
    glow=tuple(int(c*bf) for c in col)
    cx,cy,R=420,300,128
    # halo + light spilling onto the floor, growing with temperature
    def halo(d):
        hr=R+46+72*bf
        d.ellipse([cx-hr,cy-hr,cx+hr,cy+hr],fill=tuple(int(c*0.55) for c in glow))
        d.ellipse([cx-155,cy+R-4,cx+155,cy+R+36],fill=tuple(int(c*0.5) for c in glow))
    im=add_glow(im,halo,blur=26); dr=ImageDraw.Draw(im)
    dr.line([110,cy+R+16,730,cy+R+16],fill=(70,70,80),width=3)
    # sphere: radial self-glow shading, dark shell -> glow color
    shell=mix((26,24,24),glow,0.25+0.55*bf)
    for i in range(26,0,-1):
        f=i/26; dr.ellipse([cx-R*f,cy-R*f,cx+R*f,cy+R*f],fill=mix(glow,shell,f*f))
    # brighter core, offset up-left
    core=tuple(min(255,int(c+(255-c)*0.45*bf)) for c in glow)
    for i in range(10,0,-1):
        f=i/10*0.55; dr.ellipse([cx-14-R*f,cy-18-R*f,cx-14+R*f,cy-18+R*f],fill=mix(core,glow,f))
    dr.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(150,150,158),width=2)
    # live Kelvin readout \u2014 the hero number
    kx=700
    dr.text((kx,150),"COLOR TEMPERATURE",font=F(FR,24),fill=MUT)
    kdisp=f"{int(round(K/10.0)*10):,} K".replace(","," ")
    dr.text((kx,192),kdisp,font=F(FB,88),fill=FG)
    # temperature scale bar, log 1000-12000 K, gradient from bb_hot
    bx0,bx1,by=700,1200,470; lspan=math.log10(12000)-3
    def kx_of(Kv): return bx0+(math.log10(max(1000,Kv))-3)/lspan*(bx1-bx0)
    for j in range(bx1-bx0):
        Kv=10**(3+lspan*j/(bx1-bx0))
        dr.line([bx0+j,by,bx0+j,by+26],fill=tuple(int(v*0.85) for v in bb_hot(Kv)))
    dr.rectangle([bx0,by,bx1,by+26],outline=(130,130,138),width=2)
    for i,(Kv,name) in enumerate([(1900,"Candle"),(3200,"Tungsten"),(6500,"Daylight"),(10000,"Blue sky")]):
        x=kx_of(Kv); lab=f"{Kv:,} K".replace(","," ")
        dr.line([x,by+26,x,by+36],fill=FG,width=2)
        tw=dr.textlength(lab,font=F(FB,20))
        # M4 hard gap (Dec 27, 2026 sweep): centred on their ticks,
        # "6 500 K" (ends x=1119) and "10 000 K" (starts x=1114)
        # overlap by ~5 px on the log-compressed top end. The last
        # label right-anchors to bx1+30 instead: gap becomes ~12 px.
        tx=bx1+30-tw if Kv==10000 else x-tw/2
        dr.text((tx,by+42),lab,font=F(FB,20),fill=FG)
        nw=dr.textlength(name,font=F(FR,20)); dr.text((x-nw/2,by+74 if i%2==0 else by+100),name,font=F(FR,20),fill=MUT)
    # moving marker at the current temperature
    mx=min(bx1,max(bx0,kx_of(K)))
    dr.polygon([(mx,by-16),(mx-9,by-2),(mx+9,by-2)],fill=glow if bf>0.3 else FG)
    dr.line([mx,by-2,mx,by+28],fill=(255,255,255),width=3)
    return im
render(6,b6)
# ---- Beat 7: contrast / ratios ----
def b7(t):
    im=base(); dr=ImageDraw.Draw(im)
    dr.text((60,110),"SAME RATIOS, DIFFERENT LIGHT",font=F(FB,34),fill=_mixc(BG,FG,hdr_gate(t)))
    mult=1+ ( (t%6)/6 )*3  # illumination x1 -> x4
    for side,(lab,base_mult) in enumerate([("Dim room",0.25),("Bright room",0.25*mult)]):
        x0=80+side*590
        dr.text((x0,180),lab,font=F(FB,28),fill=FG)
        # checker of patches with fixed ratios 1 : 0.5 : 0.25 relative
        for i,ratio in enumerate([1.0,0.55,0.28]):
            v=int(235*ratio*base_mult); v=max(8,min(250,v))
            dr.rectangle([x0,240+i*110,x0+480,240+i*110+84],fill=(v,v,v),outline=(100,100,108),width=2)
            dr.text((x0+495,240+i*110+24),f"\u00d7{ratio:.2f}",font=F(FR,22),fill=MUT)
        dr.text((x0,600),f"Illumination \u00d7{base_mult/0.25:.1f}",font=F(FB,24),fill=ACC_TXT)
    dr.text((60,665),"Appearance stays stable \u2014 vision reads relative differences",font=F(FB,26),fill=CYAN)
    return im
render(7,b7)
print("all clips done")
