"""Animated clips for the Edge Detection episode — What is Edge Detection? (1280x720).

Created Dec 21, 2026 (PREP-ONLY), from the owner-approved script draft
of Dec 20, 2026 (Ep107, Convolution section). Four beats rendered at
FULL segment length, 30 fps, timed from timings.json.
Cinematic-first: a dark synthetic photographic scene (shaded blocks,
a disc, a diagonal, texture) carries the picture; programmatic
overlays carry the information. The Sobel computation is REAL:
gx/gy/magnitude are computed in numpy from the scene with the exact
grids the narration describes — Gx right column positive
(subtract left from right), Gy its transpose (see source.md).

  Beat 1 — scene, then its Sobel magnitude: the skeleton of the picture.
  Beat 2 — derivative kernel [-1 0 1], noise spike, the operator
  family (Central Differences / Prewitt / Sobel 1-2-1).
  Beat 3 — the two 3x3 grids animated in, factorization / separability,
  divide-by-8 chip, magnitude + direction.
  Beat 4 — threshold low/high, thinning, the Canny pipeline chips,
  Marr-Hildreth rival, final edge map.
PIL + numpy + stdlib only.
"""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (240, 240, 235); MUT = (172, 172, 168)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
CYAN = (90, 200, 255); GOLD = (255, 214, 90); RED = (255, 92, 80)
GREEN = (110, 220, 130); BLUE = (110, 150, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def mix(c1, c2, u): return tuple(int(round(a + (b - a) * u)) for a, b in zip(c1, c2))
FPS = 30
ATEMPO = 0.92
TAIL_PAD = {1: 0.45, 2: 0.43, 3: 0.47}
_SEG = {}
def seg_dur(idx):
    if idx not in _SEG:
        p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
        _SEG[idx] = float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)
    return _SEG[idx]
_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]
_TJ = None
def word_start(idx, s, w):
    global _TJ
    if _TJ is None: _TJ = json.load(open(os.path.join(HERE, "timings.json")))
    return _TJ["beats"][idx - 1]["sentences"][s]["word_starts"][w]
def render(idx, fn):
    d = seg_dur(idx); n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd): os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.jpg"), quality=90)
        if k % 300 == 0: print(f"  beat{idx} frame {k}/{n}", flush=True)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(fd, "%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n/FPS:.2f}s)")
_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    if alpha >= 0.999 and anchor is None:
        ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return
    bb = _scratch.textbbox((0, 0), text, font=font); w, h = bb[2]-bb[0]+4, bb[3]-bb[1]+4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0]+2, -bb[1]+2), text, font=font, fill=fill+(255,))
    tmp.putalpha(tmp.split()[3].point(lambda v: int(v*alpha)))
    x, y = xy
    if anchor == "mm": x, y = x-w/2+2, y-h/2+2
    elif anchor == "rm": x, y = x-w+2, y-h/2+2
    elif anchor == "lm": x, y = x+2, y-h/2+2
    im.alpha_composite(tmp, (int(x)-2, int(y)-2))
def tw(font, text): return _scratch.textlength(text, font=font)
def panel_box(dr, box, fill=PANEL, edge=EDGE, r=14, width=2):
    dr.rounded_rectangle(box, r, fill=fill, outline=edge, width=width)
def arrow(dr, p0, p1, fill=MUT, width=3, head=10):
    dr.line([p0, p1], fill=fill, width=width)
    ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
    for da in (2.6, -2.6):
        dr.line([p1, (p1[0]+head*math.cos(ang+da), p1[1]+head*math.sin(ang+da))], fill=fill, width=width)
def _top_band():
    """Soft black gradient band across the TOP of the frame (copied from
    gaussian-blur, Dec 30, 2026): alpha 110 at the top edge, full to
    y=70, feathering out by y=200. Keeps top headlines legible over the
    bright edge-map lines."""
    prof = np.zeros(H, dtype=np.float32)
    for y in range(H):
        if y < 70:
            a = 1.0
        elif y < 200:
            a = 1.0 - (y - 70) / 130.0
        else:
            a = 0.0
        prof[y] = a * 110.0
    band = np.zeros((H, W, 4), dtype=np.uint8)
    band[..., 3] = np.repeat(prof[:, None], W, axis=1).astype(np.uint8)
    return Image.fromarray(band, "RGBA")

TOPBAND = _top_band()

def _paste_top_band(im, a):
    if a <= 0:
        return
    band = TOPBAND
    if a < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * a)))
    im.alpha_composite(band, (0, 0))

def _chip(im, dr, box, title, sub, alpha, title_col=GOLD):
    panel_box(dr, box, fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    cx = (box[0]+box[2])/2
    max_w = (box[2]-box[0]) - 20
    if sub:
        ts = 30
        while ts > 12 and tw(F(FB, ts), title) > max_w:
            ts -= 1
        ss = 19
        while ss > 10 and tw(F(FR, ss), sub) > max_w:
            ss -= 1
        text_a(im, (cx, box[1]+34), title, F(FB, ts), title_col, alpha, anchor="mm")
        text_a(im, (cx, box[1]+68), sub, F(FR, ss), MUT, alpha, anchor="mm")
    else:
        ts = 32
        while ts > 12 and tw(F(FB, ts), title) > max_w:
            ts -= 1
        text_a(im, (cx, (box[1]+box[3])/2), title, F(FB, ts), title_col, alpha, anchor="mm")

# ---------------- synthetic scene + REAL Sobel ----------------
SW, SH = 640, 360
rng = np.random.default_rng(7)
yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
sc = 0.18 + 0.25*(yy/SH)                       # ground/sky gradient
sc[(xx-470)**2+(yy-105)**2 < 62**2] = 0.82      # bright disc
sc[(yy>200)&(xx<250)] = 0.42                   # left block
sc[(yy>235)&(xx>=250)&(xx<430)] = 0.58         # mid block
sc[(yy>170)&(xx>=430)] = 0.30                  # right block
diag = np.abs((xx*0.55 - yy) - 60) < 7
sc[diag] = 0.70                                # diagonal beam
tex = (xx>=250)&(xx<430)&(yy>235)
sc[tex] += rng.normal(0, 0.05, sc.shape)[tex]  # texture on mid block
sc += rng.normal(0, 0.012, sc.shape)
sc = np.clip(sc, 0, 1)
def _conv(a, k):
    p = np.pad(a, 1, mode="edge"); out = np.zeros_like(a)
    for i in range(3):
        for j in range(3): out += k[i, j]*p[i:i+a.shape[0], j:j+a.shape[1]]
    return out
GXK = np.array([[-1,0,1],[-2,0,2],[-1,0,1]], dtype=np.float32)  # narration form
GYK = np.array([[-1,-2,-1],[0,0,0],[1,2,1]], dtype=np.float32)
gx, gy = _conv(sc, GXK), _conv(sc, GYK)
mag = np.sqrt(gx*gx+gy*gy); mag_n = np.clip(mag/ (np.percentile(mag, 99.5)+1e-6), 0, 1)
thin = ((mag_n > 0.35) & (mag >= np.roll(mag,1,0)) & (mag >= np.roll(mag,-1,0))).astype(np.float32)
def _pil_gray(a, tint=(255,255,255)):
    rgb = np.stack([a*tint[0], a*tint[1], a*tint[2]], -1).astype(np.uint8)
    return Image.fromarray(rgb, "RGB").resize((W, H), Image.BILINEAR).convert("RGBA")
def _scene_pil():
    warm = np.stack([sc*255, sc*225, sc*195], -1).astype(np.uint8)
    im = Image.fromarray(warm, "RGB").resize((W, H), Image.BILINEAR).convert("RGBA")
    return im
SCENE = _scene_pil(); MAGIM = _pil_gray(mag_n); THINIM = _pil_gray(np.clip(thin*1.2,0,1), (160,225,255))
LOWIM = _pil_gray(np.clip((mag_n>0.08)*0.9,0,1), (255,120,110)); HIGHIM = _pil_gray(np.clip((mag_n>0.75)*0.9,0,1), (255,214,90))
_BLEND_CACHE = {}
def blend(a, b, u):
    key = (id(a), id(b), round(clamp(u), 3))
    if key not in _BLEND_CACHE:
        if len(_BLEND_CACHE) > 64: _BLEND_CACHE.clear()
        _BLEND_CACHE[key] = Image.blend(a, b, clamp(u))
    return _BLEND_CACHE[key]

def grid(im, dr, x, y, cell, vals, title, sub, alpha, hi_col=None):
    panel_box(dr, [x-18, y-58, x+3*cell+18, y+3*cell+44], fill=mix(BG, PANEL, alpha), edge=mix(BG, EDGE, alpha))
    text_a(im, (x+1.5*cell, y-28), title, F(FB, 27), GOLD, alpha, anchor="mm")
    for r in range(3):
        for c in range(3):
            v = vals[r][c]; bx, by = x+c*cell, y+r*cell
            col = (58,58,70) if v==0 else ((120,52,44) if v<0 else (36,84,120))
            if hi_col and v!=0: col = hi_col
            dr.rounded_rectangle([bx+3, by+3, bx+cell-3, by+cell-3], 8, fill=mix(BG, col, alpha), outline=mix(BG, EDGE, alpha), width=2)
            text_a(im, (bx+cell/2, by+cell/2), f"{v:+d}" if v!=0 else "0", F(FB, 30), FG, alpha, anchor="mm")
    text_a(im, (x+1.5*cell, y+3*cell+22), sub, F(FR, 19), MUT, alpha, anchor="mm")

# ---------------- BEAT 1 ----------------
def beat1(t):
    A = anchors(1); im = Image.new("RGBA", (W, H), BG+(255,)); dr = ImageDraw.Draw(im)
    if t < A[5]:
        im.paste(SCENE, (0,0)); dr = ImageDraw.Draw(im)
        text_a(im, (110, 620), "A picture — brightness, arranged", F(FB, 28), FG, ease(t/0.8))
        if t >= A[2]:
            _chip(im, dr, (760, 96, 1180, 184), "Convolution Sense", "A weighted sum of a neighborhood", ease((t-A[2])/0.6))
        if t >= A[3]:
            _chip(im, dr, (80, 96, 500, 184), "Not the Sampling Sense", "Sobel rebuilds nothing — it measures", ease((t-A[3])/0.6), title_col=CYAN)
        return im
    u = ease((t-A[5])/1.2) if t < A[8] else 1.0
    im.paste(blend(SCENE, MAGIM, u), (0,0)); dr = ImageDraw.Draw(im)
    _paste_top_band(im, 1.0)
    if t >= A[7]:
        text_a(im, (110, 84), "How fast is brightness changing — and in which direction?", F(FB, 29), FG, ease((t-A[7])/0.6))
    if t >= A[9]:
        for (x,y,lab) in [(300,430,"Object Ends"),(880,300,"Fold"),(620,520,"Material Change"),(980,560,"Shadow Border")]:
            text_a(im, (x, y), lab, F(FR, 20), GOLD, ease((t-A[9])/0.6), anchor="mm")
    if t >= A[10]:
        text_a(im, (W/2, 650), "Find the changes — the skeleton of the picture", F(FB, 30), CYAN, ease((t-A[10])/0.6), anchor="mm")
    return im

# ---------------- BEAT 2 ----------------
def beat2(t):
    A = anchors(2); im = Image.new("RGBA", (W, H), BG+(255,)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Measuring change is taking a derivative", F(FB, 32), FG, ease(t/0.8))
    if t < A[4]:
        # step profile + kernel
        dr.line([140, 480, 1140, 480], fill=MUT, width=2); dr.line([140, 480, 140, 180], fill=MUT, width=2)
        dr.line([140, 430, 620, 430, 620, 230, 1140, 230], fill=GOLD, width=5)
        text_a(im, (160, 200), "Brightness across a step edge", F(FR, 21), MUT, ease(t/0.8))
        for i, v in enumerate([-1, 0, 1]):
            bx = 430+i*130
            col = (120,52,44) if v<0 else ((58,58,70) if v==0 else (36,84,120))
            dr.rounded_rectangle([bx, 540, bx+110, 630], 10, fill=col, outline=EDGE, width=2)
            text_a(im, (bx+55, 585), f"{v:+d}" if v else "0", F(FB, 34), FG, 1.0, anchor="mm")
        text_a(im, (W/2, 668), "Minus one, zero, one — subtract the left neighbor from the right one", F(FR, 21), FG, ease((t-A[1])/0.6) if t>=A[1] else 0, anchor="mm")
        if t >= A[3]:
            dr.line([880, 430, 880, 150], fill=RED, width=5)
            text_a(im, (900, 140), "One hot pixel — the derivative shouts", F(FB, 22), RED, ease((t-A[3])/0.5))
        return im
    # family table
    rows = [("Central Differences", [[0,0,0],[-1,0,1],[0,0,0]], "The bare three cells"),
            ("Prewitt", [[-1,0,1],[-1,0,1],[-1,0,1]], "Three equal votes"),
            ("Sobel", [[-1,0,1],[-2,0,2],[-1,0,1]], "Middle vote double — 1, 2, 1")]
    for i, (name, vals, sub) in enumerate(rows):
        if t >= A[4+i]:
            a = ease((t-A[4+i])/0.6); y = 160+i*162
            text_a(im, (110, y+40), name, F(FB, 27), FG, a)
            text_a(im, (110, y+78), sub, F(FR, 20), MUT, a)
            for r in range(3):
                for c in range(3):
                    v = vals[r][c]; bx, by = 620+c*52, y+r*52
                    col = (58,58,70) if v==0 else ((120,52,44) if v<0 else (36,84,120))
                    dr.rounded_rectangle([bx+2, by+2, bx+50, by+50], 6, fill=mix(BG, col, a), outline=mix(BG, EDGE, a))
                    text_a(im, (bx+26, by+26), f"{v:+d}" if v else "0", F(FB, 20), FG, a, anchor="mm")
    if t >= A[8]:
        _chip(im, dr, (880, 200, 1220, 300), "Two Convolutions", "Left-to-right · Top-to-bottom", ease((t-A[8])/0.6))
    if t >= A[9]:
        text_a(im, (W/2, 668), "Two numbers per pixel describe change completely", F(FB, 26), CYAN, ease((t-A[9])/0.6), anchor="mm")
    return im

# ---------------- BEAT 3 ----------------
def beat3(t):
    A = anchors(3); im = Image.new("RGBA", (W, H), BG+(255,)); dr = ImageDraw.Draw(im)
    if t < A[4]:
        text_a(im, (110, 84), "Sobel and Feldman — Stanford, 1968, never formally published", F(FB, 27), FG, ease(t/0.8))
        if t >= A[2]:
            grid(im, dr, 180, 190, 92, [[-1,0,1],[-2,0,2],[-1,0,1]], "G x", "Lights up on vertical edges", ease((t-A[2])/0.7))
        if t >= A[3]:
            grid(im, dr, 760, 190, 92, [[-1,-2,-1],[0,0,0],[1,2,1]], "G y", "Lights up on horizontal edges", ease((t-A[3])/0.7))
        return im
    if t < A[5]:
        text_a(im, (110, 84), "Each grid factors in two — separable, and cheap", F(FB, 30), FG, ease((t-A[4])/0.6))
        text_a(im, (200, 260), "[ 1   2   1 ]", F(FB, 40), GOLD, ease((t-A[4])/0.6), anchor="mm")
        text_a(im, (200, 330), "Smoothing", F(FR, 21), MUT, ease((t-A[4])/0.6), anchor="mm")
        text_a(im, (430, 290), "×", F(FB, 44), FG, ease((t-A[4])/0.6), anchor="mm")
        text_a(im, (680, 260), "[ −1   0   1 ]", F(FB, 40), CYAN, ease((t-A[4])/0.6), anchor="mm")
        text_a(im, (680, 330), "Central difference", F(FR, 21), MUT, ease((t-A[4])/0.6), anchor="mm")
        text_a(im, (960, 290), "=  Two-Pass Trick", F(FB, 30), GREEN, ease((t-A[4])/0.6), anchor="mm")
        return im
    im.paste(blend(SCENE, MAGIM, 0.85), (0,0)); dr = ImageDraw.Draw(im)
    text_a(im, (110, 84), "Magnitude = √( Gx² + Gy² )", F(FB, 34), GOLD, ease((t-A[5])/0.6))
    if t >= A[6]:
        arrow(dr, (640, 430), (640, 250), fill=CYAN, width=6, head=18)
        _dsz = 22
        while _dsz > 12 and tw(F(FB, _dsz), "Gradient direction — fastest climb, square across the edge") > 591:
            _dsz -= 1
        text_a(im, (665, 330), "Gradient direction — fastest climb, square across the edge", F(FB, _dsz), CYAN, ease((t-A[6])/0.6))
    return im

# ---------------- BEAT 4 ----------------
def beat4(t):
    A = anchors(4); im = Image.new("RGBA", (W, H), BG+(255,)); dr = ImageDraw.Draw(im)
    if t < A[2]:
        im.paste(MAGIM, (0,0)); dr = ImageDraw.Draw(im)
        text_a(im, (110, 84), "A magnitude at every pixel is not yet an edge map", F(FB, 30), FG, ease(t/0.8))
        return im
    if t < A[5]:
        if t < A[3]:
            im.paste(LOWIM, (0,0)); dr = ImageDraw.Draw(im)
            text_a(im, (110, 84), "Threshold too low — noise and texture flood in", F(FB, 30), RED, ease((t-A[2])/0.6))
        elif t < A[4]:
            im.paste(HIGHIM, (0,0)); dr = ImageDraw.Draw(im)
            text_a(im, (110, 84), "Threshold too high — real edges break into fragments", F(FB, 30), GOLD, ease((t-A[3])/0.6))
        else:
            u = ease((t-A[4])/1.5)
            im.paste(blend(MAGIM, THINIM, u), (0,0)); dr = ImageDraw.Draw(im)
            text_a(im, (110, 84), "Thinning — keep only the local peak, single-pixel curves", F(FB, 29), CYAN, ease((t-A[4])/0.6))
        return im
    if t < A[7]:
        text_a(im, (110, 84), "Assemble the whole pipeline", F(FB, 32), FG, ease((t-A[5])/0.6))
        steps = ["Gaussian Smoothing", "Gradient Measurement", "Thinning", "Two-Level Threshold"]
        for i, sname in enumerate(steps):
            if t >= A[5]:
                a = ease((t-A[5]-i*0.9)/0.6) if (t-A[5]-i*0.9) > 0 else 0
                if a > 0:
                    _chip(im, dr, (90+i*300, 260, 350+i*300, 350), sname, "", a)
                    if i < 3: arrow(dr, (355+i*300, 305), (380+i*300, 305), fill=MUT, width=4)
        if t >= A[6]:
            _chip(im, dr, (390, 450, 890, 545), "Canny Detector — 1986", "The reference implementation", ease((t-A[6])/0.7))
        return im
    if t < A[8]:
        text_a(im, (110, 120), "A rival family — the second derivative", F(FB, 32), FG, ease((t-A[6])/0.6))
        _chip(im, dr, (290, 260, 990, 360), "Marr–Hildreth Operator", "Zero crossings of the Laplacian, wrapped around a Gaussian", ease((t-A[6])/0.6), title_col=CYAN)
        text_a(im, (W/2, 450), "Elegant — and today mostly of historical interest", F(FR, 24), MUT, ease((t-A[6])/0.6), anchor="mm")
        return im
    im.paste(blend(SCENE, THINIM, 0.75), (0,0)); dr = ImageDraw.Draw(im)
    _paste_top_band(im, 1.0)
    text_a(im, (110, 84), "Every Kernel So Far Has Been Fixed", F(FB, 29), FG, ease((t-A[7])/0.6))
    if t >= A[8]:
        _cline = "Every kernel so far has been fixed — the last filter of this section computes its weights fresh"
        _csz = 24
        while _csz > 12 and tw(F(FB, _csz), _cline) > 1170:
            _csz -= 1
        text_a(im, (W/2, 650), _cline, F(FB, _csz), GOLD, ease((t-A[8])/0.6), anchor="mm")
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
