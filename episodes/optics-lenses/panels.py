#!/usr/bin/env python3
"""Captions for Episode 35 — Optic and Lenses (720x1280 .ass, word-share).

Portrait pattern (owner correction, Nov 25, 2026): NO persistent panel —
build.py composites the beat's portrait-native visual full-frame and burns
these captions in. This module therefore serves captions only (plus simple
panel stills kept as folder assets, as in Episodes 5-6). NARR is the TTS
text (spaced spellings); DISPLAY is the caption/subtitle version.
"""
import os
import re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280
BG = (16, 16, 20)
FG = (240, 240, 235)
MUT = (170, 170, 165)
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)
FD = ("/usr/share/fonts/truetype/dejavu" if os.path.isdir("/usr/share/fonts/truetype/dejavu") else os.path.expanduser("~/Library/Fonts"))
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


TITLES = [
    "Lenses Bend Light",
    "Luminance",
    "Candela",
    "Exposure",
    "F-Number",
    "Exposure Range",
    "The Road Ahead",
]
NARR = [
    "Before color ever becomes numbers, it passes through glass. More often than not, light travels through one lens, or many lenses, and they bend it, reshape it, on its way to the sensor. Lenses are interesting in their own right, and they come with their own set of color behaviors. So before displays, we need the language of light itself, measured at the lens.",
    "Start with luminance. Luminance is a photometric measure: the luminous intensity per unit area of light travelling in a given direction. It describes how much light passes through, is emitted from, or is reflected from a particular area, inside a given solid angle. And it is not a loose idea. Converting spectral radiance into luminance follows a procedure standardized by the C I E and I S O.",
    "The unit behind that is the candela. The candela, symbol C D, is the S I unit of luminous intensity. It measures luminous power per unit solid angle, emitted in a particular direction. A common wax candle gives you the scale: its luminous intensity is roughly one candela. Luminance itself is measured in candelas per square metre, also called the nit, from the Latin word nitere, to shine.",
    "Exposure is what actually lands on the film or the sensor: the amount of light per unit area reaching a frame of film, or the surface of an electronic image sensor. Three things determine it: how long you expose, the lens F number, and the luminance of the scene. It is measured in lux seconds, and can be computed from exposure value, E V, and scene luminance in a chosen region.",
    "That F number deserves a closer look. An F number measures the light gathering ability of an optical system, like a camera lens. It is the ratio of the system's focal length to the diameter of its entrance pupil, its clear aperture. Written as F slash N, it is dimensionless. And it is key to three things at once: the depth of field, diffraction, and the exposure of a photograph.",
    "Exposure range is the span a system can capture. It can mean the sensitivity range of film or a sensor, or the luminosity range of the scene itself. It is usually expressed in stops, from the logarithm of the contrast ratio. Average standard-definition video covered about five and a half stops. Negative film reaches roughly fourteen. Changing your exposure moves you inside that range. It does not change the range itself.",
    "So a lens is not a window. It gathers light from every point of a scene and bends it back together into an image — sharp where the geometry is perfect, flawed where it is not. How far it bends the light sets the focal length. Where the bending fails, aberrations creep in. Coatings tame the reflections, and zoom lenses move their elements to change the bend. That is the road ahead.",
]
DISPLAY = [t.replace("C I E", "CIE").replace("I S O", "ISO")
             .replace("C D", "cd").replace("S I", "SI")
             .replace("E V", "EV").replace("F slash N", "f/N")
             .replace("F number", "f-number") for t in NARR]

for i in range(7):
    im = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((36, 34), "COLOR, HUES, AND OTHER SORCERY", font=F(FB, 25), fill=ACC_TXT)
    dr.text((36, 72), "Episode 35 · Optic and Lenses", font=F(FR, 24), fill=MUT)
    dr.text((24, 108), TITLES[i], font=F(FB, 37), fill=FG)
    dr.rounded_rectangle([24, 158, 696, 536], 14, outline=(70, 70, 76), width=3)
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
