#!/usr/bin/env python3
"""Animated programmatic clips for Episode 26 — Projectors Technology.

Visual standards: the diagram itself animates (no Ken Burns); NO
progressive reveal (standard 12, Nov 27, 2026) — every information page
is COMPLETE from frame 1, and the only motion is the genuine
demonstrations. (A narration highlight ring followed the sentence
windows until it was retired series-wide Nov 28, 2026.)
Frames are PIL-rendered at native 30 fps, FULL segment length per beat
(segment = narration duration / 0.92, the build's own formula, + 0.5 s
headroom), in BOTH orientations: landscape 1280x720 -> clips/beatN.mp4,
portrait 720x1280 -> clips/portrait/beatN.mp4, so the build never loops
these clips. EXCEPTION: beat 1's landscape clip is the generated
atmospheric projector-beam clip (clips_gen/, converted separately) and
is NOT rendered here; beat 1's portrait clip is the programmatic beam
diagram drawn below. All text is rendered by this code (localizable).

Per-beat audit (Nov 27, 2026; full table in manifest.md):
  1 (portrait) screen filling with colour = the picture forming there
    (narration's own words) — demonstration, kept; "Chip? + light
    source?" was gated at t > 7 s -> frame 1, moved onto the beam so it
    no longer strikes through the PROJECTOR label.
  2 rainbow fringe + label were gated at t > 7.5 s (and drawn off-frame
    in portrait) -> frame 1, portrait repositioned to the empty space
    right of the wheel. Mirror flicker / wheel spin / sequential
    flashes are the DLP mechanism itself — demonstrations, kept.
  3 pixel-grid inset was gated at t > 7.5 s -> frame 1.
  4 nothing was withheld (contrast bars already at final values).
  5 ageing curves drew on progressively and the gamut bars grew in a
    stagger, speckle line gated at t > 8.2 s -> all complete frame 1.
  6 lumen bars grew (labels riding the growth) and the closing line
    was gated at t > 7.5 s -> bars/labels at final values frame 1,
    closing line frame 1. RGBW wheel spin is a demonstration, kept.

Dec 17, 2026 cinematic rework (owner-approved proof, following the
Dec 14, 2026 Ep20/Ep28 pattern): beat 3 now leads with the generated
prism plate (clips/plate-prism.mp4 — a glass prism in a black studio,
one white beam in, red/green/blue beams out) under programmatic
overlays timed to the narration; the drawn prism/panels/screen
diagram is kept below as _b3_diagram (unused). The plate is slowed
and ping-ponged to fill the beat (no loop join). All other beats are
unchanged; the brightness charts (beats 5/6) stay diagrammatic.
"""
import json, os, re, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
os.makedirs(os.path.join(CLIPS, "portrait"), exist_ok=True)
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0); ACC_TXT = (255, 255, 255)
RED = (255, 70, 60); GRN = (80, 255, 120); BLU = (90, 140, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
FPS = 30

# ---- segment lengths ----
ATEMPO = 0.92
def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])
SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 7)}

# ------------------------------------------------------------------
# Generated cinematic plate (Dec 17, 2026 rework): a 10 s, 24 fps
# generated clip in clips/ (glass prism in a black studio, one white
# beam in, red/green/blue beams out). Frames are pulled from ffmpeg
# over a rawvideo pipe — PIL + stdlib only (this episode uses no
# numpy), so the Mac build runs this unchanged. (PlateReader mirrors
# Ep20's, with its tail cache: the plate is ping-ponged, and the
# cache serves the backward pass — a pipe cannot rewind.)
class PlateReader:
    """Sequential frame source for one plate clip. The render loop
    asks for frames in increasing source-time order within each
    forward pass, so frames are streamed from an ffmpeg rawvideo
    pipe and only ever read forward; from `tail_from` seconds on,
    every frame read is also cached in memory, and asking for an
    earlier (cached) time is served from the cache. Asking for an
    earlier time outside the cache restarts the pipe."""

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


def _band(w, h, y0, y1, y2, y3, amax):
    """Soft black gradient band: alpha 0 until y0, ramping to amax at
    y1, holding to y2, feathering out by y3."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for y in range(h):
        if y < y0:
            a = 0.0
        elif y < y1:
            a = (y - y0) / (y1 - y0)
        elif y <= y2:
            a = 1.0
        elif y < y3:
            a = 1.0 - (y - y2) / (y3 - y2)
        else:
            a = 0.0
        if a > 0:
            dr.line([0, y, w, y], fill=(0, 0, 0, int(a * amax)))
    return im


_BANDS = {}


def _paste_band(im, W, H, alpha):
    if alpha <= 0:
        return
    key = (W, H)
    if key not in _BANDS:
        if H > W:
            _BANDS[key] = _band(W, H, 610, 680, 845, 885, 110)
        else:
            _BANDS[key] = _band(W, H, 450, 520, 690, 720, 110)
    band = _BANDS[key]
    if alpha < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * alpha)))
    im.paste(band, (0, 0), band)


_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def _text_a(im, xy, text, font, fill, alpha=1.0):
    """Centred text with an alpha fade, pasted (the frame is RGB, so
    Ep20's alpha_composite path becomes a masked paste)."""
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
    im.paste(tmp, (int(x - w / 2), int(y - h / 2)), tmp)


def _plate_base(im, W, H, src_t):
    """The prism plate as the frame's base. Landscape: full frame.
    Portrait: the Ep20/Ep28 derivation geometry — blurred, darkened
    cover behind the plate fitted to width at y=437."""
    fr = _plate("plate-prism.mp4", tail_from=0.0).frame(src_t)
    if H > W:
        scale = max(W / fr.width, H / fr.height)
        bg = fr.resize((round(fr.width * scale),
                        round(fr.height * scale)), Image.BILINEAR)
        x = (bg.width - W) // 2
        y = (bg.height - H) // 2
        bg = bg.crop((x, y, x + W, y + H)) \
               .filter(ImageFilter.GaussianBlur(18))
        bg = bg.point(lambda v: int(v * 0.7))
        im.paste(bg, (0, 0))
        fg = fr.resize((W, round(W * fr.height / fr.width)),
                       Image.BILINEAR)
        im.paste(fg, (0, 437))
    else:
        im.paste(fr.resize((W, H), Image.BILINEAR), (0, 0))


def _fade(t, start, dur=0.6):
    return ease((t - start) / dur) if t >= start else 0.0


def _fit(path, size, text, maxw):
    s = size
    while s > 12 and _scratch.textlength(text, font=F(path, s)) > maxw:
        s -= 1
    return F(path, s)
# ---------------- beat 1: beam -> screen (portrait render only) ----------------
def b1(dr, W, H, t):
    land = W > H
    if land:
        px, py, pw, ph = 60, H//2-55, 130, 110
        sx, sy, sw, sh = W-330, 90, 270, H-180
    else:
        px, py, pw, ph = W//2-65, H-260, 130, 110
        sx, sy, sw, sh = 60, 120, W-120, 620
    # beam cone
    if land:
        cone = [(px+pw, py+20), (sx, sy), (sx, sy+sh), (px+pw, py+ph-20)]
    else:
        cone = [(px+20, py), (sx, sy+sh), (sx+sw, sy+sh), (px+pw-20, py)]
    a = 40 + int(30*math.sin(t*2))
    dr.polygon(cone, fill=(255, 240, 200, a) if False else (60, 55, 40))
    dr.polygon(cone, outline=(120, 110, 80))
    # screen fills with colour as the picture forms (demonstration:
    # "it throws light ... and the picture forms there")
    u = ease((t-1.5)/5)
    dr.rectangle([sx, sy, sx+sw, sy+sh], fill=(235, 235, 230), outline=FG, width=4)
    if u > 0:
        fh = int(sh*u)
        for i in range(24):
            x0 = sx + i*sw//24
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([x0, sy+sh-fh, x0+sw//24, sy+sh], fill=c)
    dr.rectangle([px, py, px+pw, py+ph], fill=(45, 45, 55), outline=FG, width=3)
    dr.ellipse([px+pw-38, py+ph//2-16, px+pw-6, py+ph//2+16], fill=(255, 240, 190), outline=FG, width=2)
    dr.text((px, py+ph+14), "PROJECTOR", font=F(FB, 24 if land else 26), fill=MUT)
    dr.text((sx, sy-38), "BLANK SCREEN", font=F(FB, 24 if land else 26), fill=MUT)
    # the two questions — readable content, present from frame 1
    # (portrait: on the beam, clear of the PROJECTOR label it used to
    # strike through; landscape: below the build's header band)
    if land:
        qx, qy, qs = 60, 150, 32
    else:
        qx, qy, qs = 44, 972, 34
    dr.text((qx, qy), "Chip?  +  light source?", font=F(FB, qs), fill=ACC_TXT)

# ---------------- beat 2: DLP mirrors + wheel ----------------
_rng = random.Random(11)
_cells = [[_rng.random() for _ in range(32)] for _ in range(32)]
def b2(dr, W, H, t):
    land = W > H
    gx, gy = (70, 118) if land else (60, 170)
    cw = 24 if land else 30
    dr.text((gx, gy-52), "DMD — millions of tiny mirrors", font=F(FB, 30 if land else 30), fill=FG)
    for r in range(18):
        for c in range(32 if land else 20):
            ph = _cells[r][c]
            on = math.sin(t*6 + ph*12) > 0
            col = (235, 235, 240) if on else (45, 45, 55)
            x, y = gx + c*cw, gy + r*cw
            dr.rectangle([x, y, x+cw-3, y+cw-3], fill=col)
    wy = gy + 18*cw + (26 if land else 40)
    if land:
        cx, cy, rad = W-260, 330, 130
    else:
        cx, cy, rad = W//2, wy+150, 120
    # spinning colour wheel
    cols = [RED, GRN, BLU, (240, 240, 240)]
    a0 = t*140
    for i, col in enumerate(cols):
        dr.pieslice([cx-rad, cy-rad, cx+rad, cy+rad], a0+i*90, a0+(i+1)*90, fill=col, outline=(20, 20, 24), width=3)
    dr.ellipse([cx-16, cy-16, cx+16, cy+16], fill=(30, 30, 36), outline=FG, width=2)
    dr.text((cx-rad, cy+rad+12), "Colour wheel", font=F(FB, 26), fill=MUT)
    # sequential flashes on a mini screen
    fx = (70 if land else 60)
    fy = wy if land else cy+rad+70
    seq = [RED, GRN, BLU][int(t*3) % 3]
    dr.rectangle([fx, fy, fx+220, fy+(110 if land else 130)], fill=seq, outline=FG, width=3)
    if land:
        dr.text((fx+240, fy+40), "R → G → B, in sequence", font=F(FB, 24), fill=FG)
    else:
        dr.text((fx, fy+142), "R → G → B, in sequence", font=F(FB, 24), fill=FG)
    # rainbow fringe: white bar splits into RGB — present from frame 1
    # (portrait: in the empty space right of the wheel; the old spot was
    # off-frame, and beside the flash screen it lands in the caption band)
    if land:
        bx, by = fx+560, fy+16
    else:
        bx, by = 492, 850
    for k, col in enumerate([RED, GRN, BLU]):
        dr.rectangle([bx+k*14, by, bx+180+k*14, by+34], outline=col, width=5)
    dr.text((bx, by+50), "Rainbow effect", font=F(FB, 26 if land else 22), fill=ACC_TXT)

# ---------------- beat 3: 3LCD prism ----------------
# Dec 17, 2026 cinematic rework: the prism plate carries the beat
# (white beam in, split into colour beams, recombined — the plate's
# own motion), slowed to 0.60x and ping-ponged so there is no loop
# join; the information is carried by programmatic overlays timed to
# the spoken words. This episode has no timings.json, so the anchors
# are word-share timings of the fitted beat (the series' caption
# basis): panels.py's beat-3 narration is 79 spoken words over the
# 27.65 s fitted segment — "split" at word 11 (3.85 s), "each color
# passes" at word 18 (6.30 s), "recombines" at word 31 (10.85 s),
# "rainbow" at word 52 (18.20 s), "color brightness" at word 55
# (19.25 s), "pixel grid" at word 70 (24.50 s). (The build's own
# topic header already carries the "3LCD" designation chip at the
# beat start, timed to the opening words.) The drawn version is kept
# below as _b3_diagram (unused).
_B3_ROWS = [
    # (anchor, text, bold, fill, landscape size, portrait size)
    (3.85, "White light split into red, green and blue", True, FG, 27, 24),
    (6.30, "Each colour through its own LCD panel", True, FG, 27, 24),
    (10.85, "A prism recombines the three into one picture", True, FG, 27, 24),
    (18.20, "No rainbow effect", True, FG, 27, 24),
    (19.25, "Colour brightness = white brightness", True, ACC_TXT, 27, 24),
    (24.50, "Trade-offs: softer blacks · a faint pixel grid up close",
     False, MUT, 23, 20),
]


def b3(dr, W, H, t, im=None):
    land = W > H
    u = (t * 0.60) % 20.0
    _plate_base(im, W, H, u if u <= 10.0 else 20.0 - u)
    _paste_band(im, W, H, _fade(t, 2.9, 0.9))
    if land:
        bottom, step = 668, 38
    else:
        bottom, step = 816, 34
    n = len(_B3_ROWS)
    for i, (start, text, bold, fill, ls, ps) in enumerate(_B3_ROWS):
        a = _fade(t, start)
        if a <= 0:
            continue
        y = bottom - step * (n - 1 - i)
        font = _fit(FB if bold else FR, ls if land else ps, text, W - 48)
        _text_a(im, (W / 2, y), text, font, fill, a)


def _b3_diagram(dr, W, H, t):
    land = W > H
    if land:
        x0, y0 = 80, 360; prism = (620, 360); scr = (980, 360)
    else:
        x0, y0 = 90, 300; prism = (360, 640); scr = (360, 1010)
    beams = [(RED, -120), (GRN, 0), (BLU, 120)]
    for col, off in beams:
        if land:
            p1 = (x0+120, y0+off); p2 = (prism[0]-70, prism[1]+off//2); p3 = (prism[0], prism[1])
            dr.line([ (x0, y0+off), p1 ], fill=col, width=16)
            dr.rectangle([p1[0], p1[1]-52, p1[0]+26, p1[1]+52], outline=col, width=5)
            dr.line([ (p1[0]+26, p1[1]), p3 ], fill=col, width=12)
        else:
            p1 = (x0+off, y0); 
            dr.line([ (x0+off, y0-140), (x0+off, y0+60) ], fill=col, width=16)
            dr.rectangle([x0+off-52, y0+60, x0+off+52, y0+86], outline=col, width=5)
            dr.line([ (x0+off, y0+86), prism ], fill=col, width=12)
    # prism cube
    s = 74
    dr.rectangle([prism[0]-s, prism[1]-s, prism[0]+s, prism[1]+s], outline=FG, width=4)
    dr.line([prism[0]-s, prism[1]-s, prism[0]+s, prism[1]+s], fill=MUT, width=2)
    dr.line([prism[0]-s, prism[1]+s, prism[0]+s, prism[1]-s], fill=MUT, width=2)
    dr.text((prism[0]-s, prism[1]+s+12), "PRISM", font=F(FB, 24), fill=MUT)
    # combined beam out
    u = 0.6 + 0.4*math.sin(t*2)
    wcol = (int(235*u+20),)*3
    if land:
        dr.polygon([(prism[0]+s, prism[1]-26), (scr[0]-160, 200), (scr[0]-160, 520), (prism[0]+s, prism[1]+26)], fill=(70, 68, 60))
        dr.rectangle([scr[0]-160, 200, scr[0]-160+240, 520], fill=(235, 235, 230), outline=FG, width=4)
        for i in range(12):
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([scr[0]-160+i*20, 200, scr[0]-160+(i+1)*20, 520], fill=c)
        dr.text((80, 90), "White light split → 3 panels → recombined", font=F(FB, 32), fill=FG)
        dr.text((80, 620), "Colour brightness = white brightness", font=F(FB, 30), fill=ACC_TXT)
    else:
        dr.polygon([(prism[0]-26, prism[1]+s), (scr[0]-240, scr[1]-90), (scr[0]+240, scr[1]-90), (prism[0]+26, prism[1]+s)], fill=(70, 68, 60))
        dr.rectangle([scr[0]-240, scr[1]-90, scr[0]+240, scr[1]+150], fill=(235, 235, 230), outline=FG, width=4)
        for i in range(12):
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([scr[0]-240+i*40, scr[1]-90, scr[0]-240+(i+1)*40, scr[1]+150], fill=c)
        dr.text((50, 90), "3 panels → prism → one picture", font=F(FB, 32), fill=FG)
        dr.text((50, 150), "Colour = white brightness", font=F(FB, 30), fill=ACC_TXT)
    # pixel grid inset — present from frame 1
    gx, gy = (80, 480) if land else (60, 830)
    for r in range(4):
        for c in range(6):
            dr.rectangle([gx+c*30, gy+r*30, gx+c*30+26, gy+r*30+26], outline=(120, 120, 130), width=3)
    dr.text((gx+200, gy+30), "Pixel grid, up close", font=F(FR, 24), fill=MUT)

# ---------------- beat 4: LCoS reflective ----------------
def b4(dr, W, H, t):
    land = W > H
    if land:
        chip = (300, 430); scr = (880, 360)
        dr.line([(90, 180), chip], fill=(255, 240, 190), width=18)
        dr.line([chip, (scr[0]-140, 220)], fill=(200, 210, 255), width=18)
        dr.rectangle([chip[0]-90, chip[1]-14, chip[0]+90, chip[1]+14], fill=(90, 140, 255), outline=FG, width=3)
        dr.text((chip[0]-90, chip[1]+30), "LCoS chip — light bounces off", font=F(FB, 26), fill=FG)
        dr.rectangle([scr[0]-140, 200, scr[0]-140+280, 520], fill=(12, 12, 16), outline=FG, width=4)
        for i in range(14):
            c = (int(110+110*math.sin(i*0.7+t)), int(80+80*math.sin(i*0.5+2)), int(190-70*math.cos(i*0.6)))
            dr.rectangle([scr[0]-140+i*20, 200, scr[0]-140+(i+1)*20, 380], fill=c)
        dr.text((70, 90), "Best native contrast — deepest blacks", font=F(FB, 34), fill=FG)
        # contrast bars (always at final values — nothing withheld here)
        for i, (lab, v, col) in enumerate([("LCoS black", 0.06, ACC), ("3LCD black", 0.30, MUT), ("DLP black", 0.22, MUT)]):
            y = 580 + i*44
            dr.text((70, y), lab, font=F(FR, 24), fill=MUT)
            dr.rectangle([300, y+4, 300+int(500*v)+8, y+28], fill=col)
        dr.text((830, 580), "Lower bar = blacker black", font=F(FR, 23), fill=MUT)
    else:
        chip = (360, 700)
        dr.line([(110, 300), chip], fill=(255, 240, 190), width=18)
        dr.line([chip, (360, 1010)], fill=(200, 210, 255), width=18)
        dr.rectangle([chip[0]-90, chip[1]-14, chip[0]+90, chip[1]+14], fill=(90, 140, 255), outline=FG, width=3)
        dr.text((150, chip[1]+30), "LCoS — light bounces off", font=F(FB, 28), fill=FG)
        dr.rectangle([110, 90, 610, 260], fill=(12, 12, 16), outline=FG, width=4)
        for i in range(10):
            c = (int(110+110*math.sin(i*0.7+t)), int(80+80*math.sin(i*0.5+2)), int(190-70*math.cos(i*0.6)))
            dr.rectangle([110+i*50, 90, 110+(i+1)*50, 170], fill=c)
        dr.text((50, 1080), "Best contrast · deepest blacks", font=F(FB, 32), fill=ACC_TXT)
        dr.text((50, 1140), "Trade: price + brightness", font=F(FR, 28), fill=MUT)

# ---------------- beat 5: light sources ----------------
def b5(dr, W, H, t):
    land = W > H
    x0, y0 = (90, 150) if land else (60, 200)
    cw, chh = (700, 250) if land else (600, 330)
    dr.rectangle([x0, y0, x0+cw, y0+chh], outline=(120, 120, 130), width=3)
    dr.text((x0, y0-56), "UHP lamp — ageing over its life", font=F(FB, 30), fill=FG)
    # ageing curves complete from frame 1 (was a progressive draw-on)
    pts_b, pts_c = [], []
    for i in range(cw+1):
        u = i/cw
        pts_b.append((x0+i, y0+chh-(1.0-0.55*u)*chh*0.92-10))
        pts_c.append((x0+i, y0+chh-(0.5+0.3*u)*chh*0.92-10))
    dr.line(pts_b, fill=(255, 210, 60), width=6, joint="curve")
    dr.line(pts_c, fill=(255, 90, 160), width=5, joint="curve")
    dr.text((x0+cw-205, y0+12), "Brightness ↓", font=F(FB, 25), fill=(255, 210, 60))
    dr.text((x0+16, y0+chh-42), "Colour balance drifts", font=F(FB, 25), fill=(255, 90, 160))
    dr.text((x0, y0+chh+12), "Lamp hours →", font=F(FR, 23), fill=MUT)
    # gamut bars for the four sources — final widths from frame 1
    # (was a staggered grow-in)
    rows = [("UHP lamp", 0.45, MUT), ("LED", 0.62, GRN), ("Laser-phosphor ≈ DCI-P3", 0.78, ACC), ("RGB laser → Rec. 2020", 1.0, (0, 220, 255))]
    by = y0+chh+(56 if land else 70)
    bx = x0 if land else x0
    bw = 620 if land else 430
    barx = bx + (365 if land else 305)
    barw = 235 if land else 175
    for i, (lab, v, col) in enumerate(rows):
        y = by + i*(48 if land else 52)
        dr.text((bx, y), lab, font=F(FB, 24), fill=FG)
        dr.rectangle([barx, y+3, barx+barw, y+27], outline=(90, 90, 100), width=2)
        dr.rectangle([barx, y+3, barx+max(2, int(barw * v)), y+27], fill=col)
    # speckle line — present from frame 1 (was gated at t > 8.2 s)
    sy = by+4*(48 if land else 52)+6
    dr.text((bx, sy), "RGB laser flaw: speckle", font=F(FB, 25), fill=(255, 90, 80))

# ---------------- beat 6: white vs colour lumens ----------------
def b6(dr, W, H, t):
    land = W > H
    dr.text((70 if land else 50, 80), "The spec-sheet trap", font=F(FB, 34), fill=FG)
    base_y = 560 if land else 760
    x1 = 150 if land else 110; x2 = 480 if land else 400
    bw = 190 if land else 170
    # bars at final heights from frame 1, labels at final positions
    # (was a staggered grow-in with the labels riding the growth)
    h1, h2 = 380, 190
    dr.rectangle([x1, base_y-h1, x1+bw, base_y], fill=(245, 245, 245))
    dr.rectangle([x2, base_y-h2, x2+bw, base_y], fill=ACC)
    dr.line([70 if land else 40, base_y, (W-70 if land else W-40), base_y], fill=FG, width=3)
    dr.text((x1-10, base_y-h1-58), "3,000 lm", font=F(FB, 38), fill=FG)
    dr.text((x1, base_y+16), "WHITE", font=F(FB, 28), fill=FG)
    dr.text((x2-10, base_y-h2-58), "1,500 lm", font=F(FB, 38), fill=ACC)
    dr.text((x2, base_y+16), "COLOUR", font=F(FB, 28), fill=ACC)
    # RGBW wheel inset (spinning — demonstration of the white segment)
    cx, cy, rad = (980, 330) if land else (360, 1050), None, 120
    cx, cy = (980, 330) if land else (360, 1050)
    cols = [RED, GRN, BLU, (245, 245, 245)]
    a0 = t*60
    for i, col in enumerate(cols):
        dr.pieslice([cx-rad, cy-rad, cx+rad, cy+rad], a0+i*90, a0+(i+1)*90, fill=col, outline=(20, 20, 24), width=3)
    dr.text((cx-rad-10, cy+rad+12), "RGBW wheel: white segment", font=F(FB, 24), fill=MUT)
    # closing line — present from frame 1 (was gated at t > 7.5 s)
    dr.text((70 if land else 50, 640 if land else 900),
            "White brightness ≠ colour brightness", font=F(FB, 32 if land else 30), fill=(255, 90, 80))

DRAW = {1: b1, 2: b2, 3: b3, 4: b4, 5: b5, 6: b6}

def render(idx, W, H, out):
    D = SEG_DUR[idx] + 0.5  # segment length + headroom; build trims to fit
    nfr = int(D * FPS) + 1
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-framerate", str(FPS), "-i", "-", "-c:v", "libx264",
                             "-pix_fmt", "yuv420p", "-r", "30", "-an", out],
                            stdin=subprocess.PIPE)
    for k in range(nfr):
        t = k / FPS
        im = Image.new("RGB", (W, H), BG)
        dr = ImageDraw.Draw(im)
        if idx == 3:
            # the plate beat pastes its base into the frame itself
            # (Dec 17, 2026 — cf. Ep28's render exposing ctx.im)
            DRAW[idx](dr, W, H, t, im)
        else:
            DRAW[idx](dr, W, H, t)
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed beat {idx} -> {out}"
    print("clip", out, f"{D:.2f}s")

if __name__ == "__main__":
    _only = os.environ.get("ONLY_BEATS")
    beats = [int(x) for x in _only.split(",")] if _only else [1, 2, 3, 4, 5, 6]
    for i in beats:
        render(i, 720, 1280, os.path.join(CLIPS, "portrait", f"beat{i}.mp4"))
    for i in beats:
        if i == 1:
            continue  # landscape beat 1 is the generated beam clip — untouched
        render(i, 1280, 720, os.path.join(CLIPS, f"beat{i}.mp4"))
    print("all programmatic clips done")
