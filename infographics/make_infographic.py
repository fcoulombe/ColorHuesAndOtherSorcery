#!/usr/bin/env python3
"""Series infographics for Color, Hues, And Other Sorcery.

One tall portrait PNG per episode (the whole episode on one page), plus
optional per-section cards for the densest sections — another way for
viewers to absorb an episode without watching it.

Data-driven: EPISODES / SECTION_CARDS below carry all copy and visual
specs per episode; the layout engine is episode-agnostic, so the
Episodes 2-17 rollout is data entry, not new code. All copy must come
from the episode itself (panels.py / overlays.py / the English SRT) —
no invented facts, numbers or examples.

Look: dark background like the episode panels (16,16,20), white text,
series orange accent sampled from the settled intro-card frame
(252,126,0 — the same family as panels.py ACC 255,128,0), Inter
SemiBold (bundled, build-tools/fonts/). The accent is parameterized by
the intro-card hue table (EPISODE_HUES in build-tools/make_intro_cards.py):
if the owner approves per-episode hues, each episode's infographic
accent rotates with its card. Ep1 = 0 degrees = series orange.

Section titles are the episode's on-screen headers (overlays.py
HEADERS, = the YouTube chapter names). A section whose beat carries no
header by owner ruling (Ep1's third beat) is covered under a content
title from the episode's own panels — never the removed manuscript
name. No planning language anywhere: sections carry topic names only.

Usage: python3 make_infographic.py [slug ...]   (default: ep1-intro)
"""
import colorsys
import importlib.util
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                       # files/
FONT_PATH = os.path.join(ROOT, "build-tools", "fonts", "Inter-SemiBold.ttf")
CARDS_PY = os.path.join(ROOT, "build-tools", "make_intro_cards.py")

W = 1080
MARGIN = 64
CW = W - 2 * MARGIN                                # 952 content width
BG = (16, 16, 20)
BOX = (26, 26, 32)
BOX_LINE = (62, 62, 68)
FG = (245, 245, 242)
BODY = (230, 230, 226)
MUT = (172, 172, 168)
BASE_ACCENT = (252, 126, 0)   # sampled from intro-card-portrait.mp4 settled frame

_font_cache = {}


def F(size):
    if size not in _font_cache:
        _font_cache[size] = ImageFont.truetype(FONT_PATH, size)
    return _font_cache[size]


def _episode_hues():
    try:
        spec = importlib.util.spec_from_file_location("make_intro_cards", CARDS_PY)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.EPISODE_HUES
    except Exception:
        return {}


EPISODE_HUES = _episode_hues()


def accent_for(slug):
    """Series accent, hue-rotated by the episode's intro-card hue."""
    deg = EPISODE_HUES.get(slug, 0.0)
    if not deg:
        return BASE_ACCENT
    h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in BASE_ACCENT))
    h = (h + deg / 360.0) % 1.0
    return tuple(round(c * 255) for c in colorsys.hsv_to_rgb(h, s, v))


def wrap(dr, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(dr, x, y, text, size, fill, maxw, pitch=None):
    """Wrapped text at (x, y); returns the y just past the last line."""
    f = F(size)
    pitch = pitch or round(size * 1.42)
    for ln in wrap(dr, text, f, maxw):
        dr.text((x, y), ln, font=f, fill=fill)
        y += pitch
    return y


# ------------------------------------------------------------------
# Visuals — small real diagrams, drawn from the episode's own panel
# language (episodes/ep1-intro/panels.py), never decoration.
# ------------------------------------------------------------------

def draw_arrow(dr, x, y, length, accent):
    dr.line([x, y, x + length - 12, y], fill=accent, width=5)
    dr.polygon([(x + length - 14, y - 9), (x + length, y), (x + length - 14, y + 9)],
               fill=accent)


def draw_chain(dr, x, y, labels, accent, mode="plain"):
    """The pipeline chain: Camera -> File -> GPU / API -> Display.
    mode "plain": boxes + arrows. "drift": a swatch above each box,
    hue drifting at every hop. "locked": identical accent swatches and
    a lock under each box. Returns height used."""
    n = len(labels)
    gap = 48
    bw = (CW - (n - 1) * gap) // n
    bh = 78
    top = y
    if mode == "drift":
        # one red, read four ways: hue walks and saturation fades per hop
        for i in range(n):
            h, s, v = colorsys.rgb_to_hsv(0.90, 0.16, 0.13)
            c = colorsys.hsv_to_rgb((h + i * 0.055) % 1.0, s - i * 0.10, v + i * 0.03)
            c = tuple(round(cc * 255) for cc in c)
            bx = x + i * (bw + gap)
            dr.rounded_rectangle([bx, y, bx + bw, y + 30], 6, fill=c)
        y += 46
    if mode == "locked":
        for i in range(n):
            bx = x + i * (bw + gap)
            dr.rounded_rectangle([bx, y, bx + bw, y + 30], 6, fill=accent)
        y += 46
    lf = F(29)
    for i, lab in enumerate(labels):
        bx = x + i * (bw + gap)
        dr.rounded_rectangle([bx, y, bx + bw, y + bh], 10, outline=FG, width=3)
        tw = dr.textlength(lab, font=lf)
        dr.text((bx + (bw - tw) / 2, y + (bh - 34) / 2), lab, font=lf, fill=FG)
        if i < n - 1:
            draw_arrow(dr, bx + bw + 7, y + bh // 2, gap - 14, accent)
    y += bh
    if mode == "locked":
        for i in range(n):
            bx = x + i * (bw + gap)
            cx = bx + bw // 2
            dr.arc([cx - 9, y + 12, cx + 9, y + 32], 180, 360, fill=accent, width=3)
            dr.rounded_rectangle([cx - 13, y + 24, cx + 13, y + 48], 4,
                                 outline=accent, width=3)
        y += 58
    return y - top


def draw_shades(dr, x, y, colors, caption):
    """A strip of neighbouring shades (Ep1's panel: eight reds)."""
    n = len(colors)
    gap = 8
    sw = (CW - (n - 1) * gap) // n
    for i, c in enumerate(colors):
        bx = x + i * (sw + gap)
        dr.rounded_rectangle([bx, y, bx + sw, y + 46], 6, fill=c,
                             outline=BOX_LINE, width=1)
    y += 46
    if caption:
        y += 10
        y = text_block(dr, x, y, caption, 26, MUT, CW)
    return y


def _dress_layer(scale, stripes):
    """One striped dress silhouette (shape from panels.py dress())."""
    w, h = int(130 * scale), int(160 * scale)
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    pts = [(40, 0), (80, 0), (72, 55), (105, 150), (15, 150), (48, 55)]
    md.polygon([(px * scale, py * scale) for px, py in pts], fill=255)
    lay = Image.new("RGB", (w, h), (0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for i in range(6):
        xx = (8 + i * 20) * scale
        ld.rectangle([xx, 0, xx + 20 * scale, h], fill=stripes[i % len(stripes)])
    return lay, mask


def draw_dress_pair(im, dr, x, y, scale=0.9):
    """The dress, read two ways: blue + black vs white + gold."""
    blue = [(30, 40, 140), (10, 10, 12)]
    gold = [(245, 242, 235), (205, 165, 60)]
    dw = int(130 * scale)
    total = dw * 2 + 150
    x0 = x + (CW - total) // 2
    pts = [(40, 0), (80, 0), (72, 55), (105, 150), (15, 150), (48, 55)]
    for k, (stripes, lab) in enumerate([(blue, "Blue + black"), (gold, "White + gold")]):
        lay, mask = _dress_layer(scale, stripes)
        dx = x0 + k * (dw + 150)
        im.paste(lay, (dx, y), mask)
        # thin outline so the dark reading still separates from the page
        dr.polygon([(dx + px * scale, y + py * scale) for px, py in pts],
                   outline=(130, 130, 136))
        tw = dr.textlength(lab, font=F(27))
        dr.text((dx + (dw - tw) / 2, y + int(158 * scale) + 8), lab, font=F(27), fill=FG)
    return int(158 * scale) + 48


# ------------------------------------------------------------------
# Page furniture
# ------------------------------------------------------------------

ACROSTIC = ["Color", "Hues", "And", "Other", "Sorcery"]


def draw_acrostic(dr, x, y, accent, size=33, pitch=44):
    f = F(size)
    for word in ACROSTIC:
        dr.text((x, y), word[0], font=f, fill=accent)
        dr.text((x + dr.textlength(word[0], font=f), y), word[1:], font=f, fill=FG)
        y += pitch
    return y


def draw_header(dr, ep, accent):
    """Title first (like the new intro card); acrostic branding beside
    it; accent bar under the title. Returns y past the header."""
    y = 54
    # acrostic, right column
    acro_x = W - MARGIN - 215
    draw_acrostic(dr, acro_x, y + 4, accent)
    # episode title, left, wrapped inside the remaining width
    title_w = acro_x - MARGIN - 40
    y_end = text_block(dr, MARGIN, y, ep["title"], 76, FG, title_w, pitch=90)
    dr.rectangle([MARGIN, y_end + 6, MARGIN + 180, y_end + 12], fill=accent)
    dr.text((MARGIN, y_end + 28), f"Episode {ep['number']}", font=F(27), fill=MUT)
    return max(y_end + 66, y + 5 * 44 + 18)


def draw_footer(dr, y, accent):
    dr.line([MARGIN, y, W - MARGIN, y], fill=BOX_LINE, width=2)
    y += 22
    dr.text((MARGIN, y), "Color, Hues, And Other Sorcery — by François",
            font=F(28), fill=FG)
    y += 40
    dr.text((MARGIN, y), "© 2026 François Coulombe", font=F(25), fill=MUT)
    return y + 34


def draw_chip(dr, x, y, text, accent):
    """The episode's support-chip treatment: dark box, orange left bar."""
    f = F(28)
    lines = wrap(dr, text, f, CW - 56)
    h = len(lines) * 38 + 22
    dr.rounded_rectangle([x, y, x + CW, y + h], 10, fill=BOX)
    dr.rectangle([x, y, x + 7, y + h], fill=accent)
    ty = y + 11
    for ln in lines:
        dr.text((x + 28, ty), ln, font=f, fill=FG)
        ty += 38
    return h


# ------------------------------------------------------------------
# Episode-level graphic
# ------------------------------------------------------------------

def render_episode(slug, ep, outdir):
    accent = accent_for(slug)
    im = Image.new("RGB", (W, 4600), BG)
    dr = ImageDraw.Draw(im)
    y = draw_header(dr, ep, accent)
    heights = []
    for sec in ep["sections"]:
        y0 = y
        # section name with an accent tick
        dr.rectangle([MARGIN, y + 4, MARGIN + 10, y + 44], fill=accent)
        dr.text((MARGIN + 26, y), sec["name"], font=F(41), fill=FG)
        y += 54
        y = text_block(dr, MARGIN, y, sec["takeaway"], 29, BODY, CW, pitch=39)
        if sec.get("visual"):
            y += 10
            y += draw_visual(im, dr, sec["visual"], accent, y)
        if sec.get("line"):
            y += 10
            y = text_block(dr, MARGIN, y, sec["line"], 28, accent, CW, pitch=40)
        if sec.get("chip"):
            y += 12
            y += draw_chip(dr, MARGIN, y, sec["chip"], accent)
        y += 20
        heights.append(y - y0)
        # hairline divider (not after the last section)
        if sec is not ep["sections"][-1]:
            dr.line([MARGIN, y - 15, W - MARGIN, y - 15], fill=(44, 44, 50), width=1)
    y = draw_footer(dr, y + 4, accent)
    im = im.crop((0, 0, W, y))
    out = os.path.join(outdir, f"{slug}-episode-infographic.png")
    im.save(out)
    return out, im.size, heights


def draw_visual(im, dr, spec, accent, y):
    kind = spec["kind"]
    if kind == "chain":
        return draw_chain(dr, MARGIN, y, spec["labels"], accent, spec.get("mode", "plain"))
    if kind == "shades":
        return draw_shades(dr, MARGIN, y, spec["colors"], spec.get("caption")) - y
    if kind == "dress":
        return draw_dress_pair(im, dr, MARGIN, y, spec.get("scale", 0.9))
    raise ValueError(f"unknown visual kind {kind!r}")


# ------------------------------------------------------------------
# Section-level card (one dense section, full page)
# ------------------------------------------------------------------

def render_section_card(slug, card, outdir):
    accent = accent_for(slug)
    im = Image.new("RGB", (W, 4600), BG)
    dr = ImageDraw.Draw(im)
    y = 54
    acro_x = W - MARGIN - 215
    draw_acrostic(dr, acro_x, y + 4, accent)
    title_w = acro_x - MARGIN - 40
    y_end = text_block(dr, MARGIN, y, card["title"], 64, FG, title_w, pitch=82)
    dr.rectangle([MARGIN, y_end + 6, MARGIN + 180, y_end + 12], fill=accent)
    dr.text((MARGIN, y_end + 28), card["kicker"], font=F(27), fill=MUT)
    y = max(y_end + 84, y + 5 * 44 + 24)

    y = text_block(dr, MARGIN, y, card["lead"], 33, BODY, CW, pitch=47)
    y += 30
    for block in card["blocks"]:
        if block.get("caption"):
            y = text_block(dr, MARGIN, y, block["caption"], 28, MUT, CW, pitch=40)
            y += 10
        if block["kind"] == "chain":
            y += draw_chain(dr, MARGIN, y, block["labels"], accent, block.get("mode", "plain"))
        elif block["kind"] == "readers":
            for label, phrase in block["rows"]:
                dr.rectangle([MARGIN, y + 8, MARGIN + 10, y + 42], fill=accent)
                x2 = MARGIN + 26
                dr.text((x2, y), label, font=F(31), fill=FG)
                x2 += dr.textlength(label, font=F(31))
                dr.text((x2, y), " — " + phrase, font=F(31), fill=BODY)
                y += 56
            y -= 8
        y += 26
        if block.get("after"):
            y = text_block(dr, MARGIN, y, block["after"], 28, MUT, CW, pitch=40)
            y += 26
    # bottom line: the section's conclusion, verbatim from the narration
    f = F(36)
    lines = wrap(dr, card["bottom_line"], f, CW - 56)
    h = len(lines) * 51 + 34
    dr.rounded_rectangle([MARGIN, y, MARGIN + CW, y + h], 12, fill=BOX)
    dr.rectangle([MARGIN, y, MARGIN + 7, y + h], fill=accent)
    ty = y + 18
    for ln in lines:
        dr.text((MARGIN + 28, ty), ln, font=f, fill=FG)
        ty += 51
    y += h + 36
    y = draw_footer(dr, y, accent)
    im = im.crop((0, 0, W, y))
    out = os.path.join(outdir, f"{slug}-section-infographic-{card['id']}.png")
    im.save(out)
    return out, im.size


# ------------------------------------------------------------------
# Data — Ep1 pilot. Copy is the episode's own: headers and chips from
# overlays.py, takeaways compressed from panels.py NARR / the SRT.
# ------------------------------------------------------------------

CHAIN_LABELS = ["Camera", "File", "GPU / API", "Display"]
REDS = [(90, 10, 20), (120, 15, 25), (150, 20, 30), (175, 25, 35),
        (200, 30, 40), (220, 40, 45), (235, 55, 55), (250, 75, 70)]

EPISODES = {
    "ep1-intro": {
        "number": 1,
        "title": "Colors are complicated",
        "sections": [
            {
                "name": "It started with a question about sRGB",
                "takeaway": "“sRGB — that thing is pretty straightforward, right?” "
                            "Asked to the head of lookdev at the VFX studio "
                            "I was working at, it got only a stare.",
                "chip": "sRGB = standard RGB (HP & Microsoft, 1996)",
            },
            {
                "name": "Color",
                "takeaway": "A color doesn't really exist without an observer: "
                            "light bounces off the world, reaches your eye, "
                            "and your visual system interprets it.",
                "visual": {"kind": "shades", "colors": REDS,
                           "caption": "Which one is “red” — exactly?"},
                "chip": "Pantone gives every shade a name and a number",
            },
            {
                # No on-screen header (owner ruling, Nov 27, 2026): the
                # manuscript name was removed from the episode, so this
                # section is covered under the beat's own panel title.
                "name": "Five years of color hell",
                "takeaway": "Every image is decoded on the way in and encoded "
                            "again on the way to the display. Get it wrong: "
                            "noise, imprecision, clipping.",
                "line": "Land one color fix, and you break three other use cases.",
            },
            {
                "name": "Everyone thinks they understand color",
                "takeaway": "Most people think they understand colors — deep "
                            "down, they don't. So the topic gets neglected, "
                            "hacked and patched until the very end.",
                "line": "One edge case makes bad colors a show-stopper, and "
                        "the fix changes colors across a whole line of products.",
            },
            {
                "name": "Everything reads color differently",
                "takeaway": "Color is not one thing: cameras, file formats, "
                            "APIs and hardware all read it differently — and "
                            "the standards keep evolving.",
                "visual": {"kind": "chain", "labels": CHAIN_LABELS},
                "line": "If you don't define color strictly, your whole "
                        "pipeline suffers, quietly, at every step.",
            },
            {
                "name": "The Dress: Perception",
                "takeaway": "Everyone's visual system is slightly different, "
                            "and your brain involuntarily guesses the light "
                            "before you see the result. Same image — different colors.",
                "visual": {"kind": "dress", "scale": 0.9},
                "chip": "February 2015 — the real dress is blue and black",
            },
            {
                "name": "How color actually works",
                "takeaway": "Same numbers, different colors. Same image, "
                            "different brains. This series untangles color — "
                            "from light, to numbers, to your screen.",
            },
        ],
    },
}

SECTION_CARDS = {
    "ep1-intro": [
        {
            # Ep1's densest section: four distinct readers, a drawable
            # pipeline, a failure mode and the remedy — more discrete
            # facts than any other beat.
            "id": "everything-reads-color-differently",
            "title": "Everything reads color differently",
            "kicker": "Episode 1 · Colors are complicated",
            "lead": "Why is it this fragile? Because color is not one thing.",
            "blocks": [
                {"kind": "chain", "mode": "drift", "labels": CHAIN_LABELS,
                 "caption": "One image, four readings:",
                 "after": "The colors drift at every hop — quietly, "
                          "unless color is defined strictly."},
                {"kind": "readers",
                 "rows": [
                     ("Cameras and sensors", "interpret it differently"),
                     ("File formats", "store it differently"),
                     ("APIs, libraries, and hardware", "each read it their own way"),
                     ("The standards", "keep evolving"),
                 ]},
                {"kind": "chain", "mode": "locked", "labels": CHAIN_LABELS,
                 "caption": "The chain, locked end to end:"},
            ],
            "bottom_line": "If you don't define color strictly, your whole "
                           "pipeline suffers, quietly, at every step.",
        },
    ],
}


def main(argv):
    slugs = argv or ["ep1-intro"]
    for slug in slugs:
        outdir = os.path.join(HERE, slug)
        os.makedirs(outdir, exist_ok=True)
        if slug in EPISODES:
            out, size, heights = render_episode(slug, EPISODES[slug], outdir)
            print(f"{out}  {size[0]}x{size[1]}  sections={heights}")
        for card in SECTION_CARDS.get(slug, []):
            out, size = render_section_card(slug, card, outdir)
            print(f"{out}  {size[0]}x{size[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
