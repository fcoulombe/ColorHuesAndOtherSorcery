#!/usr/bin/env python3
"""Animated clips for Episode 4 — v2 visual standard (owner feedback).

Beats 1/3/4/5: programmatic animated diagrams from anim.py (the diagram
itself changes — no zoompan). Beats 2/6: the generated clips (real motion)
kept as the base visual, with programmatic overlays drawn per frame
(B2: LMS balance bars shifting with the light; B6: recap labels appearing
per model). Frames at 15 fps, encoded at 30 fps, 10 s, 1280x720.
Portrait natives live in make_portrait_clips.py.

Beat 1 exception (Nov 28, 2026): render_beat1() renders the full segment
length at 30 fps — eye scene, 0.8 s crossfade, then the sweep — so the
build no longer loops a 10 s clip ~3x over the beat.

Beat 3 exception (Nov 28, 2026): make_beat3.render_beat3() renders the
full segment length at 30 fps — generated 1930s lab + plotting scenes,
0.8 s crossfades, then the chromaticity diagram with a single locus
trace — so the build no longer loops a 10 s clip ~3.8x over the beat.

Beat 4 exception (Nov 28, 2026): render_beat4() renders the full
segment length at 30 fps — mixing page, 0.8 s crossfade on the ASR
onset of "But", then the rebuilt flaw page (a labelled ruler: equal
XYZ steps re-plotted by their real CIELAB Delta E, straightening on
"stretching the space...") — so the build no longer loops a 10 s clip
~3.4x over the beat, and the loop-join crossfades that ghosted the
chromaticity diagram through the old flaw page are gone.

Beat 5 exception (Nov 28, 2026): render_beat5() renders the full
segment length at 30 fps — the fan-guide sequence (anim.draw_b5) plays
exactly once, then the SETTLED FAN HOLDS to the end of the beat. The
old 10 s clip looped ~3.2x across the 31.57 s segment, and the last
loop join at ~28 s re-opened the deck and re-ran the counter
(50 -> ~950) under the closing narration. draw_b5 is clamped for
t >= 8.5 s (ease() saturates; the counter pins at 2,390), so the held
tail is the identical settled frame, drawn once and reused.

Beat 2 exception (Nov 28, 2026): render_gen(2) renders at true 30 fps
(GEN_FPS below) — base frames extracted and overlay states computed at
30 Hz, no frame doubling — because the beat's LMS colour-temperature
animation (overlay_b2's warm/cool sinusoid + LMS balance bars) visibly
stepped at the 15 fps house rate: measured 149 real frame changes in
the old clip's 299 transitions (~15 unique fps in a 30 fps container).
Beat 6 keeps the 15 fps path. 30 unique is the ceiling that survives
the build: build_umbrella.loop_fc conforms every clip with fps=30 and
segments encode -r 30, so a 60 fps source would be dropped to 30.
"""
import math
import os
import subprocess

from PIL import Image, ImageDraw, ImageFilter

import anim
from anim import F, FB, FR, FG, MUT, ACC, LCOL, MCOL, SCOL

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
W, H, FPS, N = 1280, 720, 15, 150

GEN = {
    2: "media-generation-ep4-beat2-adaptation-0-6f4c35b1-7190-45a3-b1d7-c6838695e36e.mp4",
    6: "media-generation-ep4-beat6-prism-0-7c001453-73d8-4d42-9a2f-3fdcbf0aab6a.mp4",
}

# Per-beat render rate for the generated beats (Nov 28, 2026): beat 2's
# LMS colour-temperature overlay must change on every output frame, so
# it renders at true 30 fps; any beat not listed keeps the house FPS.
GEN_FPS = {2: 30}


def encode(fd, out, ext="png", framerate=None):
    subprocess.run(["ffmpeg", "-y", "-v", "error",
                    "-framerate", str(framerate or FPS),
                    "-i", os.path.join(fd, f"%03d.{ext}"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out)


def render_diagram(idx, fn, Wd=W, Hd=H, clipdir=CLIPS, framesroot=FRAMES):
    fd = os.path.join(framesroot, f"beat{idx}")
    os.makedirs(fd, exist_ok=True)
    for k in range(N):
        fn(Wd, Hd, k / FPS).save(os.path.join(fd, f"{k:03d}.png"))
    encode(fd, os.path.join(clipdir, f"beat{idx}.mp4"))


# Beat-1 scene switch (segment-time seconds): the crossfade is centred on
# the ASR onset of "One peaks at long wavelengths" (raw 13.88 s in
# audio-umbrella/beat1.mp3 / atempo 0.92 = 15.09 s) — the narration's turn
# from the eye/cones to wavelength peaks. ASR: faster-whisper small.en,
# word timestamps, Nov 28, 2026.
B1_SWITCH = 15.09


def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True)
    return float(out.stdout.strip())


def render_beat1(Wd=W, Hd=H, clipdir=CLIPS, framesroot=FRAMES):
    """Beat 1 at full segment length, true 30 fps (visual standards 6+10):
    eye scene -> 0.8 s crossfade -> wavelength sweep (anim.draw_b1_v2).
    Length = the beat-1 segment duration + 0.3 s, so build_umbrella's
    loop_fc takes its passthrough path and the segment's -t trim sets the
    exact end."""
    total = _dur(os.path.join(HERE, "audio-umbrella", "beat1.mp3")) / 0.92 + 0.3
    fd = os.path.join(framesroot, "beat1v2")
    os.makedirs(fd, exist_ok=True)
    n = int(math.ceil(total * 30))
    for k in range(n):
        anim.draw_b1_v2(Wd, Hd, k / 30.0, B1_SWITCH).save(
            os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(clipdir, "beat1.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{total:.2f}s")


# Beat-4 page turns (segment-time seconds; ASR: faster-whisper
# small.en word timestamps on audio-umbrella/beat4.mp3, raw / atempo
# 0.92, Nov 28, 2026): the crossfade is centred on "But" (raw 10.92),
# the perceived row slides out on "do" of "do not look like equal
# steps" (raw 16.78), the fix line appears on "So" of "So later
# models, CIELUV and CIELAB..." (raw 19.84), and the straightening
# runs on "stretching the space until distances matched perception"
# (raw 27.72).
B4_SWITCH = 11.87
B4_EYE = 18.24
B4_FIXLABEL = 21.57
B4_FIX = 30.13


def render_beat4(Wd=W, Hd=H, clipdir=CLIPS, framesroot=FRAMES):
    """Beat 4 at full segment length, true 30 fps (visual standards
    6+10): mixing page -> 0.8 s crossfade -> ruler flaw page
    (anim.draw_b4_v2). Length = the beat-4 segment duration + 0.3 s,
    so build_umbrella's loop_fc takes its passthrough path and the
    segment's -t trim sets the exact end."""
    total = _dur(os.path.join(HERE, "audio-umbrella", "beat4.mp3")) / 0.92 + 0.3
    fd = os.path.join(framesroot, "beat4v2")
    os.makedirs(fd, exist_ok=True)
    n = int(math.ceil(total * 30))
    for k in range(n):
        anim.draw_b4_v2(Wd, Hd, k / 30.0, B4_SWITCH, B4_EYE, B4_FIXLABEL,
                        B4_FIX).save(os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(clipdir, "beat4.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{total:.2f}s")


# Beat-5 settle point: the last fan page lands at ~7.8 s and the
# counter completes at 8.5 s; from B5_SETTLE on, draw_b5 returns the
# identical settled frame (verified pixel-equal at 9.5 / 25.0 / 31.8 s
# in both orientations, Nov 28, 2026).
B5_SETTLE = 9.5


def render_beat5(Wd=W, Hd=H, clipdir=CLIPS, framesroot=FRAMES):
    """Beat 5 at full segment length, true 30 fps (visual standards
    6+10): fan-guide sequence (anim.draw_b5) plays exactly once —
    closed deck, 10 pages peel, counter completes at 2,390 at 8.5 s —
    then the SETTLED FAN HOLDS for the rest of the beat. Length = the
    beat-5 segment duration + 0.3 s, so build_umbrella's loop_fc takes
    its passthrough path and the segment's -t trim sets the exact end.
    Frames from B5_SETTLE on reuse the one settled frame."""
    total = _dur(os.path.join(HERE, "audio-umbrella", "beat5.mp3")) / 0.92 + 0.3
    fd = os.path.join(framesroot, "beat5v2")
    os.makedirs(fd, exist_ok=True)
    n = int(math.ceil(total * 30))
    settled = None
    for k in range(n):
        t = k / 30.0
        if t >= B5_SETTLE:
            if settled is None:
                settled = anim.draw_b5(Wd, Hd, B5_SETTLE)
            settled.save(os.path.join(fd, f"{k:03d}.png"))
        else:
            anim.draw_b5(Wd, Hd, t).save(os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(clipdir, "beat5.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{total:.2f}s")


def gen_frames(idx, fps=FPS):
    # A non-house rate gets its own cache dir so the 15 fps and 30 fps
    # extractions of the same source never mix.
    name = f"gen{idx}" if fps == FPS else f"gen{idx}_{fps}fps"
    fd = os.path.join(FRAMES, name)
    os.makedirs(fd, exist_ok=True)
    if not os.path.exists(os.path.join(fd, "001.png")):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                        os.path.join(HERE, "gen", GEN[idx]),
                        "-vf", f"fps={fps},scale={W}:{H}", os.path.join(fd, "%03d.png")],
                       check=True)
    return fd


def overlay_b2(im, t, Wd, Hd):
    """LMS balance bars shifting as the room light changes."""
    import math
    dr = ImageDraw.Draw(im, "RGBA")
    land = Wd > Hd
    if not land and t >= 5.0:
        # portrait: the CVD panel occupies the lower frame — drawing the
        # balance panel too made them overlap (QA grab, Nov 26 completion)
        return draw_cvd_panel(im, Wd, Hd)
    u = 0.5 + 0.5 * math.sin(t * 0.9)
    vals = [0.55 + 0.4 * u, 0.62, 0.95 - 0.4 * u]  # L warms, S cools
    pw = 430 if land else 560
    ph = 168 if land else 190
    x0 = 28 if land else 80
    y0 = Hd - ph - 24
    dr.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 14, fill=(8, 8, 12, 185))
    dr.text((x0 + 20, y0 + 12), "LMS balance — the eye rescales",
            font=F(FB, 22 if land else 26), fill=(245, 245, 245, 255))
    warm = u > 0.5
    dr.text((x0 + 20, y0 + 44), "Warm light" if warm else "Cool light",
            font=F(FR, 21 if land else 24), fill=(255, 180, 90, 255) if warm else (140, 190, 255, 255))
    for i, (v, col, name) in enumerate(zip(vals, (LCOL, MCOL, SCOL), "LMS")):
        yy = y0 + 78 + i * 30
        dr.text((x0 + 20, yy - 4), name, font=F(FB, 22), fill=col + (255,))
        bw = pw - 130
        dr.rectangle([x0 + 56, yy, x0 + 56 + bw, yy + 20], outline=(120, 120, 130, 255), width=2)
        dr.rectangle([x0 + 56, yy, x0 + 56 + max(3, bw * v), yy + 20], fill=col + (255,))
    dr.text((x0 + pw - 205, y0 + 44), "Paper stays white", font=F(FR, 20), fill=(220, 220, 220, 255))
    if t >= 5.0:
        draw_cvd_panel(im, Wd, Hd)
    return im


CVD = [
    ("protanopia", "L cone defective", 0,
     ((0.567, 0.433, 0.0), (0.558, 0.442, 0.0), (0.0, 0.242, 0.758))),
    ("deuteranopia", "M cone defective", 1,
     ((0.625, 0.375, 0.0), (0.7, 0.3, 0.0), (0.0, 0.3, 0.7))),
    ("tritanopia", "S cone defective", 2,
     ((0.95, 0.05, 0.0), (0.0, 0.433, 0.567), (0.0, 0.475, 0.525))),
]


def _sim(col, m):
    return tuple(max(0, min(255, int(round(sum(a * b for a, b in zip(col, row))))))
                 for row in m)


def draw_cvd_panel(im, Wd, Hd):
    """Beat 2 second half (QA delta): color blindness — the defective cone
    greyed out + a simulated CVD rendering of the swatch palette."""
    import diagrams as _D
    dr = ImageDraw.Draw(im, "RGBA")
    land = Wd > Hd
    if land:
        x0, y0, x1, y1 = 648, 300, 1252, 700
    else:
        x0, y0, x1, y1 = 30, 836, 690, 1250
    dr.rounded_rectangle([x0, y0, x1, y1], 14, fill=(8, 8, 12, 205))
    dr.text((x0 + 20, y0 + 12), "COLOR BLINDNESS — ONE CONE TYPE DEFECTIVE",
            font=F(FB, 19 if land else 22), fill=(255, 120, 110, 255))
    cols = (LCOL, MCOL, SCOL)
    sw = _D.SWATCH_COLORS[:5]
    rh = 104 if land else 118
    for i, (name, note, bad, mat) in enumerate(CVD):
        yy = y0 + 52 + i * rh
        for j, (ln, cc) in enumerate(zip("LMS", cols)):
            cx = x0 + 22 + j * 40
            if j == bad:
                dr.ellipse([cx, yy, cx + 30, yy + 30], fill=(110, 110, 115, 255))
                dr.line([cx + 4, yy + 4, cx + 26, yy + 26], fill=(255, 70, 60, 255), width=4)
                dr.line([cx + 26, yy + 4, cx + 4, yy + 26], fill=(255, 70, 60, 255), width=4)
            else:
                dr.ellipse([cx, yy, cx + 30, yy + 30], fill=cc + (255,))
            dr.text((cx + 8, yy + 34), ln, font=F(FB, 18), fill=(230, 230, 230, 255))
        dr.text((x0 + 150, yy + 2), name, font=F(FB, 23), fill=(245, 245, 245, 255))
        dr.text((x0 + 150, yy + 32), note, font=F(FR, 19), fill=(180, 180, 180, 255))
        # normal vs simulated swatches
        sx = x0 + 150
        sy = yy + 62
        chip = 30 if land else 34
        for k, c in enumerate(sw):
            dr.rectangle([sx + k * (chip + 5), sy, sx + k * (chip + 5) + chip, sy + 20],
                         fill=c + (255,))
            sc = _sim(c, mat)
            dr.rectangle([sx + k * (chip + 5), sy + 24, sx + k * (chip + 5) + chip, sy + 44],
                         fill=sc + (255,))
        dr.text((sx + 5 * (chip + 5) + 8, sy), "Seen as →", font=F(FR, 18),
                fill=(200, 200, 200, 255))
    return im


_MINI = {}


def _mini(kind, w, h):
    key = (kind, w, h)
    if key not in _MINI:
        import diagrams as _D
        if kind == "xyz":
            _MINI[key] = _D.chromaticity(w, h)
        elif kind == "pantone":
            _MINI[key] = _D.swatch_fan(w, h)
        else:  # lms mini cone curves on dark bg
            img = Image.new("RGB", (w, h), (16, 16, 20))
            dr = ImageDraw.Draw(img)
            import numpy as _np
            lam = _np.linspace(380, 700, 200)
            for c, sd, col in ((565, 55, LCOL), (535, 46, MCOL), (445, 34, SCOL)):
                resp = _np.exp(-0.5 * ((lam - c) / sd) ** 2)
                pts = [(8 + (l - 380) / 320 * (w - 16), h - 10 - v * (h - 24))
                       for l, v in zip(lam, resp)]
                dr.line(pts, fill=col, width=3)
            _MINI[key] = img
    return _MINI[key]


def overlay_b6(im, t, Wd, Hd):
    """Beat 6 recap (QA delta): three-part visual tying each philosophy to
    its model — eye/LMS curves, math/XYZ shoehorn, ink/Pantone fan —
    appearing in narration order over the prism clip."""
    dr = ImageDraw.Draw(im, "RGBA")
    land = Wd > Hd
    items = [(1.2, "lms", "EYE — LMS", "Color as biology", (90, 140, 255)),
             (3.8, "xyz", "MATH — XYZ", "Color as mathematics", ACC),
             (6.4, "pantone", "INK — PANTONE", "Color as a physical standard",
              (230, 110, 180))]
    for i, (t0, kind, name, note, col) in enumerate(items):
        if t < t0:
            continue
        if land:
            x0 = 28 + i * 412
            y0 = 446
            pw, ph = 388, 246
            im.paste(_mini(kind, pw - 24, 150), (x0 + 12, y0 + 12))
            dr = ImageDraw.Draw(im, "RGBA")
            dr.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 12,
                                 outline=col + (255,), width=3)
            dr.rectangle([x0, y0 + 168, x0 + pw, y0 + 176], fill=col + (255,))
            dr.text((x0 + 16, y0 + 184), name, font=F(FB, 25), fill=(245, 245, 245, 255))
            dr.text((x0 + 16, y0 + 216), note, font=F(FR, 21), fill=(200, 200, 200, 255))
        else:
            x0, pw = 36, 648
            y0 = 856 + i * 138
            ph = 126
            im.paste(_mini(kind, 190, ph - 16), (x0 + 8, y0 + 8))
            dr = ImageDraw.Draw(im, "RGBA")
            dr.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 12,
                                 outline=col + (255,), width=3)
            dr.text((x0 + 214, y0 + 26), name, font=F(FB, 27), fill=(245, 245, 245, 255))
            dr.text((x0 + 214, y0 + 66), note, font=F(FR, 23), fill=(200, 200, 200, 255))
    return im


def render_gen(idx, Wd=W, Hd=H, clipdir=CLIPS, framesroot=FRAMES, portrait=False,
               fps=None):
    if fps is None:
        fps = GEN_FPS.get(idx, FPS)
    src = gen_frames(idx, fps)
    fd = os.path.join(framesroot, f"beat{idx}")
    os.makedirs(fd, exist_ok=True)
    ov = overlay_b2 if idx == 2 else overlay_b6
    srcframes = sorted(f for f in os.listdir(src) if f.endswith(".png"))
    for k, sf in enumerate(srcframes):
        base = Image.open(os.path.join(src, sf)).convert("RGB")
        if portrait:
            bg = base.resize((Wd, int(Wd * base.height / base.width)))
            bg = bg.crop((0, (bg.height - Hd) // 2, Wd, (bg.height - Hd) // 2 + Hd)) \
                if bg.height >= Hd else bg.resize((Wd, Hd))
            bg = bg.filter(ImageFilter.GaussianBlur(26))
            from PIL import ImageEnhance
            bg = ImageEnhance.Brightness(bg).enhance(0.55)
            fg = base.resize((Wd, int(Wd * base.height / base.width)))
            bg.paste(fg, (0, (Hd - fg.height) // 2))
            base = bg
        # JPEG frames: PNG saves of photographic content cost ~12 s/frame
        # on this VM and got a build killed mid-encode (Nov 26 completion
        # pass); q92 JPEG is visually equivalent for generated footage.
        ov(base, k / fps, Wd, Hd).save(os.path.join(fd, f"{k:03d}.jpg"), quality=92)
    encode(fd, os.path.join(clipdir, f"beat{idx}.mp4"), ext="jpg", framerate=fps)


if __name__ == "__main__":
    render_beat1()
    render_gen(2)
    import make_beat3
    make_beat3.render_beat3()
    render_beat4()
    render_beat5()
    render_gen(6)
    print("ALL CLIPS DONE")
