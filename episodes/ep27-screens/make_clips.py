#!/usr/bin/env python3
"""Animated programmatic clips for Episode 27 — Screens Technology.

Visual standard (owner, Nov 25, 2026): the diagram itself animates (no Ken
Burns / zoompan), key terms / labels / values rendered on screen by this
code (localizable — no text baked into any generated clip). Frames: PIL,
15 fps, 10 s per beat, rendered natively at 1280x720 (landscape, clips/)
and 720x1280 (portrait, clips/portrait/) from the same draw functions.

Dec 14, 2026 cinematic rework (owner ruling: generated cinematic
footage first, diagrams only for genuinely diagrammatic subjects —
the Ep20 precedent): beats 1 and 5 now lead with a generated plate
(clips/plate-oled.mp4 — a dark room, a moon on a TV, a push-in
resolving into a glowing pixel grid over pure black) under
programmatic overlays. Beat 1 uses the plate's full span (room ->
grid); beat 5 uses its macro half (the push-in), slowed. The drawn
versions are kept below as _b1_diagram / _b5_diagram (unused);
all other beats are unchanged.
"""
import json, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(os.path.join(CLIPS, "portrait"), exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
BG = (14, 14, 18)
FG = (240, 240, 235)
MUT = (175, 175, 170)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FPS, N = 15, 150


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return tuple(int(x + (y - x) * u) for x, y in zip(a, b))


class Ctx:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.s = W / 1280.0  # scale vs landscape design space

    def F(self, path, size):
        return ImageFont.truetype(path, max(10, int(size * max(self.s, 0.62))))

    def X(self, x):
        return x * self.W / 1280.0

    def Y(self, y):
        # design space is 720 tall for landscape; for portrait, centre the
        # diagram band vertically and stretch spacing a little
        if self.H > self.W:
            return self.H / 2 + (y - 360) * 1.35
        return y * self.H / 720.0

    def DY(self, v):
        # relative vertical delta (heights / offsets): scale only, no offset
        if self.H > self.W:
            return v * 1.35
        return v * self.H / 720.0


def render(idx, draw_fn, portrait=False):
    W, H = (720, 1280) if portrait else (1280, 720)
    ctx = Ctx(W, H)
    fd = os.path.join(FRAMES, f"beat{idx}" + ("-port" if portrait else ""))
    os.makedirs(fd, exist_ok=True)
    for k in range(N):
        t = k / FPS
        im = Image.new("RGB", (W, H), BG)
        dr = ImageDraw.Draw(im, "RGBA")
        ctx.im = im  # plate beats paste their base into the frame
        draw_fn(ctx, dr, t)
        im.save(os.path.join(fd, f"{k:03d}.png"))
    out = os.path.join(CLIPS, "portrait" if portrait else "", f"beat{idx}.mp4")
    if not portrait:
        out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", os.path.join(fd, "%03d.png"), "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out)


# ------------------------------------------------------------------
# Generated cinematic plate (Dec 14, 2026 rework): a 10 s, 24 fps
# generated clip in clips/ (dark room, moon on a TV, push-in
# resolving into a glowing pixel grid over pure black). Frames are
# pulled from ffmpeg over a rawvideo pipe — PIL + stdlib only, so
# the Mac build runs this unchanged. (PlateReader mirrors Ep20's.)
class PlateReader:
    """Sequential frame source for one plate clip. The render loop
    asks for frames in increasing source-time order within each pass
    (landscape, then portrait), so frames are streamed from an
    ffmpeg rawvideo pipe and only ever read forward; asking for an
    earlier time restarts the pipe."""

    def __init__(self, path):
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
        self.cur_idx, self.cur_img = self.next_idx, img
        self.next_idx += 1
        return img

    def frame(self, src_t):
        idx = max(0, min(self.n - 1, int(round(src_t * self.fps))))
        if idx == self.cur_idx:
            return self.cur_img
        if self.proc is None or idx < self.next_idx:
            self._start()
        while self.next_idx <= idx:
            if self._read_next() is None:
                break
        return self.cur_img


_PLATES = {}


def _plate(name):
    if name not in _PLATES:
        _PLATES[name] = PlateReader(os.path.join(CLIPS, name))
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


def _paste_band(ctx, alpha):
    if alpha <= 0:
        return
    key = (ctx.W, ctx.H)
    if key not in _BANDS:
        if ctx.H > ctx.W:
            _BANDS[key] = _band(ctx.W, ctx.H, 655, 715, 845, 885, 90)
        else:
            _BANDS[key] = _band(ctx.W, ctx.H, 495, 560, 690, 720, 90)
    band = _BANDS[key]
    if alpha < 0.999:
        band = band.copy()
        band.putalpha(band.split()[3].point(lambda v: int(v * alpha)))
    ctx.im.paste(band, (0, 0), band)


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


def _plate_base(ctx, src_t):
    """The OLED plate as the frame's base. Landscape: full frame.
    Portrait: the Ep20 derivation geometry — blurred, darkened cover
    behind the plate fitted to width at y=437."""
    fr = _plate("plate-oled.mp4").frame(src_t)
    im = ctx.im
    if ctx.H > ctx.W:
        scale = max(ctx.W / fr.width, ctx.H / fr.height)
        bg = fr.resize((round(fr.width * scale),
                        round(fr.height * scale)), Image.BILINEAR)
        x = (bg.width - ctx.W) // 2
        y = (bg.height - ctx.H) // 2
        bg = bg.crop((x, y, x + ctx.W, y + ctx.H)) \
               .filter(ImageFilter.GaussianBlur(18))
        bg = bg.point(lambda v: int(v * 0.7))
        im.paste(bg, (0, 0))
        fg = fr.resize((ctx.W, round(ctx.W * fr.height / fr.width)),
                       Image.BILINEAR)
        im.paste(fg, (0, 437))
    else:
        im.paste(fr.resize((ctx.W, ctx.H), Image.BILINEAR), (0, 0))


def _plate_text(ctx, rows):
    """rows: [(text, alpha, size, bold, fill)] drawn centred as a
    stack over the plate's lower area; rows with alpha 0 keep their
    slot so the stack never jumps as lines fade in."""
    if ctx.H > ctx.W:
        bottom, step = 812, 36
    else:
        bottom, step = 664, 42
    n = len(rows)
    for i, (text, alpha, size, bold, fill) in enumerate(rows):
        if alpha <= 0:
            continue
        y = bottom - step * (n - 1 - i)
        _text_a(ctx.im, (ctx.W / 2, y), text,
                ctx.F(FB if bold else FR, size), fill, alpha)


def _fade(t, start, dur=0.6):
    return ease((t - start) / dur) if t >= start else 0.0


# ---------------- Beat 1: pixel grid + family tree ----------------
# Dec 14, 2026 cinematic rework: the OLED plate carries the beat
# (dark room -> TV -> push-in -> pixel grid); the family split that
# the drawn version carried is overlaid on the clip's cues. The
# segment's second half remains the generated LED-wall B-clip.
def b1(ctx, dr, t):
    _plate_base(ctx, t)
    _paste_band(ctx, _fade(t, 0.3, 0.7))
    _plate_text(ctx, [
        ("EVERY SCREEN = A GRID OF PIXELS", _fade(t, 0.4), 30, True, FG),
        ("BACKLIGHT + SHUTTERS — LCD · Mini LED · QLED",
         _fade(t, 3.2), 22, True, FG),
        ("SELF-EMISSIVE PIXELS — OLED · MicroLED",
         _fade(t, 5.8), 22, True, FG),
        ("\"LED TV\" = a family name, not one technology",
         _fade(t, 8.2), 22, True, MUT),
    ])


def _b1_diagram(ctx, dr, t):
    W, H = ctx.W, ctx.H
    dr.text((ctx.X(50), ctx.Y(60)), "EVERY SCREEN = A GRID OF PIXELS",
            font=ctx.F(FB, 34), fill=FG)
    # pixel grid (left): RGB subpixel columns, a scan highlight sweeps
    gx, gy, cw, chh = ctx.X(60), ctx.Y(150), ctx.X(52), ctx.DY(150)
    cols = [(255, 70, 60), (80, 255, 120), (90, 140, 255)]
    sweep = (t % 5) / 5
    for r in range(3):
        for c in range(12):
            x = gx + c * cw
            y = gy + r * (chh + ctx.DY(14))
            on = 0.45 + 0.55 * max(0.0, 1 - abs(c / 11 - sweep) * 3)
            col = tuple(int(v * on) for v in cols[c % 3])
            dr.rectangle([x, y, x + cw - ctx.X(8), y + chh], fill=col)
    dr.text((ctx.X(60), ctx.Y(660)), "Each pixel = R + G + B subpixels",
            font=ctx.F(FR, 25), fill=MUT)
    # family tree (right)
    bx = ctx.X(760)
    pulse = 0.5 + 0.5 * math.sin(t * 1.6)
    boxes = [
        ("BACKLIGHT + SHUTTERS", "LCD  ·  Mini LED  ·  QLED", (90, 160, 255)),
        ("SELF-EMISSIVE PIXELS", "OLED  ·  MicroLED", (255, 190, 60)),
    ]
    for i, (lab, sub, col) in enumerate(boxes):
        y = ctx.Y(170 + i * 210)
        glow = pulse if i == 0 else 1 - pulse
        oc = lerp((90, 90, 96), col, 0.4 + 0.6 * glow)
        dr.rounded_rectangle([bx, y, bx + ctx.X(450), y + ctx.DY(150)], 14,
                             outline=oc, width=4)
        dr.text((bx + ctx.X(24), y + ctx.DY(22)), lab, font=ctx.F(FB, 29), fill=FG)
        dr.text((bx + ctx.X(24), y + ctx.DY(78)), sub, font=ctx.F(FR, 26), fill=col)
        dr.line([ctx.X(700), ctx.Y(300), bx, y + ctx.DY(75)], fill=(120, 120, 128), width=3)
    dr.text((bx, ctx.Y(610)), "\"LED TV\" = a family name,",
            font=ctx.F(FB, 27), fill=ACC_TXT)
    dr.text((bx, ctx.Y(648)), "Not one technology",
            font=ctx.F(FB, 27), fill=ACC_TXT)


# ---------------- Beat 2: LCD layer stack ----------------
def _stack(ctx, dr, t, ytop, angle_deg, label, leak):
    """One LCD stack: backlight -> crystals (rotating) -> RGB filters -> out."""
    x0 = ctx.X(70)
    seg = ctx.X(215)
    y1 = ytop + ctx.DY(170)
    dr.text((x0, ytop - ctx.DY(46)), label, font=ctx.F(FB, 27), fill=FG)
    # backlight
    dr.rectangle([x0, ytop, x0 + seg * 0.55, y1], fill=(255, 244, 200))
    dr.text((x0, y1 + ctx.DY(8)), "BACKLIGHT", font=ctx.F(FR, 20), fill=MUT)
    # crystal layer: cells rotate
    cx0 = x0 + seg
    for i in range(4):
        cx = cx0 + ctx.X(14) + i * ctx.X(46)
        cy = ytop + ctx.DY(24) + i * ctx.DY(34)
        a = math.radians(angle_deg)
        L = ctx.X(26)
        dx, dy = L * math.cos(a), L * math.sin(a) * 0.45
        dr.line([cx - dx, cy - dy, cx + dx, cy + dy], fill=(140, 220, 255), width=5)
        dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(200, 240, 255))
    dr.text((cx0, y1 + ctx.DY(8)), "CRYSTALS TWIST", font=ctx.F(FR, 20), fill=MUT)
    # filter layer
    fx0 = x0 + seg * 2
    for i, col in enumerate([(255, 70, 60), (80, 255, 120), (90, 140, 255)]):
        dr.rectangle([fx0 + i * ctx.X(52), ytop, fx0 + (i + 1) * ctx.X(52), y1], fill=col)
    dr.text((fx0, y1 + ctx.DY(8)), "RGB FILTERS", font=ctx.F(FR, 20), fill=MUT)
    # rays through the stack
    open_frac = (math.cos(math.radians(angle_deg)) + 1) / 2  # 1 open, 0 closed
    bright = leak + (1 - leak) * open_frac
    for j in range(3):
        ry = ytop + ctx.DY(35 + j * 52)
        alpha = int(70 + 180 * bright)
        dr.line([x0 + seg * 0.55, ry, x0 + seg * 3.1, ry],
                fill=(255, 240, 190, alpha), width=4)
    # output patch
    ox = x0 + seg * 3.1
    oc = tuple(int(235 * bright) for _ in range(3))
    dr.rectangle([ox, ytop, ox + ctx.X(120), y1], fill=oc, outline=(120, 120, 128), width=2)
    return bright


def b2(ctx, dr, t):
    # top stack animates open<->closed; bottom stack is the "black" state
    ang = 90 + 90 * math.sin(t * 0.9)
    _stack(ctx, dr, t, ctx.Y(120), ang, "PICTURE STATE — crystals twist, light passes", 0.0)
    b = _stack(ctx, dr, t, ctx.Y(430), 180, "BLACK STATE — crystals closed…", 0.16)
    dr.text((ctx.X(1230), ctx.Y(430) - ctx.DY(46)),
            f"…but ~{int(b * 100)}% leaks → black is GREY",
            font=ctx.F(FB, 25), fill=(255, 120, 100), anchor="ra")
    dr.text((ctx.X(70), ctx.Y(672)), "Cheap · bright per dollar · no burn-in · limited contrast",
            font=ctx.F(FR, 24), fill=MUT)


# ---------------- Beat 3: local dimming zones ----------------
def b3(ctx, dr, t):
    dr.text((ctx.X(50), ctx.Y(56)), "LOCAL DIMMING — zones follow the picture",
            font=ctx.F(FB, 32), fill=FG)
    cols, rows = 12, 6
    gx, gy = ctx.X(60), ctx.Y(130)
    zw, zh = ctx.X(88), ctx.DY(78)
    # moon travels across the dark scene
    mx = gx + (0.12 + 0.76 * (0.5 + 0.5 * math.sin(t * 0.55 - 1.2))) * cols * zw
    my = gy + (0.42 + 0.18 * math.sin(t * 0.9)) * rows * zh
    on = 0
    for r in range(rows):
        for c in range(cols):
            x, y = gx + c * zw, gy + r * zh
            d = math.hypot(x + zw / 2 - mx, y + zh / 2 - my)
            v = max(0.0, 1 - d / (ctx.X(300)))
            v = v ** 2
            if v > 0.25:
                on += 1
            base = 8 + int(10 * ((c * 7 + r * 13) % 5) / 4)  # faint stars/sky
            col = (base + int(200 * v), base + int(205 * v), base + int(215 * v))
            dr.rectangle([x + 2, y + 2, x + zw - 2, y + zh - 2], fill=col)
    # blooming halo: soft rings around the moon
    for rad, al in ((ctx.X(120), 40), (ctx.X(82), 70), (ctx.X(52), 110)):
        dr.ellipse([mx - rad, my - rad * 0.8, mx + rad, my + rad * 0.8],
                   outline=(255, 244, 200, al), width=6)
    _mr = ctx.X(26)  # pixel-space radius: round in both orientations
    dr.ellipse([mx - _mr, my - _mr, mx + _mr, my + _mr],
               fill=(255, 250, 225))
    dr.text((ctx.X(60), ctx.Y(660)),
            f"Thousands of tiny LEDs · zones lit near the moon: {on}  ·  halo = BLOOMING",
            font=ctx.F(FB, 25), fill=ACC_TXT)


# ---------------- Beat 4: quantum dots ----------------
def b4(ctx, dr, t):
    dr.text((ctx.X(50), ctx.Y(56)), "QUANTUM DOTS — blue in, pure red + green out",
            font=ctx.F(FB, 32), fill=FG)
    ymid = ctx.Y(300)
    # blue source
    dr.rectangle([ctx.X(60), ymid - ctx.DY(90), ctx.X(150), ymid + ctx.DY(90)],
                 fill=(60, 110, 255))
    dr.text((ctx.X(48), ymid + ctx.DY(112)), "BLUE BACKLIGHT", font=ctx.F(FR, 21), fill=MUT)
    # dot film
    fx = ctx.X(430)
    dr.rectangle([fx - ctx.X(16), ymid - ctx.DY(120), fx + ctx.X(120), ymid + ctx.DY(120)],
                 outline=(200, 200, 205), width=3)
    dots = []
    for i in range(14):
        dx = fx + (i % 4) * ctx.X(30)
        dy = ymid - ctx.DY(95) + (i // 4) * ctx.DY(58)
        col = (255, 70, 60) if i % 2 == 0 else (80, 255, 120)
        dots.append((dx, dy, col))
        dr.ellipse([dx - 9, dy - 9, dx + 9, dy + 9], fill=col)
    dr.text((fx - ctx.X(30), ymid + ctx.DY(140)), "QUANTUM-DOT FILM", font=ctx.F(FR, 21), fill=MUT)
    # rays: blue in, red/green out (travelling pulses)
    for j, dy in enumerate((-60, 0, 60)):
        yy = ymid + ctx.DY(dy)
        dr.line([ctx.X(150), yy, fx - ctx.X(16), yy], fill=(90, 140, 255), width=4)
        col = (255, 70, 60) if j % 2 == 0 else (80, 255, 120)
        dr.line([fx + ctx.X(120), yy, ctx.X(1010), yy], fill=col, width=4)
        u = ((t * 0.7 + j * 0.33) % 1.0)
        px = ctx.X(1010) + 0  # pulse on the output side
        px = fx + ctx.X(120) + u * ctx.X(330)
        dr.ellipse([px - 7, yy - 7, px + 7, yy + 7], fill=col)
    dr.text((ctx.X(900), ymid + ctx.DY(112)), "PURE R / G", font=ctx.F(FR, 21), fill=MUT)
    # spectrum strip: broad blue -> narrow spikes (drawn progressively)
    sy = ctx.Y(560)
    dr.line([ctx.X(60), sy + ctx.DY(70), ctx.X(1220), sy + ctx.DY(70)], fill=(120, 120, 128), width=2)
    frac = ease((t - 3.5) / 3)
    def spike(cx, col, hgt, wid):
        pts = []
        for i in range(41):
            x = cx - wid + 2 * wid * i / 40
            v = math.exp(-((i - 20) / 7) ** 2) * hgt * frac
            pts.append((x, sy + ctx.DY(70) - v))
        dr.line(pts, fill=col, width=4, joint="curve")
    # broad input hump (blue, left, low alpha)
    pts = []
    for i in range(61):
        x = ctx.X(120) + i * ctx.X(4)
        v = math.exp(-((i - 30) / 16) ** 2) * ctx.DY(52)
        pts.append((x, sy + ctx.DY(70) - v))
    dr.line(pts, fill=(90, 140, 255), width=4, joint="curve")
    spike(ctx.X(760), (80, 255, 120), ctx.DY(120), ctx.X(46))
    spike(ctx.X(1010), (255, 70, 60), ctx.DY(120), ctx.X(46))
    dr.text((ctx.X(60), sy - ctx.DY(26)), "Spectrum: broad blue → narrow, pure peaks  ·  wide gamut (DCI-P3)",
            font=ctx.F(FB, 24), fill=FG)
    dr.text((ctx.X(60), ctx.Y(690)), "Still an LCD underneath — blacks stay backlight-limited",
            font=ctx.F(FR, 23), fill=MUT)


# ---------------- Beat 5: OLED vs LCD pixels + ABL ----------------
def _pixel_row(ctx, dr, t, ytop, oled, label, note):
    dr.text((ctx.X(60), ytop - ctx.DY(44)), label, font=ctx.F(FB, 27), fill=FG)
    n = 16
    cw = ctx.X(66)
    for i in range(n):
        x = ctx.X(60) + i * cw
        phase = (i * 0.7 + t * 1.4) % 4
        on = phase < 2.2
        cols = [(255, 70, 60), (80, 255, 120), (90, 140, 255), (245, 245, 245)]
        col = cols[i % 4]
        if on:
            fill = col
        else:
            fill = (0, 0, 0) if oled else (52, 52, 58)  # leak grey for LCD
        dr.rectangle([x, ytop, x + cw - ctx.X(8), ytop + ctx.DY(86)], fill=fill,
                     outline=(90, 90, 96), width=2)
    dr.text((ctx.X(60), ytop + ctx.DY(104)), note, font=ctx.F(FR, 23), fill=MUT)


# Dec 14, 2026 cinematic rework: the OLED plate's macro half (the
# push-in into the pixel grid over pure black), slowed, carries the
# beat; the beat's key figures are overlaid on the clip's cues. The
# segment's second half remains the generated pixel-shimmer B-clip.
def b5(ctx, dr, t):
    _plate_base(ctx, 3.5 + 0.65 * t)
    _paste_band(ctx, _fade(t, 0.3, 0.7))
    _plate_text(ctx, [
        ("OLED — EVERY SUBPIXEL IS ITS OWN LIGHT",
         _fade(t, 0.4), 30, True, FG),
        ("OFF = PURE BLACK · INFINITE CONTRAST · INSTANT RESPONSE",
         _fade(t, 3.2), 21, True, FG),
        ("ABL — A LIMITER CAPS FULL-SCREEN BRIGHTNESS",
         _fade(t, 5.8), 21, True, FG),
        ("WOLED's white subpixel washes out saturated colour — QD-OLED fixes it",
         _fade(t, 8.0), 19, False, MUT),
    ])


def _b5_diagram(ctx, dr, t):
    _pixel_row(ctx, dr, t, ctx.Y(150), True, "OLED — every subpixel is its own light",
               "OFF = pure black (0)  ·  infinite contrast  ·  instant response")
    _pixel_row(ctx, dr, t, ctx.Y(390), False, "LCD — one backlight behind every pixel",
               "OFF = grey leak  ·  black is never black")
    # ABL bar: as the bright area grows, overall brightness is limited
    frac = 0.5 + 0.5 * math.sin(t * 0.7)
    bx, by = ctx.X(60), ctx.Y(600)
    dr.text((bx, by - ctx.DY(40)), "ABL — full-screen brightness limiter (OLED)",
            font=ctx.F(FB, 24), fill=ACC_TXT)
    dr.rectangle([bx, by, bx + ctx.X(560), by + ctx.DY(34)], outline=(150, 150, 155), width=3)
    dr.rectangle([bx, by, bx + ctx.X(560) * frac, by + ctx.DY(34)], fill=(255, 210, 90))
    dr.text((bx + ctx.X(590), by), f"Bright area {int(frac * 100)}% → capped",
            font=ctx.F(FR, 23), fill=FG)
    woled = ("WOLED white subpixel washes out saturated color — QD-OLED fixes it"
             if ctx.H > ctx.W else
             "WOLED white subpixel: brighter, but washes out saturated color — QD-OLED fixes that")
    dr.text((ctx.X(60), ctx.Y(690)), woled, font=ctx.F(FR, 22), fill=MUT)


# ---------------- Beat 6: MicroLED + plasma + recap ----------------
def b6(ctx, dr, t):
    # left: plasma cells (flickering gas cells)
    PORT = ctx.H > ctx.W
    dr.text((ctx.X(50), ctx.Y(56)), "PLASMA (historic) — gas cells",
            font=ctx.F(FB, 28), fill=FG)
    for r in range(3):
        for c in range(6):
            x = ctx.X(60) + c * ctx.X(82)
            y = ctx.Y(120) + r * ctx.DY(72)
            fl = 0.65 + 0.35 * math.sin(t * 6 + (r * 6 + c) * 1.7)
            col = tuple(int(v * fl) for v in (255, 170, 80))
            dr.rectangle([x, y, x + ctx.X(68), y + ctx.DY(58)], fill=col,
                         outline=(110, 110, 116), width=2)
    dr.text((ctx.X(60), ctx.Y(352)), "Great blacks · heavy, hot · 2014–16" if PORT else "Great blacks + motion · heavy, hot · gone 2014–16",
            font=ctx.F(FR, 22), fill=MUT)
    # right: MicroLED cells (steady, very bright sweep)
    dr.text((ctx.X(680), ctx.Y(56)), "MicroLED — LED per subpixel" if PORT else "MicroLED — inorganic LED per pixel",
            font=ctx.F(FB, 28), fill=ACC_TXT)
    sweep = (t % 4) / 4
    cols = [(255, 70, 60), (80, 255, 120), (90, 140, 255)]
    for r in range(3):
        for c in range(9):
            x = ctx.X(690) + c * ctx.X(56)
            y = ctx.Y(120) + r * ctx.DY(72)
            on = 0.55 + 0.45 * max(0.0, 1 - abs(c / 8 - sweep) * 2.5)
            col = tuple(int(v * on) for v in cols[c % 3])
            dr.rectangle([x, y, x + ctx.X(44), y + ctx.DY(58)], fill=col,
                         outline=(110, 110, 116), width=2)
    dr.text((ctx.X(680), ctx.Y(352)), "OLED blacks + brightness · no burn-in" if PORT else "OLED blacks + LCD brightness · no burn-in",
            font=ctx.F(FR, 22), fill=MUT)
    # recap strip
    y = ctx.Y(470)
    dr.line([ctx.X(50), y, ctx.X(1230), y], fill=(90, 90, 96), width=3)
    items = ["LCD", "Mini LED", "QLED", "OLED", "MicroLED", "Plasma"]
    for i, lab in enumerate(items):
        x = ctx.X(70 + i * 195)
        hi = int(t / 1.6) % 6 == i
        dr.text((x, y + ctx.DY(28)), lab, font=ctx.F(FB, 26),
                fill=ACC_TXT if hi else FG)
    dr.text((ctx.X(50), ctx.Y(620)), "LCD panel variants exist too: IPS · VA",
            font=ctx.F(FB, 26), fill=FG)
    dr.text((ctx.X(50), ctx.Y(664)), "Different shutters, different dots, different lights — same grid of pixels",
            font=ctx.F(FR, 24), fill=MUT)


BEATS = [b1, b2, b3, b4, b5, b6]
if __name__ == "__main__":
    for i, fn in enumerate(BEATS, 1):
        render(i, fn, portrait=False)
        render(i, fn, portrait=True)
    print("all animated clips done")
