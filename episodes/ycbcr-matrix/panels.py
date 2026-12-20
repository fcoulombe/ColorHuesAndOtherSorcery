#!/usr/bin/env python3
"""Captions for Episode 12 — What is YCbCr matrix? (720x1280 portrait).

Captions only (owner correction, Nov 25, 2026): no persistent panel — the
beat's portrait-native visual fills the frame, build.py overlays the topic
header briefly, and these .ass captions are burned in, timed by word share.
DISPLAY carries the caption spelling (Y′CbCr proper); NARR is the TTS text.
"""
import os
import re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280

TITLES = [
    "The Conversion Is a Matrix",
    "Conversion sRGB to Y′CbCr",
    "Range — Full vs TV",
    "Chroma Subsampling",
    "Plane Layout",
]
NARR = [
    "Last time, we split the picture: one brightness channel, and two colour channels carrying only the differences. But how do you actually compute Y C b C r from an R G B pixel? You multiply the pixel by a matrix: three formulas, one for each output. The top one adds the three channels in proportion, and that gives luma. The other two take one channel, subtract the luma, and scale what is left: blue minus brightness gives C b, red minus brightness gives C r. Two constants from the standard's primaries set every number in the grid. For six oh one, it looks like this. Nine numbers: that is the whole conversion.",
    "Start with the top row, because it is the one your eye wrote. The weights are zero point two nine nine for red, zero point five eight seven for green, zero point one one four for blue. They are not arbitrary: they follow the eye's sensitivity. Green dominates because human vision is most sensitive to green. Blue barely registers, so it gets the smallest share. Add the weighted channels together, and you get luma. So the conversion is just a matrix. Multiply the R G B pixel by a three by three matrix, and out come Y, C b, and C r. The first row is those luma weights: zero point two nine nine, zero point five eight seven, zero point one one four. The other rows mix the channels into the two difference signals. Going back uses the inverse matrix. But the coefficients come from the primaries of the standard, six oh one, seven oh nine, or twenty twenty. Decode with the wrong one, and every color shifts.",
    "Next, range. In limited range, also called T V range, eight-bit luma uses only code values sixteen to two hundred thirty-five, and chroma uses sixteen to two hundred forty. The values below and above are headroom and footroom, a broadcast-era convention that left room for overshoot. Full range uses everything, from zero to two hundred fifty-five. If a player reads limited as full, or the reverse, the image looks washed out, or its shadows crush to black.",
    "Here is where the real saving happens: chroma subsampling. Your eyes resolve brightness detail far better than color detail, so color can be sampled at a lower resolution than luma. The notation counts samples in a four by two block. Four four four keeps full color at every pixel. Four two two keeps half the horizontal color resolution. Four two zero keeps only a quarter of the color samples. But the ratio does not say where the kept sample sits. In video, it sits on the left edge of its block, halfway down. In a jay-peg still, it sits dead center. Half a sample apart. Rebuild the picture with the wrong position, and the color shifts off the edges it belongs to. That is color fringing. The edges stay sharp, because luma never drops.",
    "Finally, how it is stored. In packed formats, all the components sit together in one array, pixel after pixel. In planar formats, each component gets its own array: all the luma first, then all the chroma. Y U V four two zero planar is the most common video layout of all. Strictly, Y U V means the old analog P A L encoding. Digital Y C b C r gets called Y U V anyway, and Four C C codes exist to kill that ambiguity.",
]
DISPLAY = [
    t.replace("Y C b C r", "Y′CbCr").replace("C b", "Cb").replace("C r", "Cr")
     .replace("primed Y", "Y′").replace("R G B", "RGB").replace("jay-peg", "JPEG")
     .replace("em-peg", "MPEG").replace("D V B", "DVB")
     .replace("B T six oh one", "BT.601").replace("T V", "TV")
     .replace("Y U V", "YUV").replace("P A L", "PAL").replace("Four C C", "FourCC")
     .replace("YUV four two zero", "YUV420")
     .replace("Four four four", "4:4:4").replace("Four two two", "4:2:2")
     .replace("Four two zero", "4:2:0")
    for t in NARR
]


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
CAP_MARGIN_V = 330  # raised from 54 (Nov 28, 2026 — series rollout of the
# Ep1/Ep2 pilot): at 54 the caption box sat in the bottom ~55 px of the
# 720x1280 frame, inside the Reels / TikTok / Shorts UI zone; 330 puts the
# box bottom at ~305 px above the frame bottom, clearing the ~300 px social
# UI zone. The Cap style's MarginV in HDR above must stay EQUAL to this
# value — the box geometry is derived from it.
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
