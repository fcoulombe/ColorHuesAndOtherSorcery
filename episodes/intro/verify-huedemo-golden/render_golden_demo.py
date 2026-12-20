#!/usr/bin/env python3
"""GOLDEN-ANGLE hue demo driver (Nov 28, 2026) — DEMO ONLY.

Renders one portrait intro card per episode with hue(n) =
((n - 1) * 137.508) mod 360, by IMPORTING build-tools/make_intro_cards.py
and calling make_card() with an explicit hue and a demo out_path.
The production EPISODE_HUES table is never read for values and never
modified; no production card is written (all outputs land in this
folder). Then extracts the settled frame (6.5 s, same moment as the
even-wheel demo) per episode and builds the contact strips.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(FILES, "build-tools"))
import make_intro_cards as mic  # noqa: E402

GOLDEN = 137.508
# Episode order (slug list mirrors EPISODE_HUES insertion order).
SLUGS = [
    "intro", "whats-a-color-model", "hsv",
    "lms-pantone-xyz", "color-space", "dynamic-range",
    "ep20-light-perception", "ep9-bt-standards", "ep21-optics-lenses",
    "ep22-display-fundamentals", "ep23-projectors", "ep24-screens",
    "sdr", "ep10-ycbcr", "ep12-dci-p3", "ep13-hdr", "ep25-paint",
]
EVEN_DIR = os.path.join(FILES, "episodes", "intro", "verify-huedemo")
CARDS = os.path.join(HERE, "cards")


def golden_hue(n):
    return round(((n - 1) * GOLDEN) % 360.0, 1)


def tag(n, h):
    return f"ep{n:02d}-portrait-hue{h:05.1f}" if n > 1 else \
        f"ep1-portrait-hue{h:05.1f}"


def even_frame(n):
    """Path of the even-wheel demo frame for episode n."""
    if n == 1:
        return os.path.join(EVEN_DIR, "ep1-portrait-hue000.png")
    h = round((n - 1) * 360.0 / 17.0, 1)
    return os.path.join(EVEN_DIR, f"ep{n:02d}-portrait-hue{h:05.1f}.png")


def main():
    from PIL import Image, ImageDraw, ImageFont
    fb = mic.FB
    fr = mic.FR
    frames = {}   # n -> (frame path, hue, title)
    for n, slug in enumerate(SLUGS, start=1):
        ep_dir = os.path.join(mic.EPS, slug)
        tt = mic.titles_for(ep_dir)
        if not tt:
            raise SystemExit(f"no titles for {slug}")
        label, title = tt
        h = golden_hue(n)
        stem = tag(n, h)
        mp4 = os.path.join(CARDS, stem + ".mp4")
        mic.make_card(ep_dir, "portrait", label, title, hue=h,
                      out_path=mp4)
        png = os.path.join(HERE, stem + ".png")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "6.5",
                        "-i", mp4, "-frames:v", "1", png], check=True)
        frames[n] = (png, h, title)
        print("rendered", stem, title)

    def cell(img_path, line1, line2, w=360, fh=640, band=68):
        im = Image.open(img_path).convert("RGB").resize((w, fh))
        c = Image.new("RGB", (w, fh + band), (12, 12, 14))
        c.paste(im, (0, 0))
        d = ImageDraw.Draw(c)
        f1 = ImageFont.truetype(fb, 26)
        f2 = ImageFont.truetype(fr, 20)
        d.text((10, fh + 6), line1, font=f1, fill=(245, 245, 245))
        d.text((10, fh + 40), line2, font=f2, fill=(170, 170, 180))
        return c

    # Contact strip: 3 cols x 6 rows, episode order (mirrors even demo).
    cw, chh = 360, 640 + 68
    strip = Image.new("RGB", (cw * 3, chh * 6), (12, 12, 14))
    for n in range(1, 18):
        png, h, title = frames[n]
        c = cell(png, f"Ep {n}  ·  hue +{h:.1f}°", title)
        x, y = ((n - 1) % 3) * cw, ((n - 1) // 3) * chh
        strip.paste(c, (x, y))
    strip.save(os.path.join(HERE, "hue-strip-golden-17episodes.png"))
    print("strip done", strip.size)

    # Side-by-side compare, Episodes 1-6: even (left) vs golden (right).
    comp = Image.new("RGB", (cw * 2, chh * 6), (12, 12, 14))
    for n in range(1, 7):
        png, h, title = frames[n]
        eh = round((n - 1) * 360.0 / 17.0, 1)
        left = cell(even_frame(n), f"Ep {n} · EVEN +{eh:.1f}°", title)
        right = cell(png, f"Ep {n} · GOLDEN +{h:.1f}°", title)
        comp.paste(left, (0, (n - 1) * chh))
        comp.paste(right, (cw, (n - 1) * chh))
    comp.save(os.path.join(HERE, "compare-even-vs-golden-ep1-6.png"))
    print("compare done", comp.size)


if __name__ == "__main__":
    sys.exit(main())
