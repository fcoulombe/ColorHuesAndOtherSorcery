#!/usr/bin/env python3
"""Portrait frames + captions for Episode 4 — LMS, Pantones, LUV, XYZ (720x1280).

Header + clip-card window are drawn here; the chapter clip is overlaid by
build.py at (24,158), size 672x378. Panel below carries one idea per beat,
drawn programmatically (diagrams.py). Captions: narration split across the
beat by word share (.ass, Aegisub).
"""
import os
import re
from PIL import Image, ImageDraw, ImageFont

import diagrams

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (170, 170, 165)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


TITLES = [
    "LMS: the eye itself",
    "LMS at work",
    "CIE 1931 XYZ: the standard observer",
    "Mixing on a line — and the flaw",
    "Pantone: the physical library",
    "Recap: eye, math, ink",
]
NARR = [
    "Start with the eye itself. The L M S color model describes color the way your retina detects it. Inside your eye sit three types of cone cells, and each type responds most strongly to a different part of the spectrum. One peaks at long wavelengths, one at medium, and one at short \u2014 L, M, and S. So in this model, any color is just three numbers: how hard each of your three cone types is firing.",
    "Why model the eye directly? Because it predicts things that numbers on a screen cannot. First: chromatic adaptation. Change the light in a room, and your visual system rescales those cone signals, so a white sheet of paper still looks white. Working in L M S, you can estimate how a sample will appear under a completely different light. Second: color blindness. When one cone type is defective, the model shows exactly which color distinctions collapse.",
    "In 1931, the C I E \u2014 the International Commission on Illumination \u2014 went one step further. Instead of your eye or my eye, they defined a standard observer: an idealized average of human color vision, built from matching experiments. The result is the X Y Z color space. Every color a person can see becomes three numbers. Y carries the brightness; X and Z carry the color. For the first time, color had a universal mathematical definition, independent of any one person's eyes.",
    "X Y Z has a beautiful property: mix two colors in any proportion, and the result lies exactly on the straight line between them. Mixing becomes geometry. But it has a flaw. X Y Z is not perceptually uniform \u2014 equal steps in the numbers do not look like equal steps to your eye. So later models, C I E L U V and C I E L A B, were built on top of X Y Z, stretching the space until distances matched perception.",
    "Pantone takes the opposite approach: no math at all. The Pantone Matching System is a physical library \u2014 books of swatches, each one a standardized ink formula. It currently holds two thousand, three hundred ninety colors. A designer in one country picks a swatch; a manufacturer on another continent prints from the same formula. They never meet, never share a screen \u2014 and the colors match, because the standard is not a number. It is the ink itself.",
    "So, three philosophies of color models. L M S models the eye: color as biology. X Y Z models the average observer: color as mathematics \u2014 and the foundation almost everything since is built on. And Pantone models the ink: color as a physical standard you can hold in your hand. Three different answers to the same question: how do you pin a color down so precisely that someone else gets exactly the same one?",
]
DISPLAY = [
    t.replace("C I E L U V", "CIELUV").replace("C I E L A B", "CIELAB")
     .replace("L M S", "LMS").replace("X Y Z", "XYZ").replace("C I E", "CIE")
    for t in NARR
]


def base(idx):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((36, 34), "COLOR, HUES, AND OTHER SORCERY", font=F(FB, 25), fill=ACC_TXT)
    dr.text((36, 72), "Episode 4 \u00b7 LMS, Pantone, XYZ", font=F(FR, 24), fill=MUT)
    tf = F(FB, 37)
    title = TITLES[idx]
    while dr.textlength(title, font=tf) > W - 48 and tf.size > 24:
        tf = F(FB, tf.size - 2)
    dr.text((24, 108), title, font=tf, fill=FG)
    dr.rounded_rectangle([24, 158, 696, 536], 14, outline=(70, 70, 76), width=3)
    dr.line([36, 1030, 684, 1030], fill=(60, 60, 66), width=2)
    return im, dr


def panel1(im, dr):
    d = diagrams.cone_curves(624, 300, labels=True)
    im.paste(d, (48, 570))
    dr.text((48, 905), "Three cone types \u2014 three numbers", font=F(FR, 28), fill=FG)


def panel2(im, dr):
    # two "rooms": warm light and cool light, the paper stays white in both
    for x, tint, lab in [(48, (120, 70, 25), "WARM LIGHT"), (384, (35, 60, 110), "COOL LIGHT")]:
        dr.rounded_rectangle([x, 590, x + 288, 830], 12, fill=tint, outline=(90, 90, 96), width=2)
        dr.rectangle([x + 84, 660, x + 204, 790], fill=(245, 245, 245))
        tw = dr.textlength(lab, font=F(FB, 22))
        dr.text((x + (288 - tw) / 2, 855), lab, font=F(FB, 22), fill=MUT)
    dr.text((48, 925), "Same paper \u2014 the eye rescales the cones", font=F(FR, 27), fill=FG)


def panel3(im, dr):
    d = diagrams.chromaticity(330, 320)
    im.paste(d, (195, 560))
    dr.text((48, 905), "Every visible color = three numbers", font=F(FR, 28), fill=FG)


def panel4(im, dr):
    d = diagrams.chromaticity(330, 320, mixing=True)
    im.paste(d, (195, 560))
    dr.text((48, 905), "Mixtures lie on the line \u2014 but steps", font=F(FR, 28), fill=FG)
    dr.text((48, 942), "in XYZ are not equal to the eye", font=F(FR, 28), fill=FG)


def panel5(im, dr):
    diagrams.swatch_grid(dr, 48, 580, cols=6, rows=2, cw=88, ch=112, gap=12)
    dr.text((48, 905), "2,390 colors \u2014 one ink formula each", font=F(FR, 27), fill=FG)


def panel6(im, dr):
    cols = [("EYE", "LMS", (90, 140, 255)), ("MATH", "XYZ", ACC), ("INK", "PANTONE", (200, 60, 140))]
    for i, (lab, name, col) in enumerate(cols):
        x = 48 + i * 216
        dr.rounded_rectangle([x, 620, x + 192, 800], 12, outline=col, width=4)
        if lab == "EYE":
            for j, c in enumerate([(90, 140, 255), (80, 220, 120), (255, 90, 70)]):
                dr.ellipse([x + 36 + j * 44, 660, x + 66 + j * 44, 690], fill=c)
        elif lab == "MATH":
            dr.line([x + 40, 740, x + 150, 740], fill=FG, width=4)
            dr.line([x + 40, 740, x + 95, 655], fill=FG, width=4)
            dr.line([x + 150, 740, x + 95, 655], fill=FG, width=4)
        else:
            for j, c in enumerate(diagrams.SWATCH_COLORS[:4]):
                dr.rectangle([x + 30 + j * 34, 650, x + 56 + j * 34, 730], fill=c)
        tw = dr.textlength(name, font=F(FB, 30))
        dr.text((x + (192 - tw) / 2, 745 - 40 + 55), name, font=F(FB, 30), fill=FG)
        tw = dr.textlength(lab, font=F(FR, 22))
        dr.text((x + (192 - tw) / 2, 822), lab, font=F(FR, 22), fill=MUT)
    dr.text((48, 905), "Three ways to pin a color down", font=F(FB, 30), fill=ACC_TXT)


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
