#!/usr/bin/env python3
"""Animated programmatic clips for Episode 6 — Dynamic Range (beats 1-6).

Visual standard (owner feedback, Nov 25, 2026): the visual must depict the
concept with the diagram itself ANIMATED — parameters changing, curves
being traced, values updating. NO Ken Burns drift/zoom of stills. All
on-screen text is rendered here with PIL (programmatic, re-renderable per
language); nothing is baked into generated clips.

Standard-12 pass (Nov 27, 2026 — no progressive reveal): every beat's page
is COMPLETE and readable from frame 1 in both orientations; the only
motion besides the genuine demonstrations (whose live readouts are
state, not withheld content) was a narration highlight ring — retired
series-wide Nov 28, 2026 (owner: it too often fell out of sync with the
narration and confused more than it helped). The sentence windows now
drive only the demonstrations. Audit of the old timed appearances:
  beat1 — gradient bar was masked by a 2.5 s left-to-right reveal, and
          the closing bracket + caption appeared only at 22.6 s: both
          now present from frame 1. The stops counter / Light-x readout
          / phase line are the demonstration itself (the narration counts
          stops) and stay narration-synced.
  beat2 — scene ramp had the same 2.5 s reveal mask (removed); the
          display ramp was withheld until 6.4 s behind a placeholder
          line (now shown from frame 1 in its identity state, then the
          squeeze morph — the beat's demonstration — plays); the
          "DYNAMIC RANGE COMPRESSION" term line and the crushed /
          compressed / clipped zone labels appeared at 16.9 s / 19.7 s
          (now present from frame 1; the closing "Done well" line still
          swaps in as emphasis when the narration reaches it).
  beat3 — the four gamma curves traced in sequence and each legend label
          appeared only when its trace finished; the Vin/Vout readout
          appeared at 6 s. Now: all curves + full legend + formula from
          frame 1; a marker sweeps the gamma=2.2 curve with live
          Vin -> Vout readouts during the "raise the power" sentence
          and parks at the endpoint (the Ep16 PQ-sweep pattern).
  beat4 — nothing was withheld (labels, captions, both wedges always
          drawn); the bit-depth cycle was free-running on the 10 s loop.
          It is now narration-timed: 8 bits until the "spends the
          limited bits" sentence, morphing to 4 bits across it, holding
          4 while the narration says the shadows fall apart.
  beat5 — the BT.1886 identification text existed only while gamma sat
          at 2.4 (4-8.5 s of each loop). Now the BT.1886 block (incl.
          "gamma = 2.4") is present from frame 1; the gamma morph is
          narration-timed (1.0 -> 2.2 across the "transfer function of
          the SDR world" sentence, -> 2.4 across the BT.1886 sentence)
          and parks at 2.4 — no return morph, no loop.
  beat6 — nothing static was withheld; the tone-mapping morph was
          free-running and reversed at 8 s for loop continuity. It is
          now narration-timed (starts on the "maps a scene" sentence,
          completes by the end of the "preserve the detail" sentence)
          and parks in the tone-mapped state; the headroom bar and the
          "detail kept" readout follow it and park at 100%.
All beats render at 30 fps at FULL segment length (segment = narration /
0.92, + 0.5 s headroom) so the build never loops them.
A representative still per beat is saved to stills/ (from the animation).
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
STILLS = os.path.join(HERE, "stills")
CLIPS = os.path.join(HERE, "clips")
os.makedirs(STILLS, exist_ok=True)
os.makedirs(CLIPS, exist_ok=True)
W, H = 1280, 720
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
    return pts[-1] if pts else None


# ---- segment lengths + narration-sentence windows (narration timing) ----
import panels  # noqa: E402  (NARR = the spoken text the timings derive from)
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
    """(start, end) per narration sentence, word-share of the segment —
    the same timing basis as the burned-in captions."""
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
# The counting content is SHOWN — an animated stops ruler 0->15 where
# each stop doubles the light readout, synced to the narration cues
# (1 stop 8.9s, 2 stops 11.5s, 10 stops 13.7s, sunset 14+ at 15.9s, the
# gap 22.6s). Standard 12: the gradient bar and the closing bracket +
# caption are present from frame 1; the counter, marker and phase line
# are the demonstration and stay narration-synced.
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
        return "Dynamic range = brightest ÷ darkest", MUT
    if t < 8.9:
        return "For light, we count it in stops", MUT
    if t < 13.7:
        return "One stop = a doubling of light", ACC_TXT
    if t < 15.9:
        return "Ten stops ≈ a thousand times the light", ACC_TXT
    if t < 22.6:
        return "A sunset scene: fourteen stops — or more", ACC_TXT
    return "The gap between the brightest and the darkest", FG


def frame1(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    s = stops_at(t)
    val = int(round(2.0 ** s))
    slab = "14+" if s >= 13.5 else f"{int(round(s))}"
    dr.text((90, 168), f"{slab} STOPS", font=F(FB, 64), fill=FG)
    lab = f"Light × {val:,}"
    tw = dr.textlength(lab, font=F(FB, 64))
    dr.text((1190 - tw, 168), lab, font=F(FB, 64), fill=ACC_TXT)
    txt, col = phase1(t)
    tw = dr.textlength(txt, font=F(FB, 31))
    dr.text(((W - tw) / 2, 262), txt, font=F(FB, 31), fill=col)
    # gradient bar: brightness doubles per stop (log ramp + fine detail),
    # whole from frame 1 (standard 12 — the old 2.5 s reveal is gone)
    x0, x1, by0, by1 = 90, 1190, 336, 406
    w = x1 - x0
    xs = np.linspace(0, 15, w)
    det = 0.30 * np.sin(xs * 7.0) * np.sin(xs * 2.3) + 0.18 * np.sin(xs * 40.0)
    bright = (2.0 ** (xs + det - 15.0)) ** (1 / 1.8)
    seg = (np.clip(bright, 0, 1) * 255).astype(np.uint8)
    rgb = np.stack([np.clip(seg * 1.06, 0, 255), seg,
                    np.clip(seg * 0.94, 0, 255)], -1).astype(np.uint8)
    strip = np.repeat(rgb[None, :, :], by1 - by0, axis=0)
    im.paste(Image.fromarray(strip), (x0, by0))
    dr.rectangle([x0, by0, x1, by1], outline=(90, 90, 98), width=3)
    # ruler axis + ticks 0..15; the zone past 14 is shaded (sunset headroom)
    ay = 452
    sx = lambda v: x0 + (x1 - x0) * v / 15.0
    dr.rectangle([sx(14), by0, sx(15), by1], outline=ACC, width=3)
    dr.line([x0, ay, x1, ay], fill=AXIS, width=3)
    for i in range(16):
        xx = sx(i)
        hot = i <= s
        dr.line([xx, ay - 12, xx, ay + 12], fill=ACC if hot else AXIS, width=3)
        lt = str(i) if i < 15 else "15"
        ltw = dr.textlength(lt, font=F(FR, 23))
        dr.text((xx - ltw / 2, ay + 20), lt, font=F(FR, 23),
                fill=ACC_TXT if hot else MUT)
    dr.text((sx(14) - 16, by0 - 34), "14+", font=F(FB, 26), fill=ACC_TXT)
    # moving marker at the current stop count
    mx = sx(s)
    dr.line([mx, by0 - 8, mx, ay + 12], fill=ACC, width=4)
    dr.polygon([(mx - 11, by0 - 26), (mx + 11, by0 - 26), (mx, by0 - 8)],
               fill=ACC)
    # the gap bracket + its caption: present from frame 1 (standard 12)
    by = 540
    dr.line([sx(0), by, sx(14), by], fill=FG, width=3)
    dr.line([sx(0), by - 10, sx(0), by + 10], fill=FG, width=3)
    dr.line([sx(14), by - 10, sx(14), by + 10], fill=FG, width=3)
    bt = "That gap is the range everything else has to fit"
    btw = dr.textlength(bt, font=F(FR, 27))
    dr.text(((W - btw) / 2, by + 22), bt, font=F(FR, 27), fill=MUT)
    return im


# ---------------------------------------------------------------- beat 2
# The 14->8 stops squeeze is SHOWN — a 14-stop scene ramp, then the same
# ramp squeezed into 8 stops on the display (squeeze narration-tuned:
# from 11.7s, "compression" named 16.9s, badly/well 19.7s/24.5s).
# Standard 12: both ramps, the term line and the zone labels are present
# from frame 1; the squeeze morph is the demonstration.
def squeeze_at(t):
    """(lo, m): display stop = clamp((scene stop - lo) * m, 0, 8)."""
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
    x0, x1 = 90, 1190
    w = x1 - x0
    dr.text((x0, 140), "SCENE — 14 STOPS CAPTURED", font=F(FB, 27), fill=FG)
    scene = _ramp(w, 130, lambda sd: sd * 8.0 / 14.0)
    im.paste(scene, (x0, 174))
    dr.rectangle([x0, 174, x1, 304], outline=(90, 90, 98), width=3)
    for i in range(0, 15, 2):
        xx = x0 + w * i / 14
        dr.line([xx, 304, xx, 316], fill=AXIS, width=2)
        dr.text((xx - 8, 320), str(i), font=F(FR, 20), fill=MUT)
    # term line from frame 1; the closing line swaps in as emphasis when
    # the narration reaches it (final sentence window)
    if t >= WIN[2][7][0]:
        mt = "Done well: everything survives — just closer together"
        tw = dr.textlength(mt, font=F(FB, 26))
        dr.text(((W - tw) / 2, 356), mt, font=F(FB, 26), fill=FG)
    else:
        mt = "DYNAMIC RANGE COMPRESSION"
        tw = dr.textlength(mt, font=F(FB, 26))
        dr.text(((W - tw) / 2, 356), mt, font=F(FB, 26), fill=ACC_TXT)
    dr.text((x0, 396), "SDR DISPLAY — 8 STOPS", font=F(FB, 27), fill=FG)
    lo, m = squeeze_at(t)
    disp = _ramp(w, 130, lambda sd: np.clip((sd - lo) * m, 0, 8))
    im.paste(disp, (x0, 428))
    dr.rectangle([x0, 428, x1, 558], outline=(90, 90, 98), width=3)
    for i in range(0, 9, 2):
        xx = x0 + w * i / 8
        dr.line([xx, 558, xx, 570], fill=AXIS, width=2)
        dr.text((xx - 8, 574), str(i), font=F(FR, 20), fill=MUT)
    # zone labels: present from frame 1 (standard 12) — they annotate the
    # fixed scene-stop ranges the squeeze acts on
    bx = lambda sv: x0 + w * sv / 14.0
    dr.line([bx(0), 616, bx(2.5), 616], fill=RED, width=5)
    dr.text((x0, 628), "SHADOWS CRUSHED", font=F(FB, 23), fill=RED)
    dr.text((x0, 656), "→ flat black", font=F(FR, 23), fill=RED)
    ct = "MID-TONES COMPRESSED"
    tw = dr.textlength(ct, font=F(FB, 23))
    dr.line([bx(2.5), 616, bx(11.5), 616], fill=ACC, width=5)
    dr.text(((W - tw) / 2, 628), ct, font=F(FB, 23), fill=ACC_TXT)
    dr.line([bx(11.5), 616, bx(14), 616], fill=RED, width=5)
    ht = "HIGHLIGHTS CLIPPED"
    tw = dr.textlength(ht, font=F(FB, 23))
    dr.text((x1 - tw, 628), ht, font=F(FB, 23), fill=RED)
    ht2 = "→ flat white"
    tw = dr.textlength(ht2, font=F(FR, 23))
    dr.text((x1 - tw, 656), ht2, font=F(FR, 23), fill=RED)
    return im


# ---------------------------------------------------------------- beat 3
# All four curves + the full legend + the formula are present from
# frame 1 (standard 12 — the old sequential trace withheld them). The
# demonstration is the marker sweeping the gamma=2.2 curve with live
# Vin/Vout readouts during the "raise the power" sentence, then parked
# at the endpoint with its final readout (Ep16 PQ-sweep pattern).
def frame3(t):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 150, 80, 950, 600
    plot_frame(dr, x0, y0, x1, y1)
    dr.text((x0, y1 + 18), "0", font=F(FR, 24), fill=MUT)
    dr.text((x0 + (x1 - x0) / 2 - 14, y1 + 18), "0.5", font=F(FR, 24), fill=MUT)
    dr.text((x1 - 30, y1 + 18), "1.0", font=F(FR, 24), fill=MUT)
    dr.text((x1 + 14, y1 + 14), "Vin", font=F(FB, 30), fill=FG)
    dr.text((x0 - 8, y0 - 46), "Vout", font=F(FB, 30), fill=FG)
    curves = [
        (lambda v: v, GREY, "γ = 1.0"),
        (lambda v: v ** (1 / 2.2), CYAN, "Encode 1/2.2"),
        (lambda v: v ** 2.2, ACC, "γ = 2.2"),
        (lambda v: v ** 2.4, RED, "γ = 2.4"),
    ]
    ly = 120
    for fn, col, lab in curves:
        trace(dr, x0, y0, x1, y1, fn, 1.0, col)
        dr.line([985, ly + 13, 1025, ly + 13], fill=col, width=6)
        dr.text((1037, ly), lab, font=F(FB, 25), fill=FG)
        ly += 52
    # marker sweep during sentence 4 ("Raise the power..."), then parked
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
        dr.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(255, 255, 255),
                   outline=ACC, width=3)
        dr.text((995, 380), f"Vin  = {vin:.2f}", font=F(FB, 29), fill=FG)
        dr.text((995, 428), f"Vout = {vout:.2f}", font=F(FB, 29), fill=ACC_TXT)
    dr.text((150, 668), "Vout = A · Vin^γ", font=F(FB, 30), fill=MUT)
    return im


# ---------------------------------------------------------------- beat 4
# Nothing was withheld here; the change is timing. The bit-depth dip is
# narration-timed: 8 bits until the "spends the limited bits" sentence,
# morphing to 4 bits across it, holding 4 bits while the narration says
# the shadows fall apart into bands. The wedges re-quantize live — the
# demonstration itself.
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
    dr.text((90, 56), f"BIT DEPTH: {b} bits — {levels} levels", font=F(FB, 36), fill=FG)
    w = 1100
    xs = np.linspace(0, 1, w)
    q = (levels - 1)
    # Ramp model: x = code fraction c in BOTH bars; the pixel written is the
    # display-faithful value — the pixel whose displayed light (pixel^2.2)
    # equals the light that code represents under that encoding.
    #   LINEAR: code c represents light c     -> pixel = cq ** (1/2.2)
    #           (perceptual mid-grey, light ~0.184, sits at c ~ 0.18)
    #   GAMMA:  code c represents light c^2.2 -> pixel = cq
    #           (perceptual mid-grey sits at c ~ 0.46-0.50)
    cq = np.floor(xs * q) / q
    lin_disp = cq ** (1 / 2.2)
    gam_disp = cq
    for (yy, disp, lab, cap) in (
            (215, lin_disp, "LINEAR ENCODING", "Equal steps in light — shadows crush together"),
            (460, gam_disp, "GAMMA ENCODING", "Equal steps in perception — shadows stay apart")):
        dr.text((90, yy - 44), lab, font=F(FB, 28), fill=ACC if "GAMMA" in lab else FG)
        strip = np.repeat((disp * 255).astype(np.uint8)[None, :], 120, axis=0)
        im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (90, yy))
        dr.rectangle([90, yy, 90 + w, yy + 120], outline=(90, 90, 98), width=3)
        dr.text((90, yy + 134), cap, font=F(FR, 25), fill=MUT)
    return im


# ---------------------------------------------------------------- beat 5
# The BT.1886 block is present from frame 1 (standard 12 — it used to
# exist only while gamma sat at 2.4). The gamma morph is the
# demonstration, narration-timed: 1.0 held through the opening sentence,
# -> 2.2 across "Gamma is the transfer function of the SDR world",
# -> 2.4 across the BT.1886 sentence, then parked at 2.4. The readout
# is live state; the static block already states gamma = 2.4.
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
    x0, y0, x1, y1 = 130, 90, 720, 540
    plot_frame(dr, x0, y0, x1, y1)
    trace(dr, x0, y0, x1, y1, lambda v: v, 1.0, (110, 110, 118), wd=3)
    trace(dr, x0, y0, x1, y1, lambda v: v ** g, 1.0, ACC, wd=7)
    dr.text((x1 + 14, y1 - 12), "Vin", font=F(FR, 24), fill=MUT)
    dr.text((x0 - 4, y0 - 42), "Vout", font=F(FB, 28), fill=FG)
    dr.text((790, 150), f"γ = {g:.2f}", font=F(FB, 64), fill=FG)
    dr.text((790, 250), "BT.1886", font=F(FB, 54), fill=ACC_TXT)
    dr.text((790, 322), "The SDR display reference", font=F(FR, 29), fill=FG)
    dr.text((790, 366), "A pure power law, γ = 2.4 —", font=F(FR, 29), fill=MUT)
    dr.text((790, 404), "the old CRT response, kept", font=F(FR, 29), fill=MUT)
    dr.text((790, 442), "as standard", font=F(FR, 29), fill=MUT)
    xs = np.linspace(0, 1, 1000)
    grad = (xs ** g * 255).astype(np.uint8)
    strip = np.repeat(grad[None, :], 90, axis=0)
    im.paste(Image.fromarray(np.stack([strip] * 3, -1)), (130, 590))
    dr.rectangle([130, 590, 1130, 680], outline=(90, 90, 98), width=3)
    dr.text((130, 548), "The same encoded ramp, decoded live:", font=F(FR, 25), fill=MUT)
    return im


# ---------------------------------------------------------------- beat 6
def filmic(L):
    x = L / 16.0
    return np.clip(x * (2.6 * x + 0.4) / (x * (2.6 * x + 1.4) + 0.4) * 1.15, 0, 1)


def filmic_norm(x):
    g = x * (2.6 * x + 0.4) / (x * (2.6 * x + 1.4) + 0.4)
    return np.clip(g / (3.0 / 4.4), 0, 1)


def s_at(t):
    """Tone-mapping blend, narration-timed: linear+clip through the
    opening sentence, morphing across the 'maps a scene' and 'goal'
    sentences, parked tone-mapped for the headroom sentence."""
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
    w = 1140
    x = np.linspace(0, 1, w)
    L = 16.0 ** x
    detail = 1.0 + 0.10 * np.sin(x * 220) * np.sin(x * 37)
    v = np.clip((1 - s) * np.clip(L * detail / 10.0, 0, 1) + s * filmic(L * detail), 0, 1)
    r = np.clip(v * 1.05, 0, 1)
    gg = v
    bb = np.clip(v * 0.92 + v ** 3 * 0.10, 0, 1)
    rgb = (np.stack([r, gg, bb], -1) * 255).astype(np.uint8)
    strip = np.repeat(rgb[None, :, :], 190, axis=0)
    im.paste(Image.fromarray(strip), (70, 110))
    dr.rectangle([70, 110, 1210, 300], outline=(90, 90, 98), width=3)
    if s < 0.5:
        dr.text((70, 56), "LINEAR + CLIP — highlights slam to white", font=F(FB, 33), fill=RED)
    else:
        dr.text((70, 56), "TONE MAPPED — highlights roll off gently", font=F(FB, 33), fill=ACC_TXT)
    # curve plot, bottom-left
    x0, y0, x1, y1 = 90, 400, 600, 660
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
    dr.text((90, 676), "The mapping curve, reshaping live", font=F(FR, 24), fill=MUT)
    # headroom readout, bottom-right
    dr.text((680, 420), "HIGHLIGHT HEADROOM", font=F(FB, 30), fill=FG)
    dr.rectangle([680, 478, 1210, 524], outline=(90, 90, 98), width=3)
    fillw = int((1210 - 680 - 8) * s)
    if fillw > 0:
        dr.rectangle([684, 482, 684 + fillw, 520], fill=ACC)
    pct = int(round(s * 100))
    dr.text((680, 544), f"Highlight detail kept: {pct}%", font=F(FB, 30),
            fill=ACC_TXT if s >= 0.5 else MUT)
    dr.text((680, 596), "Detail + color appearance preserved,", font=F(FR, 27), fill=MUT)
    dr.text((680, 632), "not just numbers squeezed to fit", font=F(FR, 27), fill=MUT)
    return im


FRAMES = {1: frame1, 2: frame2, 3: frame3, 4: frame4, 5: frame5, 6: frame6}
# Full segment length (+ 0.5 s headroom) so the build never loops a clip.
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
    still_t = 0.7 * DURS[beat]
    for k in range(int(FPS * DURS[beat])):
        t = k / FPS
        im = fn(t)
        if abs(t - still_t) < 1 / FPS:
            im.save(os.path.join(STILLS, f"beat{beat}.png"))
        proc.stdin.write(im.tobytes())
    proc.stdin.close()
    proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed for beat {beat}"
    print("animated clip", out, f"{DURS[beat]:.2f}s")
print("ALL ANIMATED CLIPS DONE")
