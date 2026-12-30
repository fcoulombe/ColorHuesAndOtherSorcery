"""Animated clips for What is a Bayer Filter? (Ep52, Cameras position 1).
All demonstrations COMPUTED in numpy/PIL from the episode's real
photographic plates (plates/facade.jpg, plates/foliage.jpg — reused
from mitchell-filtering, sidecar notes alongside). No image-generated
diagrams. 30 fps, 1280x720 landscape; the portrait cut is derived by
build_umbrella (series pattern) and carries the same content.
Text: white (data colors exempt), Title Case headlines, chips timed
to timings.json sentence windows, top-zone text gated clear of the
build's header pill for the first ~3 s of every beat."""
import json, math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips"); FRAMES = os.path.join(HERE, "frames_anim")
os.makedirs(CLIPS, exist_ok=True); os.makedirs(FRAMES, exist_ok=True)
W, H = 1280, 720
BG = (12, 12, 16); FG = (245, 245, 245); MUT = (175, 175, 170)
PANEL = (20, 20, 27); EDGE = (84, 84, 96)
RED = (255, 70, 60); GREEN = (70, 220, 110); BLUE = (80, 140, 255)
FPS = 30; ATEMPO = 0.92
TAIL_PAD = {1: 0.44, 2: 0.29, 3: 0.16}  # patched after take measurement

def _font(name, size):
    for base in (os.path.join(HERE, "fonts"), "/usr/share/fonts/truetype/dejavu"):
        p = os.path.join(base, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.truetype(name, size)
def FB(s): return _font("DejaVuSans-Bold.ttf", s)
def FR(s): return _font("DejaVuSans.ttf", s)
def clamp(u): return min(1.0, max(0.0, u))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
_scratch = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
def tw(f, t): return _scratch.textlength(t, font=f)

def seg_dur(idx):
    p = os.path.join(HERE, "audio-umbrella", f"beat{idx}.mp3")
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "json", p], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"]) / ATEMPO + TAIL_PAD.get(idx, 0.0)

_ANCH = {}
def anchors(idx):
    if idx not in _ANCH:
        tj = json.load(open(os.path.join(HERE, "timings.json")))
        _ANCH[idx] = [s["start"] for s in tj["beats"][idx - 1]["sentences"]]
    return _ANCH[idx]

HDR_CLEAR = 3.0
def hdr_gate(t, fade=0.8): return ease((t - HDR_CLEAR) / fade)

def text_a(im, xy, text, font, fill, alpha=1.0, anchor=None):
    if alpha <= 0: return
    bb = _scratch.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + 4, bb[3] - bb[1] + 4
    tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-bb[0] + 2, -bb[1] + 2), text, font=font, fill=fill + (255,))
    if alpha < 0.999: tmp.putalpha(tmp.split()[3].point(lambda v: int(v * alpha)))
    x, y = xy
    if anchor == "mm": x, y = x - w / 2 + 2, y - h / 2 + 2
    elif anchor == "rm": x, y = x - w + 2, y - h / 2 + 2
    im.alpha_composite(tmp, (int(x) - 2, int(y) - 2))

def chip(im, cx, y, text, font, alpha, fill=FG):
    if alpha <= 0: return
    wdt = tw(font, text) + 44
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    dr.rounded_rectangle([cx - wdt / 2, y - 26, cx + wdt / 2, y + 26], 13,
                         fill=(10, 10, 14, int(200 * alpha)), outline=(120, 120, 130, int(220 * alpha)), width=2)
    im.alpha_composite(ov)
    text_a(im, (cx, y), text, font, fill, alpha, anchor="mm")

def cover(img, w=W, h=H):
    iw, ih = img.size; sc = max(w / iw, h / ih)
    img = img.resize((int(iw * sc) + 1, int(ih * sc) + 1), Image.LANCZOS)
    x = (img.size[0] - w) // 2; y = (img.size[1] - h) // 2
    return img.crop((x, y, x + w, y + h)).convert("RGB")

FACADE = cover(Image.open(os.path.join(HERE, "plates", "facade.jpg")))
FOLIAGE = cover(Image.open(os.path.join(HERE, "plates", "foliage.jpg")))
FOL = np.asarray(FOLIAGE).astype(np.float32)

def render(idx, fn):
    d = seg_dur(idx); n = int(math.ceil(d * FPS)) + 2
    fd = os.path.join(FRAMES, f"beat{idx}"); os.makedirs(fd, exist_ok=True)
    for old in os.listdir(fd): os.remove(os.path.join(fd, old))
    for k in range(n):
        fn(k / FPS).convert("RGB").save(os.path.join(fd, f"{k:04d}.png"))
        if k % 300 == 0: print(f"  beat{idx} frame {k}/{n}", flush=True)
    out = os.path.join(CLIPS, f"beat{idx}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i",
                    os.path.join(fd, "%04d.png"), "-c:v", "libx264", "-pix_fmt",
                    "yuv420p", "-r", "30", out], check=True)
    print("animated clip", out, f"({n} frames, {n / FPS:.2f}s)")

# ---------------- Beat 1: plate + photosite grid + brightness patch ----------------
def beat1(t):
    A = anchors(1); d = seg_dur(1)
    im = FACADE.convert("RGBA")
    # photosite grid fades in from sentence 2
    ga = ease((t - A[1]) / 2.0) * 0.55
    if ga > 0:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
        step = 40
        for x in range(0, W + 1, step): dr.line([(x, 0), (x, H)], fill=(255, 255, 255, int(120 * ga)), width=1)
        for y in range(0, H + 1, step): dr.line([(0, y), (W, y)], fill=(255, 255, 255, int(120 * ga)), width=1)
        im.alpha_composite(ov)
    # magnified patch: wells as pure brightness counts (from sentence 3)
    pa = ease_out((t - A[2]) / 1.2)
    if pa > 0:
        px, py, cell, n = 700, 300, 52, 6
        pw = cell * n
        patch = FACADE.crop((120, 120, 120 + 312, 120 + 312)).resize((312, 312))
        lum = np.asarray(patch.convert("L")).astype(float)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
        dr.rounded_rectangle([px - 14, py - 44, px + pw + 14, py + pw + 14], 12,
                             fill=(8, 8, 12, int(215 * pa)), outline=(140, 140, 150, int(255 * pa)), width=2)
        im.alpha_composite(ov)
        cells = Image.new("RGBA", (pw, pw), (0, 0, 0, 0)); cd = ImageDraw.Draw(cells)
        for r in range(n):
            for c in range(n):
                v = int(lum[r * 52 + 26, c * 52 + 26])
                cd.rectangle([c * cell + 1, r * cell + 1, (c + 1) * cell - 1, (r + 1) * cell - 1],
                             fill=(v, v, v, int(255 * pa)))
                cd.rectangle([c * cell + 1, r * cell + 1, (c + 1) * cell - 1, (r + 1) * cell - 1],
                             outline=(200, 200, 200, int(160 * pa)))
        im.alpha_composite(cells, (px, py))
        dr = ImageDraw.Draw(im)
        shown = [(0, 1), (1, 3), (2, 0), (3, 4), (4, 2), (5, 5)]
        for (r, c) in shown:
            v = int(lum[r * 52 + 26, c * 52 + 26])
            text_a(im, (px + c * cell + cell / 2, py + r * cell + cell / 2), str(v),
                   FB(20), FG, pa, anchor="mm")
        text_a(im, (px + pw / 2, py - 22), "Photosites Count Brightness Only", FB(22), FG, pa, anchor="mm")
    # closing line (sentence 5-6): the filter sheet arrives
    ca = ease((t - A[4]) / 1.5)
    if ca > 0:
        cols = {(0, 0): RED, (0, 1): GREEN, (1, 0): GREEN, (1, 1): BLUE}
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
        step = 40
        for yy in range(0, H, step):
            for xx in range(0, W, step):
                col = cols[((yy // step) % 2, (xx // step) % 2)]
                dr.rectangle([xx + 1, yy + 1, xx + step - 1, yy + step - 1],
                             fill=col + (int(70 * ca),))
        im.alpha_composite(ov)
        chip(im, 330, 640, "One Filter per Photosite", FB(26), ca * hdr_gate(t))
    return im

# ---------------- Beat 2: 2x2 tile -> mosaic, proportion + patent chips ----------------
def tile_cells(dr, x, y, s, alpha=1.0):
    cells = [(RED, "R"), (GREEN, "G"), (GREEN, "G"), (BLUE, "B")]
    for k, (col, lab) in enumerate(cells):
        cx, cy = x + (k % 2) * s, y + (k // 2) * s
        dr.rounded_rectangle([cx + 3, cy + 3, cx + s - 3, cy + s - 3], 10,
                             fill=col + (int(235 * alpha),))
        text_a(dr._image if hasattr(dr, "_image") else None, (0, 0), "", FB(10), FG, 0) if False else None
    return cells

def beat2(t):
    A = anchors(2)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([40, 130, 1240, 690], 16, fill=PANEL + (255,), outline=EDGE + (255,), width=2)
    text_a(im, (640, 168), "The Bayer Mosaic", FB(30), FG, hdr_gate(t), anchor="mm")
    # big 2x2 tile, centre-left
    s = 150; x0, y0 = 190, 250
    cells = [(RED, "R"), (GREEN, "G"), (GREEN, "G"), (BLUE, "B")]
    for k, (col, lab) in enumerate(cells):
        cx, cy = x0 + (k % 2) * s, y0 + (k // 2) * s
        dr.rounded_rectangle([cx + 4, cy + 4, cx + s - 4, cy + s - 4], 12, fill=col + (255,))
        text_a(im, (cx + s / 2, cy + s / 2), lab, FB(54), (10, 10, 10), 1.0, anchor="mm")
    # mosaic repeats to the right from sentence 3
    ma = ease((t - A[2]) / 2.5)
    if ma > 0:
        ms = 50; mx, my = 620, 250; cols_n, rows_n = 10, 6
        for r in range(rows_n):
            for c in range(cols_n):
                col = cells[(r % 2) * 2 + (c % 2)][0]
                dr.rounded_rectangle([mx + c * ms + 2, my + r * ms + 2, mx + (c + 1) * ms - 2, my + (r + 1) * ms - 2],
                                     6, fill=col + (int(235 * ma),))
    # proportion chips on sentence 3
    pa = ease((t - A[2] - 0.5) / 1.0)
    chip(im, 640, 640 - 52, "Half Green · A Quarter Red · A Quarter Blue", FB(25), pa)
    # patent chip lands on the spoken patent sentence (sentence 2)
    ka = ease((t - A[1]) / 0.8) * (1 - ease((t - A[2]) / 0.8))
    chip(im, 640, 96 + 0, "Bryce Bayer · Eastman Kodak · 1975", FB(24), ka * hdr_gate(t))
    # luminance / chrominance labels, sentence 5
    la = ease((t - A[4]) / 1.0)
    if la > 0:
        text_a(im, (265, 590), "Green = Luminance", FB(24), GREEN, la, anchor="mm")
        text_a(im, (880, 590), "Red and Blue = Chrominance", FB(24), FG, la, anchor="mm")
    return im

# ---------------- Beat 3: channel fields + arithmetic + family row ----------------
def sampled_field(chan, cell):
    """Sparse sampling render: keep only photosites of one Bayer channel,
    each shown as a solid cell of its measured value in that channel."""
    small_h, small_w = H // cell, W // cell
    out = np.zeros((small_h, small_w, 3), dtype=np.float32)
    yy, xx = np.mgrid[0:small_h, 0:small_w]
    is_r = (yy % 2 == 0) & (xx % 2 == 0); is_b = (yy % 2 == 1) & (xx % 2 == 1)
    is_g = ~(is_r | is_b)
    mask = {"r": is_r, "g": is_g, "b": is_b}[chan]
    ci = {"r": 0, "g": 1, "b": 2}[chan]
    block = FOL.reshape(small_h, cell, small_w, cell, 3).mean(axis=(1, 3))
    vals = block[:, :, ci]
    col = np.zeros(3); col[ci] = 1.0
    out[mask] = vals[mask][:, None] * col[None, :]
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((W, H), Image.NEAREST)
    return img

def beat3(t):
    A = anchors(3); d = seg_dur(3)
    im = Image.new("RGBA", (W, H), BG + (255,))
    fam_start = A[4]  # family sentence
    if t < fam_start:
        # three sparse channel fields side by side
        fields = [("g", "Green — Dense Checkerboard", GREEN), ("r", "Red — Sparse Grid", RED),
                  ("b", "Blue — Sparse Grid", BLUE)]
        pw = 400
        for k, (ch, lab, col) in enumerate(fields):
            f = sampled_field(ch, 16).resize((pw, 400), Image.NEAREST)
            x = 30 + k * (pw + 20)
            im.alpha_composite(f.convert("RGBA"), (x, 170))
            text_a(im, (x + pw / 2, 600), lab, FB(21), col, hdr_gate(t), anchor="mm")
        text_a(im, (640, 140), "What the Sensor Actually Measures", FB(28), FG, hdr_gate(t), anchor="mm")
        aa = ease((t - A[1]) / 1.0)
        chip(im, 640, 655, "24 Megapixels → 12 Million Green · 6 Million Red · 6 Million Blue", FB(23), aa)
    else:
        fa = ease_out((t - fam_start) / 1.0)
        text_a(im, (640, 150), "One Family of Mosaics", FB(30), FG, fa, anchor="mm")
        # family row at one scale: Bayer 2x2, X-Trans 6x6, Quad fours, Foveon stack
        y0 = 230; s = 34
        # Bayer
        x = 70; cells = [(RED,), (GREEN,), (GREEN,), (BLUE,)]
        dr = ImageDraw.Draw(im)
        for k in range(4):
            dr.rectangle([x + (k % 2) * s * 2, y0 + (k // 2) * s * 2, x + (k % 2) * s * 2 + s * 2 - 3,
                          y0 + (k // 2) * s * 2 + s * 2 - 3], fill=cells[k][0] + (int(255 * fa),))
        text_a(im, (x + s * 2, y0 + 250), "Bayer 2×2", FB(23), FG, fa, anchor="mm")
        # X-Trans 6x6: verified pattern — every row and column holds
        # all three colors (asserted at authoring time).
        x = 330
        pat = [[0, 1, 0, 0, 2, 0], [2, 0, 0, 1, 0, 0], [0, 0, 2, 0, 0, 1],
               [0, 0, 1, 0, 0, 2], [0, 2, 0, 0, 1, 0], [1, 0, 0, 2, 0, 0]]
        cols3 = [GREEN, RED, BLUE]
        for r in range(6):
            for c in range(6):
                dr.rectangle([x + c * s, y0 + r * s, x + (c + 1) * s - 3, y0 + (r + 1) * s - 3],
                             fill=cols3[pat[r][c]] + (int(255 * fa),))
        text_a(im, (x + 3 * s, y0 + 250), "X-Trans 6×6", FB(23), FG, fa, anchor="mm")
        # Quad Bayer: grouped fours
        x = 640
        quads = [(GREEN, 0, 0), (RED, 1, 0), (BLUE, 0, 1), (GREEN, 1, 1)]
        for col, qx, qy in quads:
            for r in range(2):
                for c in range(2):
                    dr.rectangle([x + (qx * 2 + c) * s, y0 + (qy * 2 + r) * s,
                                  x + (qx * 2 + c + 1) * s - 3, y0 + (qy * 2 + r + 1) * s - 3],
                                 fill=col + (int(255 * fa),))
        text_a(im, (x + 2 * s, y0 + 250), "Quad Bayer", FB(23), FG, fa, anchor="mm")
        # Foveon vertical stack
        x = 950
        for k, col in enumerate((BLUE, GREEN, RED)):
            dr.rectangle([x, y0 + k * 62, x + 200, y0 + k * 62 + 52], fill=col + (int(255 * fa),))
        text_a(im, (x + 100, y0 + 250), "Foveon Stack", FB(23), FG, fa, anchor="mm")
        ba = ease((t - A[7]) / 1.0)
        chip(im, 640, 620, "One Sensor · One Color per Site", FB(25), ba)
    return im

# ---------------- Beat 4: light budget + grayscale mosaic close ----------------
def beat4(t):
    A = anchors(4)
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    close_start = A[3]
    if t < close_start:
        text_a(im, (640, 140), "Color Is Bought with Sensitivity", FB(30), FG, hdr_gate(t), anchor="mm")
        rows = [(RED, "Red Filter", 0), (GREEN, "Green Filter", 1), (BLUE, "Blue Filter", 2)]
        comps = [(RED, "Red"), (GREEN, "Green"), (BLUE, "Blue")]
        for ri, (fcol, flab, keep) in enumerate(rows):
            y = 230 + ri * 150
            # white bar of light arriving
            dr.rectangle([70, y, 420, y + 54], fill=(245, 245, 245, 255))
            text_a(im, (245, y + 27), "Incoming Light", FR(19), (10, 10, 10), 1.0, anchor="mm") if ri == 0 else None
            # filter cell
            dr.rounded_rectangle([480, y - 6, 580, y + 60], 10, fill=fcol + (255,))
            text_a(im, (530, y + 27), flab.split()[0], FB(22), (10, 10, 10), 1.0, anchor="mm")
            # components after the filter: kept passes bright, others absorbed/dimmed
            for ci, (ccol, clab) in enumerate(comps):
                cx = 640 + ci * 190
                if ci == keep:
                    dr.rectangle([cx, y, cx + 130, y + 54], fill=ccol + (255,))
                    text_a(im, (cx + 65, y + 80), clab + " Passes", FR(19), FG, 1.0, anchor="mm")
                else:
                    dim = tuple(int(ccol[k] * 0.22 + BG[k] * 0.78) for k in range(3))
                    dr.rectangle([cx, y, cx + 130, y + 54], fill=dim + (255,))
                    text_a(im, (cx + 65, y + 80), clab + " Absorbed", FR(19), MUT, 1.0, anchor="mm")
            text_a(im, (90, y + 88), flab, FB(21), fcol, 1.0)
        aa = ease((t - A[1]) / 1.0)
        chip(im, 640, 690 - 12, "Roughly Two-Thirds of the Light Is Turned Away", FB(24), aa)
    else:
        # computed grayscale mosaic render of the foliage plate
        cell = 8; sh, sw = H // cell, W // cell
        yy, xx = np.mgrid[0:sh, 0:sw]
        is_r = (yy % 2 == 0) & (xx % 2 == 0); is_b = (yy % 2 == 1) & (xx % 2 == 1); is_g = ~(is_r | is_b)
        block = FOL.reshape(sh, cell, sw, cell, 3).mean(axis=(1, 3))
        vals = np.where(is_r, block[:, :, 0], np.where(is_b, block[:, :, 2], block[:, :, 1]))
        gray = np.stack([vals] * 3, axis=2)
        im = Image.fromarray(np.clip(gray, 0, 255).astype(np.uint8)).resize((W, H), Image.NEAREST).convert("RGBA")
        # zoomed corner inset: checkerboard visible
        zoom = Image.fromarray(np.clip(gray, 0, 255).astype(np.uint8)).crop((0, 0, 60, 45)).resize((360, 270), Image.NEAREST)
        dr = ImageDraw.Draw(im)
        dr.rectangle([896, 426, 1264, 704], outline=(255, 255, 255, 255), width=3)
        im.alpha_composite(zoom.convert("RGBA"), (900, 430))
        ca = ease((t - close_start) / 1.0)
        chip(im, 420, 90, "A Checkerboard of Single-Color Measurements", FB(25), ca * hdr_gate(t))
        na = ease((t - A[6]) / 0.8)
        chip(im, 640, 660, "Next: Demosaicing", FB(27), na)
    return im

if __name__ == "__main__":
    render(1, beat1); render(2, beat2); render(3, beat3); render(4, beat4)
    print("CLIPS DONE")
