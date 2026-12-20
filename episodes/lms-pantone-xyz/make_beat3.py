#!/usr/bin/env python3
"""Beat 3 (CIE 1931 XYZ) full-length clip — Nov 28, 2026 rework.

Owner direction: the chromaticity diagram animation loops too often;
show scientists studying people's eyes / running the matching
experiments first, then mapping the diagram — "something that looks
nice" — following the Ep10 best-of-both pattern (generated footage for
the human story, the programmatic diagram carrying the explanation).

Layout (segment time; beat-3 narration from script.md, sentence timings
from the production EN SRT, which is timed from the fitted audio):
  0.00–10.00   Generated 1930s laboratory: a scientist adjusts the
               dials of a period colour-matching apparatus while a
               colleague records measurements (gen lab clip, 10 s).
               Narration: "In 1931, the CIE … went one step further.
               Instead of your eye or my eye, they defined a standard
               observer…"
  9.20–10.00   0.8 s crossfade.
  10.00–18.37  Generated close-up: hands plotting measurement points
               on a large chart, the curve taking shape (gen plotting
               clip). Narration: "…an idealized average of human color
               vision, built from matching experiments."
  17.57–18.37  0.8 s crossfade, centred on 17.97 s — the SRT onset of
               "The result is the XYZ color space."
  18.37–end    anim.draw_b3 (unchanged) with its 10 s design timeline
               stretched over 15 s, then a settled hold: the spectral
               locus traces ONCE (was ~3.8 loops of the 10 s clip).
               The white-point / "Y = brightness" readout lands at
               ~25.4 s, on the narration "Y carries the brightness;
               X and Z carry the color." (25.53 s).

Rendered at full segment length (segment + 0.3 s, true 30 fps) like
render_beat1, so build_umbrella's loop_fc takes its passthrough path
and the segment's -t trim sets the exact end. Portrait follows
make_clips.render_gen's treatment for footage (blurred pad, centred
band — clear of the banner and caption zones); the diagram is
anim.draw_b3's native portrait layout.
"""
import math
import os
import subprocess

from PIL import Image, ImageEnhance, ImageFilter

import anim

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")

GEN_LAB = "media-generation-ep4-beat3-lab-0-e474290b-b261-498c-ba47-e8a2d610a53f.mp4"
GEN_PLOT = "media-generation-ep4-beat3-plotting-0-fdf61d8f-db85-4652-906e-12e17ec4e3c5.mp4"

FPS = 30
XF1 = (9.2, 10.0)        # lab -> plotting crossfade window
XF2 = (17.57, 18.37)     # plotting -> diagram, centred on 17.97
DIAG_SPAN = 15.0         # draw_b3's 10 s design timeline plays over 15 s


def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True)
    return float(out.stdout.strip())


def _gen_frames(genfile, framesroot, tag):
    """Extract a generated clip at 30 fps, 1280x720 JPEG frames."""
    fd = os.path.join(framesroot, f"gen3{tag}")
    os.makedirs(fd, exist_ok=True)
    if not os.path.exists(os.path.join(fd, "001.jpg")):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i",
                        os.path.join(HERE, "gen", genfile),
                        "-vf", f"fps={FPS},scale=1280:720", "-q:v", "3",
                        os.path.join(fd, "%03d.jpg")], check=True)
    return fd


class _Seq:
    """Sequential frame loader for an extracted gen-clip frame dir."""

    def __init__(self, fd):
        self.fd = fd
        self.cache = {}

    def at(self, t):
        k = max(1, int(round(t * FPS)) + 1)
        if k not in self.cache:
            p = os.path.join(self.fd, f"{k:03d}.jpg")
            if not os.path.exists(p):  # past the end: hold the last frame
                p = os.path.join(self.fd, sorted(os.listdir(self.fd))[-1])
            self.cache = {k: Image.open(p).convert("RGB")}
        return self.cache[k]


def _portrait_pad(base, W, H):
    """render_gen's portrait treatment: blurred, darkened full-frame pad
    with the 16:9 frame centred (clear of banner + caption zones)."""
    bg = base.resize((W, int(W * base.height / base.width)))
    bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H)) \
        if bg.height >= H else bg.resize((W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(26))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    fg = base.resize((W, int(W * base.height / base.width)))
    bg.paste(fg, (0, (H - fg.height) // 2))
    return bg


def _frame(lab, plot, W, H, t):
    land = W > H

    def foot(seq, lt):
        im = seq.at(lt)
        return im if land else _portrait_pad(im, W, H)

    def diagram(tt):
        local = tt - XF2[0]
        tp = min(max(local, 0.0) * 10.0 / DIAG_SPAN, 10.0)
        return anim.draw_b3(W, H, tp)

    if t < XF1[0]:
        return foot(lab, t)
    if t < XF1[1]:
        u = anim.ease((t - XF1[0]) / 0.8)
        return Image.blend(foot(lab, t), foot(plot, t - XF1[0]), u)
    if t < XF2[0]:
        return foot(plot, t - XF1[0])
    if t < XF2[1]:
        u = anim.ease((t - XF2[0]) / 0.8)
        return Image.blend(foot(plot, t - XF1[0]), diagram(t), u)
    return diagram(t)


def render_beat3(W=1280, H=720, clipdir=CLIPS, framesroot=FRAMES):
    """Beat 3 at full segment length, true 30 fps: lab -> plotting ->
    chromaticity diagram (single trace, settled hold)."""
    total = _dur(os.path.join(HERE, "audio-umbrella", "beat3.mp3")) / 0.92 + 0.3
    lab = _Seq(_gen_frames(GEN_LAB, framesroot, "lab"))
    plot = _Seq(_gen_frames(GEN_PLOT, framesroot, "plot"))
    fd = os.path.join(framesroot, "beat3v2")
    os.makedirs(fd, exist_ok=True)
    n = int(math.ceil(total * FPS))
    for k in range(n):
        _frame(lab, plot, W, H, k / FPS).save(
            os.path.join(fd, f"{k:03d}.jpg"), quality=95, subsampling=0)
    out = os.path.join(clipdir, "beat3.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%03d.jpg"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"{total:.2f}s")


if __name__ == "__main__":
    render_beat3()
