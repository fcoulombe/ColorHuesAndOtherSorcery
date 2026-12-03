#!/usr/bin/env python3
"""Mock up 3 Facebook Page cover variants for CHAOS (1640x924).

Base: the label-free master art (cover-art-video.png), blurred and
darkened full-bleed -- the same treatment the series sting uses behind
the acrostic. All text is drawn programmatically (PIL, DejaVu) in the
series lockup style: acrostic words bold white with orange first
letters reading CHAOS, orange rule under "Sorcery".

Layout rule (Facebook mobile crop): everything that must survive the
centre crop lives inside x 408..1232, y 306..618 (the central
824x312). The bottom-left stays clear of the desktop profile picture.

Text is composed on a transparent layer, its true ink bbox measured
with getbbox(), and the layer shifted so the ink lands centred in the
crop band -- fit is verified, not estimated (v2's taglines sit in a
right-hand column so the lockup keeps its full size).

Variants:
  1 acrostic only, centred
  2 acrostic (left column) + tagline lines (right column)
  3 acrostic centred + bottom strip of the Ep1-Ep4 portrait cards
  4 acrostic centred over the tile motif tiled horizontally in a
    repeating RED -> GREEN -> BLUE column cycle (owner's direction)
  5 acrostic centred over the LOGO art itself, tiled 3 times across
    the width, hue-rotated into red / green / blue colourways
    (owner's correction of variant 4: "grab the pattern of the logo,
    tile it 3 times, red green and blue")

Also writes an 824x312 centre-crop preview per variant.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "publishing", "assets")
ART = os.path.join(ROOT, "cover-art-video.png")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W, H = 1640, 924
CX = W // 2                      # 820
BAND = (408, 306, 1232, 618)     # mobile centre-crop box
BAND_MID_Y = (BAND[1] + BAND[3]) // 2
ORANGE = (255, 128, 0)
WHITE = (245, 245, 245)
TAG = (228, 228, 233)
ACRO = ("Color", "Hues", "And", "Other", "Sorcery")


def background():
    raw = Image.open(ART).convert("RGB")
    bg = raw.resize((1640, 1640)).crop((0, 358, 1640, 1282))
    bg = bg.filter(ImageFilter.GaussianBlur(11))
    return ImageEnhance.Brightness(bg).enhance(0.38)


def ink(dr, text, font):
    x0, y0, x1, y1 = dr.textbbox((0, 0), text, font=font)
    return x1 - x0, y1 - y0, x0, y0


def draw_lockup(dr, font, pitch, x_ink, top_ink, rule_gap=9, rule_h=5):
    """Acrostic with ink top-left at (x_ink, top_ink); words
    left-aligned so the orange initials read CHAOS. Returns
    (block_width, ink_bottom_including_rule)."""
    blockw = max(ink(dr, w, font)[0] for w in ACRO)
    for i, word in enumerate(ACRO):
        _, _, bx, by = ink(dr, word, font)
        y = top_ink + i * pitch - by
        lw = dr.textlength(word[0], font=font)
        dr.text((x_ink - bx, y), word[0], font=font, fill=ORANGE + (255,))
        dr.text((x_ink - bx + lw, y), word[1:], font=font,
                fill=WHITE + (255,))
    _, inkh, _, _ = ink(dr, "Sorcery", font)
    bottom = top_ink + 4 * pitch + inkh
    dr.rectangle([x_ink, bottom + rule_gap, x_ink + blockw,
                  bottom + rule_gap + rule_h], fill=ORANGE + (255,))
    return blockw, bottom + rule_gap + rule_h


def place(bg, layer, target_cx=None, target_left=None):
    """Shift-paste layer so its ink bbox is centred vertically in the
    crop band and (optionally) centred at target_cx or left-aligned
    at target_left. Returns the measured ink bbox after placement."""
    bb = layer.getbbox()
    dy = BAND_MID_Y - (bb[1] + bb[3]) // 2
    if target_cx is not None:
        dx = target_cx - (bb[0] + bb[2]) // 2
    elif target_left is not None:
        dx = target_left - bb[0]
    else:
        dx = 0
    out = bg.copy()
    out.paste(layer, (dx, dy), layer)
    placed = (bb[0] + dx, bb[1] + dy, bb[2] + dx, bb[3] + dy)
    return out.convert("RGB"), placed


def check(name, bb):
    ok = (bb[0] >= BAND[0] and bb[2] <= BAND[2]
          and bb[1] >= BAND[1] and bb[3] <= BAND[3])
    print(f"{name}: ink bbox {bb} inside crop band: {ok}")
    return ok


def crop_preview(im, name):
    im.crop((BAND[0], BAND[1], BAND[2], BAND[3])).save(
        os.path.join(ASSETS, name))


def variant1():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FB, 54)
    draw_lockup(dr, font, 59, x_ink=600, top_ink=100)
    im, bb = place(background().convert("RGBA"), layer, target_cx=CX)
    check("variant1", bb)
    out = os.path.join(ASSETS, "facebook-cover-variant-1-acrostic.png")
    im.save(out)
    crop_preview(im, "facebook-cover-variant-1-acrostic-crop.png")
    return out


def variant2():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FB, 54)
    draw_lockup(dr, font, 59, x_ink=440, top_ink=100)
    tag_font = ImageFont.truetype(FR, 30)
    lines = ("Explaining the complicated", "science of color", None,
             "New episode every week")
    y = 100 + 58                     # tag block starts a little lower
    for line in lines:
        if line is None:
            y += 22
            continue
        _, _, bx, by = ink(dr, line, tag_font)
        dr.text((740 - bx, y - by), line, font=tag_font, fill=TAG + (255,))
        y += 44
    im, bb = place(background().convert("RGBA"), layer, target_left=440)
    check("variant2", bb)
    out = os.path.join(ASSETS, "facebook-cover-variant-2-tagline.png")
    im.save(out)
    crop_preview(im, "facebook-cover-variant-2-tagline-crop.png")
    return out


def variant3():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FB, 54)
    draw_lockup(dr, font, 59, x_ink=600, top_ink=100)
    im, bb = place(background().convert("RGBA"), layer, target_cx=CX)
    check("variant3 lockup", bb)
    im = im.convert("RGB")
    dr = ImageDraw.Draw(im)
    th = 236
    tw = round(720 * th / 1280)          # 133
    gap = 14
    x = CX - (4 * tw + 3 * gap) // 2
    y = H - 28 - th                      # 660..896
    for n in (1, 2, 3, 4):
        p = os.path.join(ASSETS, f"ep{n}-reel-cover-introcard.png")
        t = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        im.paste(t, (x, y))
        dr.rectangle([x, y, x + tw - 1, y + th - 1],
                     outline=(232, 232, 232), width=2)
        x += tw + gap
    out = os.path.join(ASSETS, "facebook-cover-variant-3-episodes.png")
    im.save(out)
    crop_preview(im, "facebook-cover-variant-3-episodes-crop.png")
    return out


def _shade(rgb, f):
    return tuple(max(6, min(255, round(c * f))) for c in rgb)


def rgb_tiles_background():
    """Variant 4 background: the cover art's concentric-square tile
    motif, drawn programmatically and tiled in a repeating
    RED -> GREEN -> BLUE cycle, column by column (every row repeats
    the same cycle, so the RGB sequence reads horizontally). Each
    tile is 5 nested squares stepping from a dark outer ring to the
    family's vivid centre, separated by dark grout like the art.
    The field is darkened overall, with a radial pool of extra dark
    behind the centred lockup so the white acrostic stays legible."""
    tile = 164                      # 10 columns exactly across 1640
    half = 3                        # grout half-width (px)
    grout = (16, 12, 10)
    fams = ((255, 44, 32),          # red family
            (36, 205, 64),          # green family
            (48, 96, 255))          # blue family
    ring_f = (0.30, 0.48, 0.66, 0.84, 1.00)
    bg = Image.new("RGB", (W, H), grout)
    dr = ImageDraw.Draw(bg)
    inner = tile - 2 * half
    step = inner / (2 * len(ring_f))
    for y0 in range(0, H, tile):
        for col in range(W // tile):
            base = fams[col % 3]
            x0 = col * tile
            for i, f in enumerate(ring_f):
                inset = half + round(i * step)
                dr.rectangle([x0 + inset, y0 + inset,
                              x0 + tile - inset - 1,
                              y0 + tile - inset - 1],
                             fill=_shade(base, f))
    bg = ImageEnhance.Brightness(bg).enhance(0.62)
    # radial dark overlay, heaviest at the lockup (canvas centre of
    # the crop band): quarter-size mask, ellipses stacked large ->
    # small with rising value, then upscaled and softened.
    qw, qh = W // 4, H // 4
    mask = Image.new("L", (qw, qh), 0)
    md = ImageDraw.Draw(mask)
    for k in range(28, 0, -1):
        frac = k / 28
        rx, ry = 300 * frac, 175 * frac
        md.ellipse([qw / 2 - rx, qh / 2 - ry, qw / 2 + rx, qh / 2 + ry],
                   fill=int(150 * (1 - frac)))
    mask = mask.resize((W, H), Image.BICUBIC).filter(
        ImageFilter.GaussianBlur(30))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    dark.putalpha(mask)
    out = bg.convert("RGBA")
    out.alpha_composite(dark)
    return out


def variant4():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FB, 54)
    draw_lockup(dr, font, 59, x_ink=600, top_ink=100)
    im, bb = place(rgb_tiles_background(), layer, target_cx=CX)
    check("variant4", bb)
    out = os.path.join(ASSETS, "facebook-cover-variant-4-rgb-tiles.png")
    im.save(out)
    crop_preview(im, "facebook-cover-variant-4-rgb-tiles-crop.png")
    return out


def hue_shift(im, deg):
    """Rotate every pixel's hue by deg degrees (PIL HSV: the H band
    is hue * 255/360, shifted with a lookup table). Saturation and
    value are untouched, so near-white/grey/black parts of the art
    stay near-neutral -- the three colourways remain the same logo."""
    lut = [round((h * 360 / 255 + deg) % 360 * 255 / 360)
           for h in range(256)]
    hsv = im.convert("HSV")
    hh, ss, vv = hsv.split()
    return Image.merge("HSV", (hh.point(lut), ss, vv)).convert("RGB")


def dark_pool(rgba):
    """Soft radial pool of extra darkness centred on the crop band,
    so the white acrostic stays legible over bright art (same
    treatment as variant 4's background)."""
    qw, qh = W // 4, H // 4
    mask = Image.new("L", (qw, qh), 0)
    md = ImageDraw.Draw(mask)
    for k in range(28, 0, -1):
        frac = k / 28
        rx, ry = 300 * frac, 175 * frac
        md.ellipse([qw / 2 - rx, qh / 2 - ry, qw / 2 + rx, qh / 2 + ry],
                   fill=int(150 * (1 - frac)))
    mask = mask.resize((W, H), Image.BICUBIC).filter(
        ImageFilter.GaussianBlur(30))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    dark.putalpha(mask)
    out = rgba.copy()
    out.alpha_composite(dark)
    return out


def logo_rgb_background():
    """Variant 5 background: the logo art itself (cover-art-video.png)
    tiled THREE times across the width, hue-rotated into a red, a
    green and a blue colourway of the same logo. The art's dominant
    orange sits at hue ~30 deg, so the shifts are -30 (red, ~0 deg),
    +90 (green, ~120 deg) and -150 (blue, ~240 deg) -- the same
    hue-shift approach the intro cards use. Panels are 547px squares
    spanning the full width, vertically centred, on a field sampled
    from the art's own near-black corners/grout. Panels are darkened
    slightly and pooled darker behind the lockup for legibility."""
    art = Image.open(ART).convert("RGB")
    w, h = art.size
    corners = [art.getpixel(p) for p in
               ((5, 5), (w - 6, 5), (5, h - 6), (w - 6, h - 6))]
    field = tuple(sum(c[i] for c in corners) // 4 for i in range(3))
    base = art.resize((1094, 1094), Image.LANCZOS)
    panel = W // 3 + 1                       # 547
    y0 = (H - panel) // 2                    # 188: vertically centred
    bg = Image.new("RGB", (W, H), field)
    for i, deg in enumerate((-30, 90, -150)):
        p = hue_shift(base, deg).resize((panel, panel), Image.LANCZOS)
        p = ImageEnhance.Brightness(p).enhance(0.82)
        bg.paste(p, (i * (W // 3), y0))
    return dark_pool(bg.convert("RGBA"))


def variant5():
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FB, 54)
    draw_lockup(dr, font, 59, x_ink=600, top_ink=100)
    im, bb = place(logo_rgb_background(), layer, target_cx=CX)
    check("variant5", bb)
    out = os.path.join(ASSETS, "facebook-cover-variant-5-logo-rgb.png")
    im.save(out)
    crop_preview(im, "facebook-cover-variant-5-logo-rgb-crop.png")
    return out


if __name__ == "__main__":
    for fn in (variant1, variant2, variant3, variant4, variant5):
        print("wrote", fn())
