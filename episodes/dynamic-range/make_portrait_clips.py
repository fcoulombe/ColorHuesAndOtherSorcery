#!/usr/bin/env python3
"""Portrait-native animated clips for Episode 6 — beats 1-6 (720x1280).

Portrait design (owner correction, Nov 25, 2026): no persistent panel —
after a brief topic header (added by build.py), the beat's visual fills
the portrait frame. So the programmatic diagrams are re-laid-out natively
for 720x1280 here, with the same animations and timings as the landscape
versions in make_clips.py (parameters changing, values updating; no
Ken Burns). Output: clips/portrait/beatN.mp4, 30 fps.

Standard-12 pass (Nov 27, 2026 — no progressive reveal), mirroring
make_clips.py: every page complete/readable from frame 1; demonstrations keep their motion with live
readouts as state. (The narration highlight ring that used to follow
the sentence windows was retired series-wide Nov 28, 2026.) Per beat: beat1 gradient-bar reveal mask removed and
the gap bracket + caption present from frame 1 (the stops counter is
the demonstration); beat2 scene reveal mask removed, display ramp shown
from frame 1 in its identity state, term line and zone labels present
from frame 1 (squeeze morph is the demonstration); beat3 all curves +
full legend + formula from frame 1, marker sweep with Vin/Vout readout
during the "raise the power" sentence, parked after; beat4 bit-depth
dip narration-timed (8 bits -> 4 across the "spends the limited bits"
sentence, held while shadows "fall apart"); beat5 BT.1886 block present
from frame 1, gamma morph narration-timed to 2.4 and parked (no loop
return); beat6 tone-mapping morph narration-timed and parked in the
tone-mapped state. All beats render at full segment length (+ 0.5 s
headroom) so the build never loops them.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips", "portrait")
os.makedirs(CLIPS, exist_ok=True)
W, H = 720, 1280
FPS = 30
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (170, 170, 165)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
RED = (255, 70, 60)
CYAN = (90, 200, 255)
GREY = (150, 150, 158)
GRID = (45, 45, 52)
AXIS = (110, 110, 118)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def plot_frame(dr, x0, y0, x1, y1):
    for i in range(1, 5):
        gx = x0 + (x1 - x0) * i / 5
        gy = y0 + (y1 - y0) * i / 5
        dr.line([gx, y0, gx, y1], fill=GRID, width=1)
        dr.line([x0, gy, x1, gy], fill=GRID, width=1)
    dr.line([x0, y1, x1, y1], fill=AXIS, width=3)
    dr.line([x0, y0, x0, y1], fill=AXIS, width=3)
    dr.rectangle([x0, y0, x1, y1], outline=(70, 70, 78), width=2)


def trace(dr, x0, y0, x1, y1, fn, prog, col, wd=5):
    n = max(2, int(220 * prog))
    xs = np.linspace(0, 1, n)
    pts = [(x0 + v * (x1 - x0), y1 - fn(v) * (y1 - y0)) for v in xs]
    if len(pts) > 1:
        dr.line(pts, fill=col, width=wd)


# ---- segment lengths + narration-sentence windows (narration timing) ----
import panels  # noqa: E402
ATEMPO = 0.92


def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 8)}


def _sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def windows(beat):
    ss = _sentences(panels.NARR[beat - 1])
    total = sum(len(s.split()) for s in ss)
    out, t = [], 0.0
    for s in ss:
        d = SEG_DUR[beat] * len(s.split()) / total
        out.append((t, t + d))
        t += d
    return out


WIN = {b: windows(b) for b in range(1, 7)}


def active(beat, t):
    for i, (a, b) in enumerate(WIN[beat]):
        if a <= t < b:
            return i
    return len(WIN[beat]) - 1


# ---------------------------------------------------------------- beat 1
# Same stops-counter animation as landscape make_clips.frame1,
# re-laid-out natively for 720x1280; bar + bracket whole from frame 1.
def stops_at(t):
    if t < 8.9:
        return 0.0
    if t < 11.46:
        return ease((t - 8.9) / 2.56)
    if t < 13.68:
        return 1.0 + ease((t - 11.46) / 2.22)
    if t < 15.9:
        return 2.0 + 8.0 * ease((t - 13.68) / 2.22)
    if t < 19.0:
        return 10.0 + 4.6 * ease((t - 15.9) / 3.1)
    return 14.6


def phase1(t):
    if t < 5.9:
        return ["Dynamic range =", "brightest ÷ darkest"]
    if t < 8.9:
        return ["For light, we count", "it in stops"]
    if t < 13.7:
        return ["One stop = a doubling", "of light"]
    if t < 15.9:
        return ["Ten stops ≈ a thousand", "times the light"]
    if t < 22.6:
        return ["A sunset scene: fourteen", "stops — or more"]
    return ["The gap between the", "brightest and the darkest"]


def _wrap2(dr, lines, y, font, col):
    for ln in lines:
        tw = dr.textlength(ln, font=font)
        dr.text(((W - tw) / 2, y), ln, font=font, fill=col)
        y += font.size + 10
    return y


def frame1(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    s = stops_at(t)
    val = int(round(2.0 ** s))
    slab = "14+" if s >= 13.5 else f"{int(round(s))}"
    lab = f"{slab} STOPS"
    tw = dr.textlength(lab, font=F(FB, 60))
    dr.text(((W - tw) / 2, 250), lab, font=F(FB, 60), fill=FG)
    lab = f"Light × {val:,}"
    tw = dr.textlength(lab, font=F(FB, 60))
    dr.text(((W - tw) / 2, 330), lab, font=F(FB, 60), fill=ACC_TXT)
    col = ACC_TXT if 8.9 <= t < 22.6 else (FG if t >= 22.6 else MUT)
    _wrap2(dr, phase1(t), 440, F(FB, 31), col)
    x0, x1, by0, by1 = 40, 680, 580, 660
    w = x1 - x0
    xs = np.linspace(0, 15, w)
    det = 0.30 * np.sin(xs * 7.0) * np.sin(xs * 2.3) + 0.18 * np.sin(xs * 40.0)
    bright = (2.0 ** (xs + det - 15.0)) ** (1 / 1.8)
    seg = (np.clip(bright, 0, 1) * 255).astype(np.uint8)
    rgb = np.stack([np.clip(seg * 1.06, 0, 255), seg,
                    np.clip(seg * 0.94, 0, 255)], -1).astype(np.uint8)
    im.paste(Image.fromarray(np.repeat(rgb[None, :, :], by1 - by0, axis=0)),
             (x0, by0))
    dr.rectangle([x0, by0, x1, by1], outline=(90, 90, 98), width=3)
    ay = 706
    sx = lambda v: x0 + (x1 - x0) * v / 15.0
    dr.rectangle([sx(14), by0, sx(15), by1], outline=ACC, width=3)
    dr.line([x0, ay, x1, ay], fill=AXIS, width=3)
    for i in range(16):
        xx = sx(i)
        hot = i <= s
        dr.line([xx, ay - 10, xx, ay + 10], fill=ACC if hot else AXIS, width=3)
        lt = str(i)
        ltw = dr.textlength(lt, font=F(FR, 18))
        dr.text((xx - ltw / 2, ay + 16), lt, font=F(FR, 18),
                fill=ACC_TXT if hot else MUT)
    dr.text((sx(14) - 14, by0 - 32), "14+", font=F(FB, 24), fill=ACC_TXT)
    mx = sx(s)
    dr.line([mx, by0 - 8, mx, ay + 10], fill=ACC, width=4)
    dr.polygon([(mx - 10, by0 - 24), (mx + 10, by0 - 24), (mx, by0 - 8)],
               fill=ACC)
    # gap bracket + caption from frame 1 (standard 12)
    by = 800
    dr.line([sx(0), by, sx(14), by], fill=FG, width=3)
    dr.line([sx(0), by - 9, sx(0), by + 9], fill=FG, width=3)
    dr.line([sx(14), by - 9, sx(14), by + 9], fill=FG, width=3)
    _wrap2(dr, ["That gap is the range", "everything else has to fit"],
           by + 20, F(FR, 26), MUT)
    return im


# ---------------------------------------------------------------- beat 2
# Same 14->8 squeeze demonstration as landscape make_clips.frame2,
# re-laid-out natively for 720x1280; everything readable from frame 1.
def squeeze_at(t):
    if t < 11.7:
        return 0.0, 1.0
    if t < 15.0:
        u = ease((t - 11.7) / 3.3)
        return 0.0, 1.0 - u * (1.0 - 8.0 / 14.0)
    if t < 19.7:
        u = ease((t - 15.0) / 4.7)
        return 2.5 * u, 8.0 / 14.0 + u * (0.889 - 8.0 / 14.0)
    return 2.5, 0.889


def _ramp(w, hgt, stops_fn):
    xs = np.linspace(0, 14, w)
    det = 0.30 * np.sin(xs * 7.0) * np.sin(xs * 2.3) + 0.18 * np.sin(xs * 40.0)
    d = stops_fn(xs + det)
    bright = (2.0 ** (d - 8.0)) ** (1 / 1.8)
    seg = (np.clip(bright, 0, 1) * 255).astype(np.uint8)
    rgb = np.stack([np.clip(seg * 1.06, 0, 255), seg,
                    np.clip(seg * 0.94, 0, 255)], -1).astype(np.uint8)
    return Image.fromarray(np.repeat(rgb[None, :, :], hgt, axis=0))


def frame2(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    x0, x1 = 40, 680
    w = x1 - x0
    dr.text((x0, 246), "SCENE — 14 STOPS CAPTURED", font=F(FB, 27), fill=FG)
    scene = _ramp(w, 170, lambda sd: sd * 8.0 / 14.0)
    im.paste(scene, (x0, 282))
    dr.rectangle([x0, 282, x1, 452], outline=(90, 90, 98), width=3)
    for i in range(0, 15, 2):
        xx = x0 + w * i / 14
        dr.line([xx, 452, xx, 464], fill=AXIS, width=2)
        dr.text((xx - 8, 468), str(i), font=F(FR, 20), fill=MUT)
    if t >= WIN[2][7][0]:
        _wrap2(dr, ["Done well: everything survives —", "just closer together"],
               516, F(FB, 27), FG)
    else:
        mt = "DYNAMIC RANGE COMPRESSION"
        tw = dr.textlength(mt, font=F(FB, 25))
        dr.text(((W - tw) / 2, 530), mt, font=F(FB, 25), fill=ACC_TXT)
    dr.text((x0, 616), "SDR DISPLAY — 8 STOPS", font=F(FB, 27), fill=FG)
    lo, m = squeeze_at(t)
    disp = _ramp(w, 170, lambda sd: np.clip((sd - lo) * m, 0, 8))
    im.paste(disp, (x0, 652))
    dr.rectangle([x0, 652, x1, 822], outline=(90, 90, 98), width=3)
    for i in range(0, 9, 2):
        xx = x0 + w * i / 8
        dr.line([xx, 822, xx, 834], fill=AXIS, width=2)
        dr.text((xx - 8, 838), str(i), font=F(FR, 20), fill=MUT)
    # zone labels from frame 1 (standard 12)
    dr.text((x0, 906), "▼ Shadows crushed → flat black", font=F(FB, 25),
            fill=RED)
    dr.text((x0, 950), "Mid-tones compressed", font=F(FB, 25), fill=ACC_TXT)
    dr.text((x0, 994), "▲ Highlights clipped → flat white", font=F(FB, 25),
            fill=RED)
    return im


# ---------------------------------------------------------------- beat 3
def frame3(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 56, 210, 664, 760
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((x0 - 4, y0 - 48), "Vout", font=F(FB, 30), fill=FG)
    dr.text((x0, y1 + 16), "0", font=F(FR, 23), fill=MUT)
    dr.text((x0 + (x1 - x0) / 2 - 14, y1 + 16), "0.5", font=F(FR, 23), fill=MUT)
    dr.text((x1 - 58, y1 + 16), "1.0  Vin", font=F(FB, 24), fill=FG)
    curves = [
        (lambda v: v, GREY, "γ = 1.0 (linear)"),
        (lambda v: v ** (1 / 2.2), CYAN, "Encode γ 1/2.2"),
        (lambda v: v ** 2.2, ACC, "γ = 2.2"),
        (lambda v: v ** 2.4, RED, "γ = 2.4"),
    ]
    pos = [(56, 836), (392, 836), (56, 892), (392, 892)]
    for (fn, col, lab), (lx, ly) in zip(curves, pos):
        trace(dr, x0, y0, x1, y1, fn, 1.0, col)
        dr.line([lx, ly + 12, lx + 34, ly + 12], fill=col, width=6)
        dr.text((lx + 44, ly), lab, font=F(FB, 24), fill=FG)
    idx = active(3, t)
    w0, w1 = WIN[3][3]
    if idx == 3:
        u = ease((t - w0) / (w1 - w0))
    elif idx > 3:
        u = 1.0
    else:
        u = None
    if u is not None:
        vin = u
        vout = vin ** 2.2
        mx = x0 + vin * (x1 - x0)
        my = y1 - vout * (y1 - y0)
        dr.line([mx, my, mx, y1], fill=(120, 120, 128), width=2)
        dr.line([x0, my, mx, my], fill=(120, 120, 128), width=2)
        dr.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=(255, 255, 255),
                   outline=ACC, width=3)
        dr.text((56, 972), f"Vin  = {vin:.2f}", font=F(FB, 34), fill=FG)
        dr.text((56, 1024), f"Vout = {vout:.2f}", font=F(FB, 34), fill=ACC_TXT)
    dr.text((56, 1140), "Vout = A · Vin^γ", font=F(FB, 32), fill=MUT)
    return im


# ---------------------------------------------------------------- beat 4
def bits_at(t):
    a, b = WIN[4][6]
    if t < a:
        return 8
    if t > b:
        return 4
    return int(round(8 - 4 * ease((t - a) / (b - a))))


def frame4(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    b = bits_at(t)
    levels = 2 ** b
    dr.text((56, 110), f"BIT DEPTH: {b} bits", font=F(FB, 40), fill=FG)
    dr.text((56, 162), f"{levels} levels", font=F(FB, 32), fill=MUT)
    w = 608
    xs = np.linspace(0, 1, w)
    q = levels - 1
    # Ramp model (same as make_clips.py frame4): x = code fraction c in BOTH
    # bars; pixel = display-faithful light (the pixel whose displayed light,
    # pixel^2.2, equals the light the code represents under that encoding).
    #   LINEAR: code c represents light c     -> pixel = cq ** (1/2.2)
    #           (perceptual mid-grey, light ~0.184, sits at c ~ 0.18)
    #   GAMMA:  code c represents light c^2.2 -> pixel = cq
    #           (perceptual mid-grey sits at c ~ 0.46-0.50)
    cq = np.floor(xs * q) / q
    lin_disp = cq ** (1 / 2.2)
    gam_disp = cq
    for (yy, disp, lab, cap, col) in (
            (330, lin_disp, "LINEAR ENCODING", "equal steps in light —\nshadows crush together", FG),
            (760, gam_disp, "GAMMA ENCODING", "equal steps in perception —\nshadows stay apart", ACC)):
        dr.text((56, yy - 46), lab, font=F(FB, 29), fill=col)
        strip = np.repeat((disp * 255).astype(np.uint8)[None, :], 230, axis=0)
        im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (56, yy))
        dr.rectangle([56, yy, 56 + w, yy + 230], outline=(90, 90, 98), width=3)
        dr.multiline_text((56, yy + 248), cap, font=F(FR, 26), fill=MUT, spacing=6)
    dr.text((56, 1170), "Gamma spends bits where eyes notice", font=F(FB, 27), fill=ACC_TXT)
    return im


# ---------------------------------------------------------------- beat 5
def gamma_at(t):
    w = WIN[5]
    if t < w[1][0]:
        return 1.0
    if t < w[1][1]:
        return 1.0 + 1.2 * ease((t - w[1][0]) / (w[1][1] - w[1][0]))
    if t < w[2][1]:
        return 2.2 + 0.2 * ease((t - w[2][0]) / (w[2][1] - w[2][0]))
    return 2.4


def frame5(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    g = gamma_at(t)
    x0, y0, x1, y1 = 56, 180, 664, 700
    plot_frame(dr, x0, y0, x1, y1)
    trace(dr, x0, y0, x1, y1, lambda v: v, 1.0, (110, 110, 118), wd=3)
    trace(dr, x0, y0, x1, y1, lambda v: v ** g, 1.0, ACC, wd=7)
    dr.text((x0 - 4, y0 - 46), "Vout", font=F(FB, 29), fill=FG)
    dr.text((x1 - 52, y1 + 14), "Vin", font=F(FR, 24), fill=MUT)
    dr.text((56, 790), f"γ = {g:.2f}", font=F(FB, 76), fill=FG)
    dr.text((56, 906), "BT.1886", font=F(FB, 58), fill=ACC_TXT)
    dr.text((56, 982), "The SDR display reference", font=F(FR, 30), fill=FG)
    dr.text((56, 1026), "A pure power law, γ = 2.4 — the old CRT", font=F(FR, 28), fill=MUT)
    dr.text((56, 1064), "response, kept as standard", font=F(FR, 28), fill=MUT)
    dr.text((56, 1128), "The same encoded ramp, decoded live:", font=F(FR, 25), fill=MUT)
    xs = np.linspace(0, 1, 608)
    grad = (xs ** g * 255).astype(np.uint8)
    strip = np.repeat(grad[None, :], 84, axis=0)
    im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (56, 1170))
    dr.rectangle([56, 1170, 664, 1254], outline=(90, 90, 98), width=3)
    return im


# ---------------------------------------------------------------- beat 6
def filmic(L):
    x = L / 16.0
    return np.clip(x * (2.6 * x + 0.4) / (x * (2.6 * x + 1.4) + 0.4) * 1.15, 0, 1)


def filmic_norm(x):
    g = x * (2.6 * x + 0.4) / (x * (2.6 * x + 1.4) + 0.4)
    return np.clip(g / (3.0 / 4.4), 0, 1)


def s_at(t):
    a, b = WIN[6][1][0], WIN[6][3][1]
    if t < a:
        return 0.0
    if t > b:
        return 1.0
    return ease((t - a) / (b - a))


def frame6(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    s = s_at(t)
    if s < 0.5:
        dr.text((40, 84), "LINEAR + CLIP", font=F(FB, 36), fill=RED)
        dr.text((40, 132), "Highlights slam to white", font=F(FR, 28), fill=MUT)
    else:
        dr.text((40, 84), "TONE MAPPED", font=F(FB, 36), fill=ACC_TXT)
        dr.text((40, 132), "Highlights roll off gently", font=F(FR, 28), fill=MUT)
    w = 640
    x = np.linspace(0, 1, w)
    L = 16.0 ** x
    detail = 1.0 + 0.10 * np.sin(x * 220) * np.sin(x * 37)
    v = np.clip((1 - s) * np.clip(L * detail / 10.0, 0, 1) + s * filmic(L * detail), 0, 1)
    r = np.clip(v * 1.05, 0, 1)
    bb = np.clip(v * 0.92 + v ** 3 * 0.10, 0, 1)
    rgb = (np.stack([r, v, bb], -1) * 255).astype(np.uint8)
    strip = np.repeat(rgb[None, :, :], 300, axis=0)
    im.paste(Image.fromarray(strip), (40, 190))
    dr.rectangle([40, 190, 680, 490], outline=(90, 90, 98), width=3)
    x0, y0, x1, y1 = 56, 570, 664, 880
    plot_frame(dr, x0, y0, x1, y1)
    xs = np.linspace(0, 1, 200)
    cur = (1 - s) * np.minimum(1.6 * xs, 1.0) + s * filmic_norm(xs)
    pts = [(x0 + vx * (x1 - x0), y1 - vy * (y1 - y0)) for vx, vy in zip(xs, cur)]
    dr.line(pts, fill=ACC, width=5)
    hx = 0.85
    hy = float((1 - s) * min(1.6 * hx, 1.0) + s * filmic_norm(np.array([hx]))[0])
    mx = x0 + hx * (x1 - x0)
    my = y1 - hy * (y1 - y0)
    dr.line([mx, my, mx, y1], fill=(120, 120, 128), width=2)
    dr.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(255, 255, 255), outline=ACC, width=3)
    dr.text((56, 896), "The mapping curve, reshaping live", font=F(FR, 25), fill=MUT)
    dr.text((56, 972), "HIGHLIGHT HEADROOM", font=F(FB, 31), fill=FG)
    dr.rectangle([56, 1024, 664, 1074], outline=(90, 90, 98), width=3)
    fillw = int((664 - 56 - 8) * s)
    if fillw > 0:
        dr.rectangle([60, 1028, 60 + fillw, 1070], fill=ACC)
    pct = int(round(s * 100))
    dr.text((56, 1094), f"Highlight detail kept: {pct}%", font=F(FB, 31),
            fill=ACC_TXT if s >= 0.5 else MUT)
    dr.text((56, 1152), "Detail + color appearance preserved,", font=F(FR, 26), fill=MUT)
    dr.text((56, 1188), "not just numbers squeezed to fit", font=F(FR, 26), fill=MUT)
    return im


FRAMES = {1: frame1, 2: frame2, 3: frame3, 4: frame4, 5: frame5, 6: frame6}
DURS = {b: SEG_DUR[b] + 0.5 for b in FRAMES}
ONLY = {int(a) for a in sys.argv[1:]} or set(FRAMES)
for beat, fn in FRAMES.items():
    if beat not in ONLY:
        continue
    out = os.path.join(CLIPS, f"beat{beat}.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", out],
        stdin=subprocess.PIPE)
    for k in range(int(FPS * DURS[beat])):
        im = fn(k / FPS)
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed for portrait beat {beat}"
    print("portrait clip", out, f"{DURS[beat]:.2f}s")
print("ALL PORTRAIT CLIPS DONE")
