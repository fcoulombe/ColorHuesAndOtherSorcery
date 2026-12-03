#!/usr/bin/env python3
"""Beat 7 visual — The toe and the shoulder (Episode 6, Dynamic Range).

Programmatic animated diagram + photo demo (PIL/numpy frames piped to
ffmpeg), NO generated video and NO Ken Burns: the diagram itself
animates, and the photo changes only through its tone curve.

PHASE A (0 -> ~31 s, the curve page, as originally built): a tone curve
starts as a straight line that hard-clips (scene stops 0-3 crush to
black, 11-14 slam to white), then bends into a filmic S-curve — toe
flattening at the bottom, shoulder rolling off at the top — and the
stop markers that were crushed at the extremes spread back out,
compressed but distinct, into the bends. Standard 12 (Nov 27, 2026 —
no progressive reveal): the "Toe" / "Shoulder" labels and the closing
caption are present from the first frame; only the bend itself
animates, and the red "CLIPPED" tags fade as the bend lands.

PHASE B (~31 s -> end, added Nov 29, 2026 at the owner's request): the
same lesson on a real photograph (stills/tonemap-scene.png — a dim
room with a bright window). The scene data is the photo run through
the inverse of this episode's own filmic curve, so the fully bent
mapping reproduces the photograph exactly and only the MAPPING ever
changes, never the underlying data. Timed to the narration (ASR word
onsets, segment time): the demo fades in on "And this is how you reach
more stops" (30.5 s) in the straight-line state — room crushed to
silhouette, window blown to white ("The stops beyond the display's
range are not thrown away", 33.4 s). The TOE bends on "squeezed into
the toe" (bend 37.2-39.8 s) and the room's shadow detail emerges; the
SHOULDER bends on "and the shoulder, several stops of highlight
folded into the roll-off" (bend 39.9-42.9 s) and the view outside the
window emerges. It settles on the full filmic curve, everything
visible, for "They carry less separation than mid-tones, but they
survive." The curve inset beside the photo is the same curve family
with independent toe/shoulder bend amounts, its stop dots tracking
the photo's state; the red state tags on the photo ("SHADOWS
CRUSHED" / "HIGHLIGHTS CLIPPED") fade as their bend lands.

Rendered to the full beat-7 segment length (narration / ATEMPO) so the
build never loops it. Outputs: clips/beat7.mp4 (1280x720) and
clips/portrait/beat7.mp4 (720x1280), h264, 30 fps, video-only — the
same format as the other beat clips. The previous diagram-only clips
are kept as clips/beat7-diagram.bak.mp4 / portrait equivalent.
"""
import json
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ATEMPO = 0.92
FPS = 30
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (170, 170, 165)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
RED = (255, 70, 60)
GRID = (45, 45, 52)
BORD = (90, 90, 96)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"

STOPS = 14          # scene stops along the input axis
WIN_LO, WIN_HI = 3, 11   # the 8 display stops a straight line can hold

# ---- phase timing (segment seconds, from ASR word onsets) ----
XFADE0, XFADE1 = 30.7, 31.5     # curve page -> photo demo crossfade
TOE0, TOE1 = 37.2, 39.8         # toe bend: "squeezed into the toe"
SH0, SH1 = 39.9, 42.9           # shoulder bend: "and the shoulder..."

SCENE_PNG = os.path.join(HERE, "stills", "tonemap-scene.png")
LUT_N = 4096


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def y_linear(x):
    """Straight line into an 8-stop window: everything outside clips."""
    return min(max((x * STOPS - WIN_LO) / (WIN_HI - WIN_LO), 0.0), 1.0)


_T = math.tanh(1.1)


def y_filmic(x):
    """Filmic S-curve: toe + shoulder, straight middle, ends pinned."""
    return 0.5 + 0.5 * math.tanh((x - 0.5) * 2.2) / _T


def smooth(a, b, t):
    u = min(max((t - a) / (b - a), 0.0), 1.0)
    return u * u * (3 - 2 * u)


def blend(c1, c2, m):
    return tuple(int(round(a + (b - a) * m)) for a, b in zip(c1, c2))


# ============================ PHASE A ============================

def frame(W, H, plot, t, total):
    """One frame. plot = (x0, y0, x1, y1) of the curve box in pixels."""
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = plot
    pw, ph = x1 - x0, y1 - y0
    big = W > H
    f_lab = ImageFont.truetype(FB, 34 if big else 32)
    f_cap = ImageFont.truetype(FR, 27 if big else 26)
    f_small = ImageFont.truetype(FB, 24 if big else 23)

    # morph: hold the clipped line, bend it, hold the S-curve
    m = smooth(0.30, 0.55, t / total)

    def Y(x):
        return (1 - m) * y_linear(x) + m * y_filmic(x)

    def px(x):
        return x0 + x * pw

    def py(y):
        return y1 - y * ph

    # grid + border
    for i in range(1, 4):
        gx = x0 + pw * i / 4
        gy = y0 + ph * i / 4
        dr.line([gx, y0, gx, y1], fill=GRID, width=1)
        dr.line([x0, gy, x1, gy], fill=GRID, width=1)
    dr.rectangle([x0, y0, x1, y1], outline=BORD, width=2)

    # stop ticks on the input axis
    for s in range(STOPS + 1):
        tx = px(s / STOPS)
        dr.line([tx, y1, tx, y1 + 10], fill=MUT, width=2)

    # the curve itself (the diagram animating is the movement)
    xs = np.linspace(0, 1, 240)
    pts = [(px(float(v)), py(Y(float(v)))) for v in xs]
    dr.line(pts, fill=blend(RED, ACC, m), width=6, joint="curve")

    # stop markers riding the curve: crushed flat at the ends while the
    # line is straight, distinct (but compressed) once the bends land
    for s in range(STOPS + 1):
        x = s / STOPS
        cx, cy = px(x), py(Y(x))
        outside = s < WIN_LO or s > WIN_HI
        col = blend(RED, FG, m) if outside else FG
        r = 8 if big else 7
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                   outline=(10, 10, 12), width=2)

    # labels on a transparent layer: Toe/Shoulder are present from
    # frame 1 (standard 12); the CLIPPED tags fade with the bend state
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.text((px(0.055), py(0.30)), "Toe", font=f_lab,
            fill=ACC_TXT + (255,))
    od.text((px(0.60), py(0.965)), "Shoulder", font=f_lab,
            fill=ACC_TXT + (255,))
    a_clip = int(255 * (1 - m))
    if a_clip:
        tw = od.textlength("CLIPPED", font=f_small)
        od.text((x1 - tw - 12, y0 + 10), "CLIPPED", font=f_small,
                fill=RED + (a_clip,))
        od.text((x0 + 12, y1 - 38), "CLIPPED", font=f_small,
                fill=RED + (a_clip,))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    dr = ImageDraw.Draw(im)

    # captions under the plot
    cap = "Scene: 14 stops  →  display: 8 stops"
    tw = dr.textlength(cap, font=f_cap)
    dr.text(((W - tw) / 2, y1 + 26), cap, font=f_cap, fill=MUT)
    cap2 = "The extra stops are squeezed in — not clipped"
    tw = dr.textlength(cap2, font=f_cap)
    lx = (W - tw) / 2
    ly = y1 + 26 + (44 if big else 46)
    dr.text((lx, ly), cap2, font=f_cap, fill=ACC_TXT)
    return im


# ============================ PHASE B ============================
# The photo demo. Scene data = the photograph run through the inverse
# of y_filmic (per channel), so the full filmic mapping returns the
# photo exactly; every other state is the same scene under a different
# mapping. Toe and shoulder bend independently: the blend factor
# travels from m_toe (low end) to m_shoulder (high end) across the
# middle of the range.

def _y_linear_np(x):
    return np.clip((x * STOPS - WIN_LO) / (WIN_HI - WIN_LO), 0.0, 1.0)


def _y_filmic_np(x):
    return 0.5 + 0.5 * np.tanh((x - 0.5) * 2.2) / _T


def _curve_np(x, m_toe, m_shoulder):
    u = np.clip((x - 0.35) / 0.30, 0.0, 1.0)
    m = m_toe + (m_shoulder - m_toe) * (u * u * (3 - 2 * u))
    return (1 - m) * _y_linear_np(x) + m * _y_filmic_np(x)


def _inv_filmic_np(y):
    return 0.5 + np.arctanh(np.clip((2 * y - 1) * _T, -0.9999, 0.9999)) / 2.2


def bends(t):
    """(m_toe, m_shoulder) at segment time t."""
    return smooth(TOE0, TOE1, t), smooth(SH0, SH1, t)


class Demo:
    """Pre-fitted scene data + layout for one orientation."""

    def __init__(self, W, H):
        self.big = W > H
        if self.big:   # landscape 1280x720
            self.photo_box = (36, 108, 880, 618)
            self.plot = (902, 148, 1244, 512)
            self.cap_xy = (1073, 528)     # centred under the curve
            self.cap_size = 20
            self.foot_y = 648
            self.foot_size = 27
            self.lab_size = 26
            self.tag_size = 22
        else:          # portrait 720x1280: below the persistent title
            # banner (~y<170), and EVERYTHING ends by y=864 — a
            # two-line burned caption (MarginV 330) reaches up to
            # ~y=878, so the footer line moves ABOVE the curve plot
            # (phase A's own in-clip lines at y 931/977 collide with
            # the caption box in the shipped design; the demo does
            # not repeat that)
            self.photo_box = (36, 186, 684, 536)
            self.plot = (80, 624, 640, 856)
            self.cap_xy = (360, 550)      # centred under the photo
            self.cap_size = 20
            self.foot_y = 578
            self.foot_size = 21
            self.lab_size = 28
            self.tag_size = 20
        px0, py0, px1, py1 = self.photo_box
        pw, ph = px1 - px0, py1 - py0
        src = Image.open(SCENE_PNG).convert("RGB")
        scale = max(pw / src.width, ph / src.height)
        src = src.resize((round(src.width * scale), round(src.height * scale)),
                         Image.LANCZOS)
        ox = (src.width - pw) // 2
        oy = (src.height - ph) // 2
        src = src.crop((ox, oy, ox + pw, oy + ph))
        photo = np.asarray(src).astype(np.float32) / 255.0
        scene = _inv_filmic_np(photo)
        self.q = np.clip(scene * (LUT_N - 1) + 0.5, 0, LUT_N - 1).astype(np.int32)
        self.xs = np.arange(LUT_N) / (LUT_N - 1)

    def photo(self, m_toe, m_shoulder):
        lut = np.clip(_curve_np(self.xs, m_toe, m_shoulder) * 255 + 0.5,
                      0, 255).astype(np.uint8)
        return Image.fromarray(lut[self.q])

    def frame(self, W, H, t):
        m_toe, m_shoulder = bends(t)
        m_all = 0.5 * (m_toe + m_shoulder)
        im = Image.new("RGB", (W, H), BG)
        dr = ImageDraw.Draw(im)
        px0, py0, px1, py1 = self.photo_box
        im.paste(self.photo(m_toe, m_shoulder), (px0, py0))
        dr.rectangle([px0 - 1, py0 - 1, px1, py1], outline=BORD, width=2)

        # ---- the curve inset: same family, independent bends ----
        x0, y0, x1, y1 = self.plot
        pw, ph = x1 - x0, y1 - y0
        for i in range(1, 4):
            gx = x0 + pw * i / 4
            gy = y0 + ph * i / 4
            dr.line([gx, y0, gx, y1], fill=GRID, width=1)
            dr.line([x0, gy, x1, gy], fill=GRID, width=1)
        dr.rectangle([x0, y0, x1, y1], outline=BORD, width=2)
        for s in range(STOPS + 1):
            tx = x0 + (s / STOPS) * pw
            dr.line([tx, y1, tx, y1 + 8], fill=MUT, width=2)

        def Y(x):
            u = min(max((x - 0.35) / 0.30, 0.0), 1.0)
            m = m_toe + (m_shoulder - m_toe) * (u * u * (3 - 2 * u))
            return (1 - m) * y_linear(x) + m * y_filmic(x)

        xs = np.linspace(0, 1, 240)
        pts = [(x0 + float(v) * pw, y1 - Y(float(v)) * ph) for v in xs]
        dr.line(pts, fill=blend(RED, ACC, m_all), width=5, joint="curve")
        for s in range(STOPS + 1):
            x = s / STOPS
            cx, cy = x0 + x * pw, y1 - Y(x) * ph
            if s < WIN_LO:
                col = blend(RED, FG, m_toe)
            elif s > WIN_HI:
                col = blend(RED, FG, m_shoulder)
            else:
                col = FG
            r = 7 if self.big else 6
            dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                       outline=(10, 10, 12), width=2)

        # labels + state tags on a transparent layer
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        f_lab = ImageFont.truetype(FB, self.lab_size)
        f_tag = ImageFont.truetype(FB, self.tag_size)
        od.text((x0 + 0.055 * pw, y1 - 0.30 * ph - self.lab_size),
                "Toe", font=f_lab, fill=ACC_TXT + (255,))
        od.text((x0 + 0.30 * pw, y0 + 0.06 * ph), "Shoulder",
                font=f_lab, fill=ACC_TXT + (255,))
        a = int(255 * (1 - m_shoulder))
        if a:
            tw = od.textlength("CLIPPED", font=f_tag)
            od.text((x1 - tw - 10, y0 + 8), "CLIPPED", font=f_tag,
                    fill=RED + (a,))
        a = int(255 * (1 - m_toe))
        if a:
            od.text((x0 + 10, y1 - self.tag_size - 12), "CLIPPED",
                    font=f_tag, fill=RED + (a,))
        # state tags on the photo itself, each fading as its bend lands
        a = int(255 * (1 - m_toe))
        if a:
            txt = "SHADOWS CRUSHED"
            tw = od.textlength(txt, font=f_tag)
            bx, by = px0 + 14, py1 - self.tag_size - 26
            od.rounded_rectangle([bx - 8, by - 6, bx + tw + 8,
                                  by + self.tag_size + 8], 8,
                                 fill=(8, 8, 10, int(170 * a / 255)))
            od.text((bx, by), txt, font=f_tag, fill=RED + (a,))
        a = int(255 * (1 - m_shoulder))
        if a:
            txt = "HIGHLIGHTS CLIPPED"
            tw = od.textlength(txt, font=f_tag)
            bx, by = px1 - tw - 14, py0 + 14
            od.rounded_rectangle([bx - 8, by - 6, bx + tw + 8,
                                  by + self.tag_size + 8], 8,
                                 fill=(8, 8, 10, int(170 * a / 255)))
            od.text((bx, by), txt, font=f_tag, fill=RED + (a,))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        dr = ImageDraw.Draw(im)

        # captions: the stops line + the closing idea (present for the
        # whole demo, as on the curve page — standard 12)
        f_cap = ImageFont.truetype(FR, self.cap_size)
        cap = "Scene: 14 stops  →  display: 8 stops"
        tw = dr.textlength(cap, font=f_cap)
        dr.text((self.cap_xy[0] - tw / 2, self.cap_xy[1]), cap,
                font=f_cap, fill=MUT)
        f_foot = ImageFont.truetype(FR, self.foot_size)
        cap2 = "The extra stops are squeezed in — not clipped"
        tw = dr.textlength(cap2, font=f_foot)
        dr.text(((W - tw) / 2, self.foot_y), cap2, font=f_foot,
                fill=ACC_TXT)
        return im


# ============================ RENDER ============================

def render(W, H, plot, total, out):
    demo = Demo(W, H)
    n = int(math.ceil((total + 0.5) * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
           "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS
        if t < XFADE0:
            im = frame(W, H, plot, t, total)
        elif t > XFADE1:
            im = demo.frame(W, H, t)
        else:
            u = smooth(XFADE0, XFADE1, t)
            a = frame(W, H, plot, t, total)
            b = demo.frame(W, H, t)
            im = Image.blend(a, b, u)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        raise SystemExit(f"ffmpeg failed for {out}")
    print("rendered", out, f"{dur(out):.2f}s")


def main():
    seg = dur(os.path.join(HERE, "audio-umbrella", "beat7.mp3")) / ATEMPO
    print(f"beat 7 segment: {seg:.2f}s")
    render(1280, 720, (250, 185, 1030, 600), seg,
           os.path.join(HERE, "clips", "beat7.mp4"))
    render(720, 1280, (70, 330, 650, 905), seg,
           os.path.join(HERE, "clips", "portrait", "beat7.mp4"))


if __name__ == "__main__":
    main()
