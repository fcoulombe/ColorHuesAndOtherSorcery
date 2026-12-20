#!/usr/bin/env python3
"""Programmatic clips for Episode 36, beats 1, 2, 3, 5 (PIL -> ffmpeg).
Landscape 1280x720 -> clips/beatN.mp4 ; portrait 720x1280 -> clips/portrait/beatN.mp4
Beat 1: white/black patches, contrast ratio counting 1,000:1 -> 1,000,000:1, grey ramp gaining steps.
Beat 2: CRT cutaway, FULL segment length (never loops) — redesign Nov 28,
2026 (owner: the narration was very clear but the old 10 s loop's images
were "ugly and basic"): glass tube, glowing electron gun, deflection
coils, a beam that sweeps and paints the raster line by line on the
phosphor screen (with a magnified RGB-triad inset), labels landing on
ASR word onsets of the existing narration. Narration audio untouched.
Dec 17, 2026: the approved cinematic proof plate (clips/plate-crt.mp4
— a CRT alone in a black room, its slow push-in resolving the picture
into scanlines and RGB phosphor dots) now carries the beat from the
phosphor onset (10.30 s) to "discontinued" (35.50 s), crossfaded in
and out over 0.8 s; the cutaway keeps the mechanism span before it
and the afterglow close after it, and timed overlays carry the
phosphor / reputation / resolution lines over the plate. The
archived generated alternate clips/beat2-atmospheric.mp4 stays
unused, as before.
Beat 3: composite, FULL segment length — the generated projector clip
(clips/media-generation-ep10-beat3-projector-*.mp4, portrait:
clips/portrait/beat3-gen-source.mp4) as the opening, crossfading to a
programmatic light-path diagram (source -> imaging chip gating light
pixel by pixel -> lens -> screen) timed to the NEW narration's ASR
onsets. Redesign Nov 28, 2026 (owner: the old beat was "not clear at
all" under pretty generated footage; narration rewritten to walk the
light path in order and re-recorded with Rueful Umbrella).
Beat 5: "no free lunch" comparison — three technology cards (CRT / PROJECTOR /
SCREENS) x four attribute bars (BLACKS / BRIGHTNESS / SIZE / VALUE), rendered
to the FULL beat-5 segment length (never loops). No baked-in title: the
build's header chip carries "The pattern: no free lunch", so the top header
band stays clear. Redesign Nov 26, 2026 (owner screenshot: old grid's baked
title collided with the header chip; cells were mostly empty with sliver bars).
Beat 4 is generated video (see manifest).
Usage: python3 make_clips.py [beat numbers...]  (default: all of 1 2 3 5)"""
import json, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
BG=(14,14,18); FG=(240,240,235); MUT=(170,170,165); ACC=(255,128,0); ACC_TXT=(255,255,255); CYAN=(90,200,255)

def render(fn, W, H, out, n=300):
    d = out + "_frames"; os.makedirs(d, exist_ok=True)
    for k in range(n):
        fn(k/n, W, H).save(os.path.join(d, f"{k:03d}.png"))
    subprocess.run(["ffmpeg","-y","-v","error","-framerate","30","-i",os.path.join(d,"%03d.png"),
                    "-c:v","libx264","-pix_fmt","yuv420p","-r","30","-t","10",out], check=True)
    print("clip", out)

def beat1(t, W, H):
    im = Image.new("RGB",(W,H),BG); dr = ImageDraw.Draw(im)
    land = W>H; s = W/1280 if land else W/720
    def S(v): return int(v*s)
    ratio = int(1000 * (1000**t))  # 1000 -> 1,000,000 log sweep
    pw, ph = S(360), S(300); y0 = S(70) if land else S(220)
    xw = S(90) if land else S(40); xb = W - xw - pw
    dr.rectangle([xw,y0,xw+pw,y0+ph], fill=(255,255,255), outline=MUT, width=3)
    dr.rectangle([xb,y0,xb+pw,y0+ph], fill=(0,0,0), outline=MUT, width=3)
    dr.text((xw, y0+ph+S(14)), "BRIGHTEST WHITE", font=F(FB,S(26)), fill=FG)
    dr.text((xb, y0+ph+S(14)), "DARKEST BLACK", font=F(FB,S(26)), fill=FG)
    txt = f"{ratio:,}:1"; f = F(FB, S(84))
    dr.text(((W-dr.textlength(txt,font=f))/2, y0+ph+S(70)), txt, font=f, fill=ACC_TXT)
    lab="CONTRAST RATIO"; f2=F(FB,S(26)); dr.text(((W-dr.textlength(lab,font=f2))/2, y0+ph+S(165)), lab, font=f2, fill=MUT)
    # grey ramp gaining visible steps: steps go 4 -> 32
    steps = max(4, int(4 + 28*t)); ry = y0+ph+S(230); rh=S(70); rx=S(90) if land else S(40); rw=W-2*rx
    for i in range(steps):
        v = int(255 * (i/(steps-1))**1.6)
        dr.rectangle([rx+rw*i/steps, ry, rx+rw*(i+1)/steps, ry+rh], fill=(v,v,v), outline=(60,60,66))
    dr.text((rx, ry+rh+S(12)), "The same grey ramp — more steps become visible", font=F(FR,S(24)), fill=MUT)
    return im

# ------------------------------------------------------------------
# Shared test picture (beats 2 and 3): a small flat scene — sky, sun,
# hills, a house — simple shapes that read at panel size and reveal
# scanline by scanline.
def _scene(w, h):
    im = Image.new("RGB", (w, h), (16, 42, 86)); dr = ImageDraw.Draw(im)
    for yy in range(h):  # sky gradient
        f = yy / max(1, h)
        dr.line([0, yy, w, yy], fill=(int(24 + 90 * f), int(62 + 90 * f), int(120 + 80 * f)))
    sx, sy, sr = int(w * 0.74), int(h * 0.26), max(6, int(h * 0.13))  # sun
    dr.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 205, 84))
    ridge1 = [(x, int(h * 0.62 - 0.10 * h * math.sin(x / w * 2.4 + 0.6))) for x in range(0, w + 8, 8)]
    dr.polygon(ridge1 + [(w, h), (0, h)], fill=(44, 104, 66))
    ridge2 = [(x, int(h * 0.78 - 0.07 * h * math.sin(x / w * 3.1 + 2.2))) for x in range(0, w + 8, 8)]
    dr.polygon(ridge2 + [(w, h), (0, h)], fill=(30, 76, 46))
    hx, hy, hw, hh = int(w * 0.14), int(h * 0.66), int(w * 0.20), int(h * 0.20)  # house
    dr.rectangle([hx, hy, hx + hw, hy + hh], fill=(24, 22, 30))
    dr.polygon([(hx - 4, hy), (hx + hw // 2, hy - int(h * 0.10)), (hx + hw + 4, hy)], fill=(12, 11, 16))
    dr.rectangle([hx + hw * 0.55, hy + hh * 0.30, hx + hw * 0.78, hy + hh * 0.58], fill=(255, 190, 92))
    return im


def _glow_sprite(size, col=(255, 214, 120)):
    """Radial glow disc, RGBA, brightest at centre."""
    sp = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(sp)
    for r in range(size // 2, 0, -2):
        a = int(150 * (1 - r / (size / 2)) ** 2)
        d.ellipse([size / 2 - r, size / 2 - r, size / 2 + r, size / 2 + r],
                  fill=col + (a,))
    return sp


def _vgrad(w, h, top, bot):
    im = Image.new("RGB", (1, h))
    for yy in range(h):
        f = yy / max(1, h - 1)
        im.putpixel((0, yy), tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)))
    return im.resize((w, h))


def _fade(t, t0, t1):
    return _ss((t - t0) / max(1e-6, t1 - t0)) if t1 > t0 else (1.0 if t >= t0 else 0.0)


def _label(dr, xy, text, size, alpha, col=FG, anchor="la"):
    if alpha <= 0.01:
        return
    f = F(FB, size)
    ov = Image.new("RGBA", (int(dr.textlength(text, font=f)) + 8, size + 14), (0, 0, 0, 0))
    ImageDraw.Draw(ov).text((4, 2), text, font=f, fill=col + (int(255 * alpha),))
    return ov, xy, anchor


# ------------------------------------------------------------------
# Beat 2 — CRT cutaway (full segment length; narration UNTOUCHED).
# Stage times are SEGMENT seconds (raw ASR onset / 0.92) from
# faster-whisper small.en on audio-umbrella/beat2.mp3 (Nov 28, 2026):
# "cathode" 3.16 raw -> 3.43, "electron" 6.60 -> 7.17, "beam" 8.06 ->
# 8.76, "phosphor" 9.48 -> 10.30, S2 ends 13.94 -> 15.15, "paints
# whatever it is fed" 21.74-24.70 -> 23.63-26.85, "picture was dim"
# 27.02-28.38 -> 29.37-30.87, "discontinued." ends 32.66 -> 35.50,
# "A brilliant start" 33.38 -> 36.28.
B2_T = dict(title=3.43, gun=7.17, beam=8.76, phos=10.30, paint_end=15.15,
            repaint0=23.63, repaint1=26.85, dim0=29.37, dim1=30.87,
            off=35.50, glowup=36.28)
B2_NL = 44  # scanlines in the painted raster

_b2_cache = {}

def _b2_assets(W, H):
    key = (W, H)
    if key in _b2_cache:
        return _b2_cache[key]
    land = W > H
    if land:
        L = dict(env=(56, 140, 1224, 612), title_xy=(56, 92),
                 gun=(120, 330, 300, 420), gun_cy=375, coils=(352, 404),
                 scr=(952, 182, 1196, 568), pic=(968, 198, 1180, 552),
                 gun_lab=(110, 472), scr_lab=(1074, 582),
                 inset=(872, 656, 42), inset_lab=(926, 646),
                 title_fs=30, lab_fs=24, small_fs=18)
    else:
        # portrait: all content ends by y~845 — with MarginV 330 the
        # burned caption box can reach up to ~y858 (two-line cue)
        L = dict(env=(28, 290, 692, 770), title_xy=(36, 242),
                 gun=(56, 480, 185, 570), gun_cy=525, coils=(215, 248),
                 scr=(452, 326, 664, 734), pic=(464, 338, 652, 722),
                 gun_lab=(40, 612), scr_lab=(558, 786),
                 inset=(140, 692, 36), inset_lab=(188, 684),
                 title_fs=28, lab_fs=21, small_fs=17)
    pic = _scene(L['pic'][2] - L['pic'][0], L['pic'][3] - L['pic'][1])
    pic_hi = ImageEnhance.Brightness(pic).enhance(1.22)
    # phosphor triad tile for the inset: rows of R/G/B dot triads
    tw, th = 168, 168
    tile = Image.new("RGB", (tw, th), (8, 8, 10)); td = ImageDraw.Draw(tile)
    cols = [(255, 70, 60), (80, 255, 110), (90, 130, 255)]
    for row in range(12):
        for cix in range(18):
            cx, cy = 6 + cix * 9, 8 + row * 14
            td.ellipse([cx - 3, cy - 4, cx + 3, cy + 4], fill=cols[cix % 3])
    tile_dim = ImageEnhance.Brightness(tile).enhance(0.35)
    glow = _glow_sprite(120)
    _b2_cache[key] = (L, pic, pic_hi, tile, tile_dim, glow)
    return _b2_cache[key]


def beat2_frame(tsec, W, H):
    L, pic, pic_hi, tile, tile_dim, glow = _b2_assets(W, H)
    T = B2_T
    im = Image.new("RGB", (W, H), BG)
    # glass envelope
    env = L['env']
    glass = _vgrad(env[2] - env[0], env[3] - env[1], (26, 32, 40), (11, 12, 15))
    im.paste(glass, (env[0], env[1]))
    dr = ImageDraw.Draw(im, "RGBA")
    dr.rounded_rectangle(env, 26, outline=(122, 132, 144), width=3)
    dr.polygon([(env[0] + 30, env[3] - 26), (env[0] + 330, env[1] + 22),
                (env[0] + 470, env[1] + 22), (env[0] + 130, env[3] - 26)],
               fill=(255, 255, 255, 8))  # glass sheen
    # beam funnel shading (gun -> screen cone region)
    gx1, gy = L['gun'][2], L['gun_cy']
    scr = L['scr']
    dr.polygon([(gx1, gy), (scr[0], scr[1] + 26), (scr[0], scr[3] - 26)],
               fill=(255, 226, 140, 10))
    # screen bezel + picture area back
    dr.rounded_rectangle(scr, 14, fill=(10, 12, 13), outline=(96, 150, 168), width=3)
    px0, py0, px1, py1 = L['pic']
    pw, ph = px1 - px0, py1 - py0
    lh = ph / B2_NL
    # --- raster state ---
    if tsec < T['beam']:
        prog, mode = 0.0, "off"
    elif tsec < T['paint_end']:
        prog, mode = (tsec - T['beam']) / (T['paint_end'] - T['beam']), "paint"
    elif tsec < T['repaint0']:
        prog, mode = 1.0, "hold"
    elif tsec < T['repaint1']:
        prog, mode = (tsec - T['repaint0']) / (T['repaint1'] - T['repaint0']), "paint"
    elif tsec < T['off']:
        prog, mode = 1.0, "hold"
    else:
        prog, mode = 1.0, "dead"
    dim = 1.0 - 0.45 * _fade(tsec, T['dim0'], T['dim1'])
    if mode == "dead":  # afterglow: brief brilliance, then decay to dark
        glow_t = max(0.0, tsec - T['glowup'])
        dim = 0.55 * (1.0 + 0.9 * math.exp(-glow_t * 2.2)) * math.exp(-glow_t * 0.55)
    cur = prog * B2_NL
    band = ((tsec * B2_NL / 1.4) % B2_NL) if mode == "hold" else -10
    picd = ImageEnhance.Brightness(pic).enhance(dim) if dim != 1.0 else pic
    pich = ImageEnhance.Brightness(pic_hi).enhance(dim) if dim != 1.0 else pic_hi
    for i in range(B2_NL):
        y0i = int(py0 + i * lh); y1i = int(py0 + (i + 1) * lh) + 1
        if i < int(cur):
            src = pich if abs(i - band) <= 1 else picd
            im.paste(src.crop((0, int(i * lh), pw, int((i + 1) * lh) + 1)), (px0, y0i))
        elif i == int(cur) and mode == "paint":
            frac = cur - int(cur)
            im.paste(pich.crop((0, int(i * lh), int(pw * frac), int((i + 1) * lh) + 1)), (px0, y0i))
    dr = ImageDraw.Draw(im, "RGBA")
    # triad inset (activates with the phosphor label)
    icx, icy, ir = L['inset']
    ia = _fade(tsec, T['phos'], T['phos'] + 0.4)
    if ia > 0:
        tile_now = tile if mode in ("paint", "hold") else tile_dim
        inset_im = tile_now.resize((ir * 2, ir * 2))
        if mode in ("paint", "hold"):
            li = min(11, max(0, int((cur % B2_NL) / B2_NL * 12))) if mode == "paint" else int(band / B2_NL * 12) % 12
            band_y = int((li + 0.5) / 12 * ir * 2)
            ov = Image.new("RGBA", (ir * 2, ir * 2), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([0, band_y - 6, ir * 2, band_y + 6], fill=(255, 255, 220, 90))
            inset_im = Image.alpha_composite(inset_im.convert("RGBA"), ov).convert("RGB")
        mask = Image.new("L", (ir * 2, ir * 2), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, ir * 2, ir * 2], fill=int(255 * ia))
        im.paste(inset_im, (icx - ir, icy - ir), mask)
        dr.ellipse([icx - ir, icy - ir, icx + ir, icy + ir], outline=(120, 130, 140), width=2)
        dr.text(L['inset_lab'], "PHOSPHOR TRIADS", font=F(FR, L['small_fs']),
                fill=tuple(int(c * ia) for c in MUT) + (int(255 * ia),))
    # --- electron gun ---
    g = L['gun']
    heat = _fade(tsec, T['gun'], T['gun'] + 0.7) if mode != "dead" else max(0.0, 1 - (tsec - T['off']) * 2)
    dr.rounded_rectangle([g[0], g[1], g[0] + 70, g[3]], 8, fill=(88, 92, 102), outline=(150, 155, 165), width=2)
    for px in range(3):  # base pins
        dr.rectangle([g[0] - 14, g[1] + 14 + px * 26, g[0], g[1] + 24 + px * 26], fill=(150, 155, 165))
    cath_x = g[0] + 70
    dr.rectangle([cath_x, g[1] + 16, cath_x + 44, g[3] - 16], fill=(105, 110, 122), outline=(160, 165, 175), width=2)
    if heat > 0:  # cathode glow
        gs = int(90 * heat)
        if gs >= 4:
            im.paste(glow.resize((gs * 2, gs * 2)), (cath_x + 22 - gs, gy - gs), glow.resize((gs * 2, gs * 2)))
            dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon([(cath_x + 44, g[1] + 30), (cath_x + 44, g[3] - 30), (g[2], gy)], fill=(130, 136, 148))
    # deflection coils (copper rings around the neck)
    for ccx in L['coils']:
        for rr, wd in ((84, 7), (70, 3)):
            dr.ellipse([ccx - 15, gy - rr, ccx + 15, gy + rr], outline=(198, 118, 58), width=wd)
    # --- beam ---
    if mode in ("paint", "hold"):
        li = min(B2_NL - 1, int(cur)) if mode == "paint" else int(band)
        frac = (cur - int(cur)) if mode == "paint" else ((tsec * B2_NL / 1.4) % 1.0)
        bx = px0 + (frac if mode == "paint" else (tsec * 7.3) % 1.0) * pw
        by = py0 + (li + 0.5) * lh
        alpha = 235 if mode == "paint" else 120
        for wd, aa in ((11, 46), (5, 110), (2, alpha)):
            dr.line([g[2], gy, bx, by], fill=(255, 216, 96, aa), width=wd)
        gs = 34 if mode == "paint" else 22
        im.paste(glow.resize((gs * 2, gs * 2)), (int(bx - gs), int(by - gs)), glow.resize((gs * 2, gs * 2)))
        dr = ImageDraw.Draw(im, "RGBA")
    # --- labels (fade in on ASR onsets, then persist) ---
    labs = []
    a = _fade(tsec, T['title'], T['title'] + 0.4)
    if a > 0:
        labs.append(_label(dr, L['title_xy'], "CATHODE RAY TUBE", L['title_fs'], a, col=ACC_TXT))
    a = _fade(tsec, T['gun'], T['gun'] + 0.4)
    if a > 0:
        labs.append(_label(dr, L['gun_lab'], "ELECTRON GUN", L['lab_fs'], a))
        dr.line([L['gun_lab'][0] + 60, L['gun_lab'][1] - 6, cath_x + 10, g[3] + 8],
                fill=(200, 200, 205, int(160 * a)), width=2)
    a = _fade(tsec, T['phos'], T['phos'] + 0.4)
    if a > 0:
        labs.append(_label(dr, L['scr_lab'], "PHOSPHOR SCREEN", L['lab_fs'], a, anchor="ma"))
    for lab in labs:
        if not lab:
            continue
        ov, (lx, ly), anch = lab
        if anch == "ma":
            lx -= ov.width // 2
        im.paste(ov, (int(lx), int(ly)), ov)
    return im


# ------------------------------------------------------------------
# Beat 2 cinematic plate (Dec 17, 2026 — following the Dec 14, 2026
# Ep20 / Ep21 / Ep28 wirings): the approved proof plate
# clips/plate-crt.mp4 (1280x720, 24 fps, 10 s — a curved-glass CRT
# alone in a black room; a slow push-in resolves its sunset picture
# into scanlines and an RGB phosphor dot pattern) carries beat 2 from
# the phosphor onset (B2_T['phos'], 10.30 s) to "discontinued"
# (B2_T['off'], 35.50 s). The cutaway diagram keeps the spans the
# plate cannot show: the electron-gun / beam mechanism before the
# phosphor onset, and the beam-off afterglow close after it. (The
# archived generated alternate clips/beat2-atmospheric.mp4 — the old
# CRT B-clip — was never wired into this beat and stays unused; the
# plate takes the cinematic-lead role instead.) The plate plays
# slowed (~0.60x) so its push-in lands on the phosphor macro exactly
# as the reputation sentence closes ("...paints whatever it is fed",
# ends 26.85 s), then the macro tail (source 8.4-10.0 s) ping-pongs for
# the decline sentence; the plate dims on the same schedule the
# cutaway used for "the picture was dim" (B2_T dim0/dim1). Timed
# overlays over the plate carry the information, in the beat's own
# label style (all-caps diagram labels, sentence case lines):
#   10.30  PHOSPHOR SCREEN / Painted one scanline at a time
#          (the ASR phosphor onset; the plate's real phosphor dots
#          replace the cutaway's drawn triad inset from here on)
#   17.70  Excellent, near-perfect blacks / Excellent colour
#          (word share of sentence 3 from the 15.15 s sentence start)
#   22.00  No fixed native resolution (word share, same sentence)
#   32.50  Limited maximum resolution (word share of sentence 4)
# Frames are pulled from ffmpeg over a rawvideo pipe — PIL + stdlib
# only (this episode has no numpy), so the Mac build runs this
# unchanged. (PlateReader mirrors Ep20's, tail cache included: the
# ping-pong tail jumps back inside the cached window.)
class PlateReader:
    """Sequential frame source for one plate clip.

    The render loop asks for frames in increasing source-time order,
    so frames are streamed from an ffmpeg rawvideo pipe and only ever
    read forward. From `tail_from` seconds on, every frame read is
    also cached in memory: the plate's macro tail ping-pongs inside
    that window, and the cache serves those jumps (a pipe cannot
    rewind). Asking for a time before the stream head, outside the
    cache, restarts the pipe.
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
        _PLATES[name] = PlateReader(os.path.join(HERE, "clips", name),
                                    tail_from)
    return _PLATES[name]


B2P_PIN = B2_T['phos']    # 10.30 — plate takes over at the phosphor onset
B2P_MACRO = 26.85         # push-in completes (end of the repaint window)
B2P_POUT = B2_T['off']    # 35.50 — "discontinued": plate hands back
B2P_XF = 0.8              # crossfade at both joins (series loop-join span)
B2P_RATE = 10.0 / (B2P_MACRO - B2P_PIN)  # slowed push-in, ~0.60x


def _b2_plate_src(tsec):
    """Plate source time for segment time tsec (plate span only)."""
    if tsec <= B2P_MACRO:
        return (tsec - B2P_PIN) * B2P_RATE
    u = (tsec - B2P_MACRO) % 3.2  # ping-pong the macro tail, 8.4-10.0 s
    return 10.0 - (u if u <= 1.6 else 3.2 - u)


def _b2_band_img(W, H):
    """Soft black gradient band behind the plate overlays (mirrors
    Ep28's): landscape across the lower frame; portrait in the strip
    under the fitted plate, above the caption box's reach (~y858)."""
    if W > H:
        y0, y1, y2, y3, amax = 505, 575, 665, 710, 115
    else:
        y0, y1, y2, y3, amax = 738, 772, 828, 858, 120
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for y in range(H):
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
            dr.line([0, y, W, y], fill=(0, 0, 0, int(a * amax)))
    return im


_B2_BANDS = {}


def _b2_plate_base(tsec, W, H):
    """The CRT plate as the frame's base. Landscape: full frame.
    Portrait: the Ep20/Ep28 derivation geometry — blurred, darkened
    cover behind the plate fitted to width at y=330 (the fitted plate
    spans y 330-735, inside the cutaway's old content zone, clear of
    the persistent header above and the caption box below). The
    plate dims on the cutaway's own dim schedule."""
    fr = _plate("plate-crt.mp4", tail_from=8.4).frame(_b2_plate_src(tsec))
    dim = 1.0 - 0.45 * _fade(tsec, B2_T['dim0'], B2_T['dim1'])
    if dim != 1.0:
        fr = ImageEnhance.Brightness(fr).enhance(dim)
    if W > H:
        return fr.copy() if fr.size == (W, H) \
            else fr.resize((W, H), Image.BILINEAR)
    scale = max(W / fr.width, H / fr.height)
    bg = fr.resize((round(fr.width * scale), round(fr.height * scale)),
                   Image.BILINEAR)
    x = (bg.width - W) // 2
    y = (bg.height - H) // 2
    bg = bg.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(18))
    bg = bg.point(lambda v: int(v * 0.7))
    im = bg
    fg = fr.resize((W, round(W * fr.height / fr.width)), Image.BILINEAR)
    im.paste(fg, (0, 330))
    return im


_b2_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def _b2_text_c(im, cx, cy, text, size, bold, col, alpha):
    """Centred text with an alpha fade, pasted (the frame is RGB, so
    Ep28's masked-paste path, not alpha_composite)."""
    if alpha <= 0:
        return
    f = F(FB if bold else FR, size)
    bb = _b2_scratch.textbbox((0, 0), text, font=f)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=f,
                             fill=col + (255,))
    if alpha < 0.999:
        tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    im.paste(tmp, (int(cx - w / 2), int(cy - h / 2)), tmp)


# Overlay events over the plate: (t_in, t_out, lines) with lines as
# (text, landscape size, portrait size, bold, colour). Fades: 0.5 s
# in, 0.6 s out ending at t_out.
_B2_OVL = [
    (10.30, 15.15, [("PHOSPHOR SCREEN", 30, 28, True, FG),
                    ("Painted one scanline at a time", 22, 20, False, MUT)]),
    (17.70, 22.00, [("Excellent, near-perfect blacks · Excellent colour",
                     25, 20, True, FG)]),
    (22.00, 27.03, [("No fixed native resolution", 27, 23, True, FG)]),
    (32.50, 35.50, [("Limited maximum resolution", 27, 23, True, FG)]),
]


def _b2_plate_frame(tsec, W, H):
    im = _b2_plate_base(tsec, W, H)
    land = W > H
    alphas = []
    for (t0, t1, lines) in _B2_OVL:
        a = min(_ss((tsec - t0) / 0.5) if tsec >= t0 else 0.0,
                1.0 - _ss((tsec - (t1 - 0.6)) / 0.6) if tsec > t1 - 0.6
                else 1.0)
        alphas.append(max(0.0, a))
    band_a = max(alphas) if alphas else 0.0
    if band_a > 0:
        key = (W, H)
        if key not in _B2_BANDS:
            _B2_BANDS[key] = _b2_band_img(W, H)
        band = _B2_BANDS[key]
        if band_a < 0.999:
            band = band.copy()
            band.putalpha(band.split()[3].point(
                lambda v: int(v * band_a)))
        im.paste(band, (0, 0), band)
    cy = 608 if land else 792
    pitch = 42 if land else 40
    for (t0, t1, lines), a in zip(_B2_OVL, alphas):
        if a <= 0:
            continue
        for i, (text, sl, sp, bold, col) in enumerate(lines):
            y = cy + (i - (len(lines) - 1) / 2.0) * pitch
            _b2_text_c(im, W / 2, y, text, sl if land else sp, bold,
                       col, a)
    return im


def beat2_cine_frame(tsec, W, H):
    """Beat 2 with the cinematic plate wired in (Dec 17, 2026): the
    cutaway (beat2_frame, unchanged) outside the plate span, the
    plate between B2P_PIN and B2P_POUT, 0.8 s crossfades at both
    joins — no hard cuts."""
    if tsec < B2P_PIN:
        return beat2_frame(tsec, W, H)
    if tsec >= B2P_POUT + B2P_XF:
        return beat2_frame(tsec, W, H)
    plate = _b2_plate_frame(tsec, W, H)
    if tsec < B2P_PIN + B2P_XF:
        return Image.blend(beat2_frame(tsec, W, H), plate,
                           _ss((tsec - B2P_PIN) / B2P_XF))
    if tsec >= B2P_POUT:
        return Image.blend(plate, beat2_frame(tsec, W, H),
                           _ss((tsec - B2P_POUT) / B2P_XF))
    return plate


# ------------------------------------------------------------------
# Beat 3 — Projectors (composite: generated opener + light-path
# diagram; NEW narration, re-recorded Nov 28, 2026). Stage times are
# SEGMENT seconds (raw ASR onset / 0.92) from faster-whisper small.en
# on the new audio-umbrella/beat3.mp3: S1 (the throw) 0-5.92 raw ->
# 0-6.43, "source" 5.92 -> 6.43, "light hits" 11.10 -> 12.07, "imaging
# chip" 11.96 -> 13.00, "gates" 13.10 -> 14.24, "lens" 20.64 -> 22.43,
# "screen." 22.88 -> 24.87.
B3_T = dict(open_end=6.43, blend0=5.90, blend1=6.60, src=6.43, beam_in=12.07,
            chip=13.00, gate=14.24, gate_full=21.50, lens=22.43, screen=24.87)
B3_GEN_LAND = os.path.join(HERE, "clips",
    "media-generation-ep10-beat3-projector-0-6458f13c-ce7a-4c42-b3ed-d111b251b7b7.mp4")
B3_GEN_PORT = os.path.join(HERE, "clips", "portrait", "beat3-gen-source.mp4")

_b3_cache = {}

def _b3_assets(W, H):
    key = (W, H)
    if key in _b3_cache:
        return _b3_cache[key]
    land = W > H
    if land:
        L = dict(body=(48, 230, 520, 500), lamp=(130, 365, 30),
                 chip=(300, 295, 440, 435), lens_x=478,
                 cone=(505, 365), scr=(1020, 170, 1250, 560),
                 pic=(1032, 182, 1238, 548),
                 src_lab=(48, 545), chip_lab=(300, 545), lens_lab=(478, 246),
                 scr_lab=(1135, 585), lab_fs=23)
    else:
        # portrait: content ends by y~845 (caption box reach, MarginV 330)
        L = dict(body=(30, 262, 690, 500), lamp=(105, 381, 24),
                 chip=(250, 318, 400, 444), lens_x=560,
                 cone=(582, 381), scr=(150, 596, 570, 836),
                 pic=(162, 608, 558, 824),
                 src_lab=(36, 522), chip_lab=(240, 522), lens_lab=(560, 274),
                 scr_lab=(360, 566), lab_fs=21)
    pic = _scene(L['pic'][2] - L['pic'][0], L['pic'][3] - L['pic'][1])
    # chip gating target: scene luminance on a 12x8 grid
    small = pic.convert("L").resize((12, 8))
    target = [[small.getpixel((x, y)) / 255.0 for x in range(12)] for y in range(8)]
    glow = _glow_sprite(120)
    _b3_cache[key] = (L, pic, target, glow)
    return _b3_cache[key]


def beat3_frame(tsec, W, H, opener):
    """opener: list of generated-clip frames (PIL, this orientation)."""
    L, pic, target, glow = _b3_assets(W, H)
    T = B3_T
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im, "RGBA")
    body = L['body']
    bgrad = _vgrad(body[2] - body[0], body[3] - body[1], (30, 30, 38), (16, 16, 20))
    im.paste(bgrad, (body[0], body[1]))
    dr.rounded_rectangle(body, 18, outline=(98, 98, 110), width=3)
    dr = ImageDraw.Draw(im, "RGBA")
    lx, ly, lr = L['lamp']
    src_on = _fade(tsec, T['src'], T['src'] + 0.5)
    # beam: source -> chip (from "the light hits")
    ch = L['chip']
    beam_a = _fade(tsec, T['beam_in'], T['beam_in'] + 0.4)
    if beam_a > 0:
        for wd, aa in ((13, 40), (6, 95), (3, 170)):
            dr.line([lx + lr, ly, ch[0], ly], fill=(255, 226, 150, int(aa * beam_a)), width=wd)
    # lamp
    if src_on > 0:
        gs = int(64 * src_on)
        if gs >= 4:
            im.paste(glow.resize((gs * 2, gs * 2)), (lx - gs, ly - gs), glow.resize((gs * 2, gs * 2)))
            dr = ImageDraw.Draw(im, "RGBA")
    dr.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(70, 62, 40), outline=(200, 190, 150), width=2)
    dr.ellipse([lx - lr // 2, ly - lr // 2, lx + lr // 2, ly + lr // 2],
               fill=(255, 236, 170) if src_on > 0.5 else (150, 140, 110))
    # imaging chip: 12x8 mirror grid gating light pixel by pixel
    gate = _fade(tsec, T['gate'], T['gate_full'])
    cw = (ch[2] - ch[0]) / 12; chh = (ch[3] - ch[1]) / 8
    dr.rectangle(ch, fill=(14, 14, 18), outline=(110, 160, 190), width=2)
    for yy in range(8):
        for xx in range(12):
            lum = target[yy][xx]
            flip = ((xx * 7 + yy * 13) % 17) / 17.0  # deterministic per-cell delay
            act = gate > flip  # this mirror has started gating
            flick = 0.85 + 0.15 * math.sin(tsec * 9 + xx * 1.7 + yy * 2.3)
            if act:  # passing light: cell glows with the picture's brightness
                b = min(1.0, 0.16 + 0.98 * lum) * flick
                col = (int(235 * b), int(225 * b), int(190 * b))
            else:
                col = (38, 40, 46)
            dr.rectangle([ch[0] + xx * cw + 1.5, ch[1] + yy * chh + 1.5,
                          ch[0] + (xx + 1) * cw - 1.5, ch[1] + (yy + 1) * chh - 1.5],
                         fill=col)
            if act and lum < 0.15 and gate > 0.25 and (xx + yy) % 3 == 0:
                # dumped light: faint ray angled down to the absorber
                dr.line([ch[0] + (xx + 0.5) * cw, ch[1] + (yy + 1) * chh,
                         ch[0] + (xx + 0.5) * cw - 8, ch[3] + 26],
                        fill=(255, 226, 150, 40), width=2)
    dr.rectangle([ch[0], ch[3] + 24, ch[2], ch[3] + 32], fill=(30, 26, 22))  # absorber bar
    # lens
    lens_x = L['lens_x']
    dr.ellipse([lens_x - 16, ly - 62, lens_x + 16, ly + 62], fill=(70, 110, 130, 120),
               outline=(150, 200, 220), width=2)
    # cone to the screen + picture (from "lens" / "screen")
    scr = L['scr']
    cone_a = _fade(tsec, T['lens'], T['lens'] + 0.5)
    if cone_a > 0:
        cx0, cy0 = L['cone']
        if W > H:  # landscape: screen is a vertical surface to the right
            pts = [(cx0, cy0), (scr[0], scr[1] + 14), (scr[0], scr[3] - 14)]
        else:      # portrait: screen is a horizontal surface below
            pts = [(cx0, cy0), (scr[0], scr[1]), (scr[2], scr[1])]
        dr.polygon(pts, fill=(255, 240, 200, int(30 * cone_a)))
    dr.rounded_rectangle(scr, 10, fill=(26, 26, 30), outline=(140, 140, 148), width=3)
    pic_a = _fade(tsec, T['screen'], T['screen'] + 1.3)
    if pic_a > 0:
        p = pic if pic_a >= 1 else ImageEnhance.Brightness(pic).enhance(pic_a)
        im.paste(p, (L['pic'][0], L['pic'][1]))
        dr = ImageDraw.Draw(im, "RGBA")
    # labels
    for (xy, txt, ton, anch) in (
            (L['src_lab'], "LIGHT SOURCE", T['src'], "la"),
            (L['chip_lab'], "IMAGING CHIP", T['chip'], "la"),
            (L['lens_lab'], "LENS", T['lens'], "ma"),
            (L['scr_lab'], "SCREEN", T['screen'], "ma")):
        a = _fade(tsec, ton, ton + 0.4)
        lab = _label(dr, xy, txt, L['lab_fs'], a)
        if lab:
            ov, (ox, oy), anch2 = lab
            if anch == "ma":
                ox -= ov.width // 2
            im.paste(ov, (int(ox), int(oy)), ov)
    # generated opener on top, crossfading out into the diagram
    if tsec < T['blend1'] and opener:
        fi = min(len(opener) - 1, int(tsec * 30))
        op = opener[fi]
        if tsec <= T['blend0']:
            im = op.copy()
        else:
            f = _ss((tsec - T['blend0']) / (T['blend1'] - T['blend0']))
            im = Image.blend(op, im, f)
    return im


def _extract_opener(src, W, H, seconds):
    # EP10_SCRATCH may point at a roomier scratch dir (the VM's /tmp is
    # a small tmpfs); frames are loaded into memory and the dir removed.
    d = tempfile.mkdtemp(prefix="ep10-opener-", dir=os.environ.get("EP10_SCRATCH") or None)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf",
                    f"fps=30,scale={W}:{H}", "-frames:v", str(int(seconds * 30) + 2),
                    os.path.join(d, "%03d.png")], check=True)
    frames = []
    for name in sorted(os.listdir(d)):
        if name.endswith(".png"):
            fr = Image.open(os.path.join(d, name)).convert("RGB")
            fr.load()
            frames.append(fr)
    for name in os.listdir(d):
        os.remove(os.path.join(d, name))
    os.rmdir(d)
    return frames

# ---- Beat 5: the pattern — no free lunch (redesign, Nov 26, 2026) ----
# Bar levels are qualitative and follow the episode's own claims:
#   CRT       BLACKS .95 — beat 2 "excellent, near-perfect blacks", beat 5
#             "won on blacks"; BRIGHTNESS .30 — beat 2 "the picture was dim";
#             SIZE .12 — beat 5 "lost on size"; VALUE .30 — modest.
#   PROJECTOR SIZE .98 — beat 5 "win on size"; BLACKS .30 / BRIGHTNESS .35 —
#             beat 5 "fight the room light"; VALUE .45 — beat 3: price
#             swings with chip and source.
#   SCREENS   .60/.65/.55/.60 — beat 5 "split the difference"; beat 4:
#             variants trade deeper blacks against brightness and cost.
ATTRS = ["BLACKS", "BRIGHTNESS", "SIZE", "VALUE"]
ATTR_COLS = [(255,128,0), (90,200,255), (90,220,120), (240,200,80)]
TECHS5 = [("CRT", (0.95, 0.30, 0.12, 0.30)),
          ("PROJECTOR", (0.30, 0.35, 0.98, 0.45)),
          ("SCREENS", (0.60, 0.65, 0.55, 0.60))]
CARD_BG = (23, 23, 29); CARD_BD = (80, 80, 94)
TRACK_BG = (26, 26, 33); TRACK_BD = (98, 98, 112)

def _blend(c, toward, f):
    return tuple(int(round(c[i] + (toward[i] - c[i]) * f)) for i in range(3))

def _eo(u):
    u = min(1.0, max(0.0, u)); return 1 - (1 - u) ** 3

def _ss(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)

def _track(keys, t):
    """Piecewise smoothstep interpolation over (time, value) keyframes."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1: return v0 + (v1 - v0) * _ss((t - t0) / (t1 - t0))
    return keys[-1][1]

# Activation starts as fractions of the beat-5 segment, from the word share
# of the narration sentences (see panels.py): the CRT line lands ~0.39,
# projectors ~0.49, screens ~0.58; the closing lines run from ~0.68.
_ACT = [0.395, 0.495, 0.585]
_BRIGHT_KEYS = [
    [(0.0, 0.9), (0.395, 0.9), (0.425, 1.0), (0.495, 1.0), (0.525, 0.45),
     (0.685, 0.45), (0.715, 1.0)],                                    # CRT
    [(0.0, 0.9), (0.395, 0.9), (0.425, 0.45), (0.495, 0.45), (0.525, 1.0),
     (0.585, 1.0), (0.615, 0.45), (0.685, 0.45), (0.715, 1.0)],       # PROJECTOR
    [(0.0, 0.9), (0.395, 0.9), (0.425, 0.45), (0.585, 0.45),
     (0.615, 1.0)],                                                  # SCREENS
]
_WASH_KEYS = [(0.50, 0.0), (0.545, 1.0), (0.575, 1.0), (0.625, 0.0)]

def beat5(t, W, H):
    """t = fraction of the beat-5 segment (0..1)."""
    t = min(1.0, max(0.0, t))
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    land = W > H
    if land:
        cx0, cw = 48, W - 96; top, ch, gap = 168, 158, 16
        tech_fs, attr_fs = 29, 20
        tech_x, lab_x, trk_x = cx0 + 24, cx0 + 234, cx0 + 410
        trk_w = cx0 + cw - 24 - trk_x
        row0, pitch, bar_h = 15, 32, 22
    else:
        # portrait: cards must end by ~y=1110 — the burned-in captions
        # occupy the bottom ~150 px and must not touch the SCREENS card
        cx0, cw = 30, W - 60; top, ch, gap = 200, 288, 24
        tech_fs, attr_fs = 33, 21
        tech_x, lab_x, trk_x = cx0 + 24, cx0 + 24, cx0 + 186
        trk_w = cx0 + cw - 24 - trk_x
        row0, pitch, bar_h = 78, 48, 30
    card_fade = _ss(t / 0.06)
    wash_a = _track(_WASH_KEYS, t) if t >= _WASH_KEYS[0][0] else 0.0
    for i, (name, vals) in enumerate(TECHS5):
        cy = top + i * (ch + gap)
        bright = _track(_BRIGHT_KEYS[i], t)
        def C(col, base=BG):
            return _blend(base, _blend(col, BG, 1 - bright), card_fade)
        dr.rounded_rectangle([cx0, cy, cx0 + cw, cy + ch], 18,
                             fill=C(CARD_BG), outline=C(CARD_BD), width=2)
        ftech = F(FB, tech_fs)
        if land:
            tb = dr.textbbox((0, 0), name, font=ftech)
            dr.text((tech_x, cy + (ch - (tb[3] - tb[1])) / 2 - tb[1]), name,
                    font=ftech, fill=C(ACC_TXT))
            rows_y = cy + row0
        else:
            dr.text((tech_x, cy + 20), name, font=ftech, fill=C(ACC_TXT))
            rows_y = cy + row0
        for j, attr in enumerate(ATTRS):
            by = rows_y + j * pitch
            # attribute rows establish one at a time while the narration
            # names the four things (~0.15..0.36 of the segment)
            ra = _ss((t - (0.15 + 0.055 * j)) / 0.045)
            if ra <= 0: continue
            def R(col):
                return _blend(C(col), C(CARD_BG), 1 - ra)
            fat = F(FB, attr_fs)
            tb = dr.textbbox((0, 0), attr, font=fat)
            dr.text((lab_x, by + (bar_h - (tb[3] - tb[1])) / 2 - tb[1]), attr,
                    font=fat, fill=R(FG))
            dr.rounded_rectangle([trk_x, by, trk_x + trk_w, by + bar_h],
                                 bar_h // 2, fill=R(TRACK_BG),
                                 outline=R(TRACK_BD), width=2)
            p = _eo((t - (_ACT[i] + 0.012 * j)) / 0.075)
            if p > 0:
                fw = min(trk_w, max(bar_h, trk_w * vals[j] * p))
                dr.rounded_rectangle([trk_x, by, trk_x + fw, by + bar_h],
                                     min(bar_h // 2, (int(fw) - 2) // 2),
                                     fill=R(ATTR_COLS[j]))
        if i == 1 and wash_a > 0:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rounded_rectangle(
                [cx0, cy, cx0 + cw, cy + ch], 18,
                fill=(255, 240, 205, int(34 * wash_a)))
            im.paste(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"), (0, 0))
            dr = ImageDraw.Draw(im)
    return im

def render_seg(fn, W, H, out, seconds):
    """Render fn (t = fraction of segment) at 30 fps for the full segment
    length (+0.4 s headroom; the build trims to the narration), piping raw
    frames to ffmpeg so no frame files pile up."""
    n = int(round((seconds + 0.4) * 30))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                          "-i", "-", "-an", "-c:v", "libx264",
                          "-pix_fmt", "yuv420p", "-r", "30", out],
                         stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(fn(k / (30.0 * seconds), W, H).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode != 0: raise RuntimeError(f"ffmpeg failed for {out}")
    print("clip", out, f"{n} frames")

def _seg_dur(audio, atempo=0.92):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", audio],
                         capture_output=True, text=True)
    return float(out.stdout.strip()) / atempo

if __name__=="__main__":
    os.makedirs(os.path.join(HERE,"clips","portrait"), exist_ok=True)
    want = sys.argv[1:] or ["1", "2", "3", "5"]
    if "1" in want:
        render(beat1, 1280, 720, os.path.join(HERE,"clips","beat1.mp4"))
        render(beat1, 720, 1280, os.path.join(HERE,"clips","portrait","beat1.mp4"))
    if "2" in want:
        seg2 = _seg_dur(os.path.join(HERE,"audio-umbrella","beat2.mp3"))
        render_seg(lambda t, W, H: beat2_cine_frame(t * seg2, W, H), 1280, 720,
                   os.path.join(HERE,"clips","beat2.mp4"), seg2)
        render_seg(lambda t, W, H: beat2_cine_frame(t * seg2, W, H), 720, 1280,
                   os.path.join(HERE,"clips","portrait","beat2.mp4"), seg2)
    if "3" in want:
        seg3 = _seg_dur(os.path.join(HERE,"audio-umbrella","beat3.mp3"))
        for (W, H, gen, out) in (
                (1280, 720, B3_GEN_LAND, os.path.join(HERE,"clips","beat3.mp4")),
                (720, 1280, B3_GEN_PORT, os.path.join(HERE,"clips","portrait","beat3.mp4"))):
            opener = _extract_opener(gen, W, H, B3_T['blend1'] + 0.2)
            render_seg(lambda t, W, H, op=opener: beat3_frame(t * seg3, W, H, op),
                       W, H, out, seg3)
    if "5" in want:
        seg = _seg_dur(os.path.join(HERE,"audio-umbrella","beat5.mp3"))
        render_seg(beat5,1280,720, os.path.join(HERE,"clips","beat5.mp4"), seg)
        render_seg(beat5,720,1280, os.path.join(HERE,"clips","portrait","beat5.mp4"), seg)
