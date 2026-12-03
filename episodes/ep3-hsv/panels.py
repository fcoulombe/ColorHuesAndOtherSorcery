#!/usr/bin/env python3
"""Portrait frames + captions for Episode 3 — HSV (720x1280).

Header + clip-card window are drawn here; the chapter clip is overlaid by
build.py at (24,158), size 672x378. Panel below carries one idea per beat.
Captions: narration split across the beat by word share (.ass, Aegisub).
Same pattern as Episode 1's panels.py.
"""
import colorsys
import math
import os
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (170, 170, 165)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


# Aligned with the build's in-clip headers (make_clips.py) Nov 27, 2026
# — one title source of truth for the episode: manuscript sub-section
# names where a beat opens a sub-section, plain content titles
# otherwise. (Beat 4's "What is Lightness?" sub-section starts mid-
# beat; its timed title lives in make_clips.py's b4, not here.)
TITLES = [
    "HSV / HSL",
    "What is a Hue?",
    "What is Saturation?",
    "Value vs Lightness",
    "HSV / HSL Geometries",
    "HSV \u2014 the same colors, human coordinates",
]
NARR = [
    "Last time, R G B wrote every color as three numbers: how much red, green, and blue. That cube is perfect for machines. But it is not how people talk. Nobody describes a paint as sixty percent red and twenty percent green. We say: it is a deep orange, quite vivid, fairly dark. H S V and H S L are two models that rearrange the exact same colors, in words closer to how we see them.",
    "First coordinate: hue. Hue is the part of a color that lets you name it: red, orange, yellow, green, blue, violet. In H S V, hue is an angle around a wheel. Red sits at zero degrees. Turn to one hundred twenty degrees and you reach green. Two hundred forty, blue. Keep turning and you come back to red at three hundred sixty. One full turn of the wheel visits every family of color there is.",
    "Second coordinate: saturation. Saturation is purity: how colorful a color looks compared to its own brightness. Or, put the other way, how free it is from whitishness. Full saturation is vivid: a ripe tomato, a clear signal light. Lower the saturation and white creeps in. The color turns pale, washed out, then grey. And a surface keeps roughly the same saturation as the light changes, until the brightness gets extreme.",
    "Third coordinate \u2014 and here the two models split. H S V calls it value: how bright the color is, from black up to the full, pure hue. H S L calls it lightness instead. Lightness is not the light itself. Luminance is the physical measurement. Lightness is your perception of that luminance, judged against a similarly lit object nearby. Same light, different surroundings, different lightness. That is why H S L often feels closer to perception.",
    "Picture the geometry. H S V is often drawn as a cone, or a cylinder: hue around the outside, saturation from the grey center outward, value running from the black point up to the bright rim. H S L stretches that shape so white and black both come to points, with the purest colors around the middle. You have met both already: almost every color picker on your phone or computer is one of these shapes in disguise.",
    "So remember: H S V and H S L invent no new colors. They take the R G B cube and give it human coordinates. Hue names the family, as an angle. Saturation measures the purity, the freedom from white. And value, or lightness, says how bright it seems. Same colors. Same numbers underneath. Just arranged the way people actually describe what they see.",
]
DISPLAY = [t.replace("R G B", "RGB").replace("H S V", "HSV").replace("H S L", "HSL")
           for t in NARR]


def wrap(dr, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if dr.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def base(idx):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((36, 34), "COLOR, HUES, AND OTHER SORCERY", font=F(FB, 25), fill=ACC_TXT)
    dr.text((36, 72), "Episode 3 · HSV", font=F(FR, 24), fill=MUT)
    tf = F(FB, 37)
    title = TITLES[idx]
    while dr.textlength(title, font=tf) > W - 48 and tf.size > 24:
        tf = F(FB, tf.size - 2)
    dr.text((24, 108), title, font=tf, fill=FG)
    dr.rounded_rectangle([24, 158, 696, 536], 14, outline=(70, 70, 76), width=3)
    dr.line([36, 1030, 684, 1030], fill=(60, 60, 66), width=2)
    return im, dr


def hue_disc(size):
    y, x = np.mgrid[0:size, 0:size].astype(float)
    cx = cy = size / 2
    dx, dy = x - cx, y - cy
    r = np.sqrt(dx * dx + dy * dy) / (size / 2)
    ang = np.mod(np.degrees(np.arctan2(dx, -dy)), 360) / 360.0
    out = np.zeros((size, size, 3), dtype=np.uint8)
    for j in range(size):
        for i in range(size):
            pass
    # vectorized hsv->rgb
    h = ang
    s = np.clip(r, 0, 1)
    v = np.ones_like(r)
    ii = np.floor(h * 6).astype(int)
    f = h * 6 - ii
    p = v * (1 - s)
    q = v * (1 - f * s)
    t = v * (1 - (1 - f) * s)
    ii = ii % 6
    rr = np.choose(ii, [v, q, p, p, t, v])
    gg = np.choose(ii, [t, v, v, q, p, p])
    bb = np.choose(ii, [p, p, t, v, v, q])
    rgb = np.stack([rr, gg, bb], -1)
    m = (r <= 1.0)[..., None]
    out = (np.where(m, rgb, 0) * 255).astype(np.uint8)
    return Image.fromarray(out).convert("RGBA")


def disc_paste(im, size, x, y):
    d = hue_disc(size)
    mask = Image.new("L", (size, size), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, size - 1, size - 1], fill=255)
    im.paste(d, (x, y), mask)


def sat_ramp(im, x, y, w, h, hue):
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for i in range(w):
        c = colorsys.hsv_to_rgb(hue, i / (w - 1), 1.0)
        arr[:, i] = tuple(int(v * 255) for v in c)
    im.paste(Image.fromarray(arr), (x, y))


def panel1(im, dr):
    # mini RGB cube (schematic) -> arrow -> hue disc
    cx, cy, s = 90, 640, 150
    dr.polygon([(cx, cy + 40), (cx + s, cy), (cx + s, cy + s), (cx, cy + s + 40)],
               fill=(58, 58, 68), outline=(210, 210, 220), width=3)
    dr.polygon([(cx, cy + 40), (cx + s, cy), (cx + 2 * s, cy + 40), (cx + s, cy + 80)],
               fill=(70, 70, 80), outline=(210, 210, 220), width=3)
    dr.polygon([(cx + s, cy + 80), (cx + 2 * s, cy + 40), (cx + 2 * s, cy + 40 + s),
                (cx + s, cy + 80 + s)], fill=(46, 46, 56), outline=(210, 210, 220), width=3)
    for (px, py, col) in [(cx, cy + 40, (0, 0, 0)), (cx + s, cy, (255, 0, 0)),
                          (cx + 2 * s, cy + 40, (255, 255, 0)), (cx + s, cy + 80, (0, 255, 0)),
                          (cx, cy + 40 + s, (0, 0, 255)), (cx + 2 * s, cy + 40 + s, (255, 255, 255))]:
        dr.ellipse([px - 13, py - 13, px + 13, py + 13], fill=col, outline=(235, 235, 240), width=3)
    dr.text((430, 700), "\u2192", font=F(FB, 64), fill=ACC)
    disc_paste(im, 190, 500, 620)
    dr.text((48, 880), "The cube is for machines \u2014", font=F(FR, 28), fill=FG)
    dr.text((48, 922), "people say: deep, vivid, dark", font=F(FR, 28), fill=ACC_TXT)


def panel2(im, dr):
    disc_paste(im, 330, 195, 575)
    cx, cy = 195 + 165, 575 + 165
    for deg, lab in [(0, "0\u00b0"), (120, "120\u00b0"), (240, "240\u00b0")]:
        a = math.radians(deg)
        x = cx + math.sin(a) * 165
        y = cy - math.cos(a) * 165
        dr.ellipse([x - 15, y - 15, x + 15, y + 15], outline=(255, 255, 255), width=6)
        lx = min(max(x - 34, 40), 610)
        ly = y - 58 if deg == 0 else y + 22
        dr.text((lx, ly), lab, font=F(FB, 30), fill=FG)
    dr.text((48, 945), "Red \u00b7 green \u00b7 blue \u2014 one turn, every family", font=F(FR, 26), fill=MUT)


def panel3(im, dr):
    dr.text((48, 585), "One hue, white creeping in:", font=F(FR, 28), fill=MUT)
    sat_ramp(im, 48, 640, 624, 120, 0.0)
    dr.text((48, 782), "Grey \u00b7 washed out", font=F(FB, 27), fill=MUT)
    _lab = "Vivid"
    dr.text((672 - dr.textlength(_lab, font=F(FB, 27)), 782), _lab, font=F(FB, 27), fill=FG)
    sat_ramp(im, 48, 850, 624, 90, 0.58)
    dr.text((48, 962), "Saturation = freedom from whitishness", font=F(FR, 26), fill=ACC_TXT)


def _col_grad(im, x, y, w, h, fn):
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for j in range(h):
        arr[j, :] = fn(1 - j / (h - 1))
    im.paste(Image.fromarray(arr), (x, y))


def panel4(im, dr):
    hue = 0.62
    _col_grad(im, 90, 625, 170, 300,
              lambda v: tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue, 1.0, v)))
    _col_grad(im, 460, 625, 170, 300,
              lambda l: tuple(int(c * 255) for c in colorsys.hls_to_rgb(hue, l, 1.0)))
    dr.text((90, 940), "HSV \u00b7 value", font=F(FB, 27), fill=FG)
    dr.text((415, 940), "HSL \u00b7 lightness", font=F(FB, 27), fill=FG)
    dr.line([445, 775, 460, 775], fill=ACC, width=4)
    dr.text((300, 755), "Pure hue\nhere", font=F(FR, 22), fill=ACC_TXT)
    dr.text((48, 552), "Value: black \u2192 pure hue", font=F(FR, 24), fill=MUT)
    dr.text((48, 586), "Lightness: black \u2192 pure hue \u2192 white", font=F(FR, 24), fill=MUT)


def _profile(im, x, y, w, h, kind):
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    for j in range(h):
        v = 1 - j / (h - 1)
        half = 0.5 if kind == "hsv" else 0.5 * (1 - abs(2 * v - 1))
        for i in range(w):
            xn = i / (w - 1)
            if abs(xn - 0.5) <= half:
                s = abs(xn - 0.5) / half if half > 1e-6 else 0
                if kind == "hsv":
                    c = colorsys.hsv_to_rgb(xn, s, v)
                else:
                    c = colorsys.hls_to_rgb(xn, v, s)
                arr[j, i] = tuple(int(cc * 255) for cc in c) + (255,)
    im.paste(Image.fromarray(arr, "RGBA"), (x, y), Image.fromarray(arr, "RGBA"))


def panel5(im, dr):
    _profile(im, 70, 600, 250, 300, "hsv")
    _profile(im, 400, 600, 250, 300, "hsl")
    dr.text((105, 918), "HSV: cylinder", font=F(FB, 26), fill=FG)
    dr.text((420, 918), "HSL: double cone", font=F(FB, 26), fill=FG)
    dr.text((48, 968), "You meet both in every color picker", font=F(FR, 26), fill=ACC_TXT)


def panel6(im, dr):
    rows = [("HUE", "The family \u2014 an angle on the wheel", None),
            ("SATURATION", "Purity \u2014 freedom from white", 0.0),
            ("VALUE / LIGHTNESS", "How bright it seems", 0.62)]
    y = 610
    for lab, note, hue in rows:
        dr.text((48, y), lab, font=F(FB, 31), fill=ACC_TXT)
        dr.text((48, y + 44), note, font=F(FR, 26), fill=FG)
        if hue is not None:
            sat_ramp(im, 430, y + 6, 240, 34, hue)
        y += 118
    dr.text((48, 968), "Same colors \u2014 human coordinates", font=F(FB, 29), fill=FG)


PANELS_FN = [panel1, panel2, panel3, panel4, panel5, panel6]
for i in range(6):
    im, dr = base(i)
    PANELS_FN[i](im, dr)
    im.save(os.path.join(PANELS, f"beat{i + 1}.png"))
print("frames done")


def ass_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


HDR = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter SemiBold,40,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,1,0,0,2,36,36,330,1
Style: CapBox,Inter SemiBold,40,&H66000000,&H000000FF,&H00000000,&H00000000,0,0,1,0,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


# ------------------------------------------------------------------
# Caption text system (pilot, Nov 27, 2026 — owner: the burned-in
# portrait captions broke sentences mid-phrase, e.g. a cue reading
# "own way. And the standards keep evolving. If you don't define",
# and the DejaVu Bold was hard to read).
#
# Rules now:
#   * a cue NEVER crosses a sentence boundary; a sentence too long
#     for one cue breaks only at a clause boundary (comma / semicolon
#     / colon / em dash; a conjunction is the fallback) — never
#     mid-phrase. make_subtitles.py imports split_sentences() and
#     cue_chunks() from here, so the SRTs and the burned .ass carry
#     identical cue texts.
#   * the font is Inter SemiBold, bundled at build-tools/fonts/
#     (SIL OFL 1.1, LICENSE-Inter.txt beside it) so the VM and the
#     Mac render identical captions: libass gets it via the subtitles
#     filter's fontsdir (wired in build_umbrella.py); PIL measures
#     with it by path (CAP_FONT_PATH).
#   * white text sits on a semi-transparent black ROUNDED box: an ASS
#     drawing event (layer 0) under each cue (layer 1), sized from
#     PIL measurements of the cue's own display lines — the cue text
#     carries explicit \N breaks at exactly those lines, and
#     WrapStyle 2 stops libass re-wrapping them.
FONT_DIR = os.path.abspath(os.path.join(HERE, "..", "..", "build-tools", "fonts"))
CAP_FONT_PATH = os.path.join(FONT_DIR, "Inter-SemiBold.ttf")
CAP_FONT_NAME = "Inter SemiBold"
CAP_SIZE = 40
CAP_MARGIN_LR = 36
CAP_MARGIN_V = 330  # raised from 54 (Nov 28, 2026): social safe zone — at 54 the
# caption box sat in the bottom ~55 px of the 720x1280 frame, inside the
# Reels / TikTok / Shorts UI band; 330 puts the box bottom at ~305 px above
# the frame bottom, clearing the ~300 px UI zone (same fix as ep1/ep2; frame
# grabs in verify-cappos/). The Cap style's MarginV in HDR above must stay
# EQUAL to this value — the box geometry is derived from it.
CAP_MAXW = W - 2 * CAP_MARGIN_LR      # 648 px of text width
CAP_MAX_CHARS = 84                    # per cue (~2 lines, SRT convention)
CAP_ZH_CHARS = 36                     # CJK: no spaces; ~2 lines of glyphs
BOX_PAD_X, BOX_PAD_Y, BOX_R = 22, 13, 14
LINE_PITCH = 52                       # libass line advance at CAP_SIZE (measured)

_cap_font = None
_cap_draw = None


def _capf():
    global _cap_font, _cap_draw
    if _cap_font is None:
        _cap_font = ImageFont.truetype(CAP_FONT_PATH, CAP_SIZE)
        _cap_draw = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    return _cap_font


def cap_lines(text):
    """Wrap `text` into the display lines the caption style will use
    (greedy word wrap at CAP_MAXW, measured with the bundled font)."""
    f = _capf()
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if _cap_draw.textlength(t, font=f) <= CAP_MAXW:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def split_sentences(text):
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+|(?<=[.!?][\"\u201d])\s+", text.strip()) if s.strip()]
    merged = []
    for s in parts:  # keep quoted speech whole: rejoin fragments split inside a quote
        if merged and (merged[-1].count('"') + merged[-1].count("\u201c")) % 2 == 1:
            merged[-1] += " " + s
        else:
            merged.append(s)
    return merged


_CONJ = {
    "en": ("because", "while", "when", "which", "who", "that", "and", "but", "or", "so", "if", "as"),
    "fr": ("parce", "lorsque", "quand", "qui", "que", "et", "mais", "ou", "si", "comme"),
    "es": ("porque", "cuando", "que", "y", "pero", "o", "si", "como"),
    "it": ("perché", "quando", "che", "e", "ma", "o", "se", "come"),
    "pt": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pt-br": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pt-pt": ("porque", "quando", "que", "e", "mas", "ou", "se", "como"),
    "pa": (),
    "zh": (),
}


def _clause_pieces(sentence):
    """Split a sentence at clause punctuation, keeping the punctuation
    attached to the piece it ends. CJK punctuation included."""
    return [p for p in re.split(
        r"(?<=[,;:\uFF0C\uFF1B\uFF1A\u3001])\s+|(?<=\u2014)\s+|(?<=\u2014\u2014)",
        sentence) if p]


def _fits(t, cap, measure):
    return len(t) <= cap and (measure is None or measure(t) <= 2)


def _split_long(piece, cap, lang, measure):
    """One clause piece that alone exceeds the cue limits: break it at
    a conjunction if one leaves a fitting head, else at the word
    boundary that fills the cue best. Never mid-word."""
    out, rest = [], piece
    conj = _CONJ.get(lang, ())
    while rest and not _fits(rest, cap, measure):
        words = [(m.start(), m.group(0)) for m in re.finditer(r"\S+", rest)]
        cpos = [s for s, w in words if s > 0 and w.strip(",;:.!?").lower() in conj]
        spos = [s for s, w in words if s > 0]
        cut = None
        for pool in (cpos, spos):
            good = [b for b in pool if _fits(rest[:b].rstrip(), cap, measure)]
            if good:
                cut = good[-1]
                break
        if cut is None:
            if cpos or spos:
                cut = (cpos or spos)[0]
            elif lang == "zh":
                cut = cap  # no boundaries at all: character cut (not hit by Ep1's texts)
            else:
                break
        if cut >= len(rest):
            break
        out.append(rest[:cut].rstrip())
        rest = rest[cut:].lstrip()
    if rest:
        out.append(rest)
    return out


def cue_chunks(sentence, lang="en", measure=None):
    """Caption cues for ONE sentence: the sentence stays whole if it
    fits a cue; otherwise consecutive clause pieces are packed up to
    the cue limits. `measure(text) -> line count` (PIL) may add a
    2-line cap on top of the character cap."""
    cap = CAP_ZH_CHARS if lang == "zh" else CAP_MAX_CHARS
    if _fits(sentence, cap, measure):
        return [sentence]
    pieces = []
    for p in _clause_pieces(sentence):
        pieces.extend([p] if _fits(p, cap, measure) else _split_long(p, cap, lang, measure))
    joiner = "" if lang == "zh" else " "
    chunks, cur = [], ""
    for p in pieces:
        cand = (cur + joiner + p) if cur else p
        if cur and not _fits(cand, cap, measure):
            chunks.append(cur)
            cur = p
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def _rrect_path(x0, y0, x1, y1, r):
    """ASS drawing path for a rounded rectangle (cubic corners)."""
    k = r * 0.5523
    f = lambda v: f"{v:.0f}"
    return (
        f"m {f(x0 + r)} {f(y0)} l {f(x1 - r)} {f(y0)} "
        f"b {f(x1 - r + k)} {f(y0)} {f(x1)} {f(y0 + r - k)} {f(x1)} {f(y0 + r)} "
        f"l {f(x1)} {f(y1 - r)} "
        f"b {f(x1)} {f(y1 - r + k)} {f(x1 - r + k)} {f(y1)} {f(x1 - r)} {f(y1)} "
        f"l {f(x0 + r)} {f(y1)} "
        f"b {f(x0 + r - k)} {f(y1)} {f(x0)} {f(y1 - r + k)} {f(x0)} {f(y1 - r)} "
        f"l {f(x0)} {f(y0 + r)} "
        f"b {f(x0)} {f(y0 + r - k)} {f(x0 + r - k)} {f(y0)} {f(x0 + r)} {f(y0)}")



def write_ass(idx, dur):
    """Caption file for beat idx (0-based) timed to the real segment
    length. Cues are sentence/clause chunks (cue_chunks); each cue is
    preceded by its rounded backing-box drawing, sized from the PIL-
    measured display lines the cue text carries as \\N breaks."""
    chunks = []
    for s in split_sentences(DISPLAY[idx]):
        chunks.extend(cue_chunks(s, "en", measure=lambda t: len(cap_lines(t))))
    total = sum(len(c.split()) for c in chunks)
    lines, t = [], 0.0
    for c in chunks:
        d = dur * len(c.split()) / total
        disp = cap_lines(c)
        tw = max(_cap_draw.textlength(ln, font=_capf()) for ln in disp)
        bw = tw + 2 * BOX_PAD_X
        bh = len(disp) * LINE_PITCH + BOX_PAD_Y
        x0 = (W - bw) / 2
        y1 = H - CAP_MARGIN_V + 12 + BOX_PAD_Y
        y0 = y1 - bh
        box = ("{\\an7\\pos(0,0)\\p1}" + _rrect_path(x0, y0, x0 + bw, y1, BOX_R)
               + "{\\p0}")
        lines.append(f"Dialogue: 0,{ass_time(t)},{ass_time(t + d)},CapBox,,0,0,0,,{box}")
        lines.append(f"Dialogue: 1,{ass_time(t)},{ass_time(t + d)},Cap,,0,0,0,,"
                     + "\\N".join(disp))
        t += d
    path = os.path.join(PANELS, f"beat{idx + 1}.ass")
    with open(path, "w") as f:
        f.write(HDR + "\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    pass
