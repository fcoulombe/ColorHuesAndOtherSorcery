#!/usr/bin/env python3
"""Captions for Episode 12 — What is HDR? (720x1280 .ass, word-share).

Same pattern as Episode 6's panels.py: NARR is the spoken (TTS-spelled)
text, DISPLAY is the caption text with normal spellings. write_ass() is
called by build.py with each beat's final segment duration. The legacy
panel PNGs are not used by the current (full-frame portrait) build.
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
FD = ("/usr/share/fonts/truetype/dejavu" if os.path.isdir("/usr/share/fonts/truetype/dejavu") else os.path.expanduser("~/Library/Fonts"))
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


TITLES = [
    "High Dynamic Range",
    "Wide Color Gamut",
    "Transfer: PQ/HLG",
    "HLG",
    "HDR10 / HDR10+",
    "Dolby Vision",
]
NARR = [
    "What is H D R? High dynamic range video is not one trick. It is a package. New transfer functions, P Q or H L G, replace the old gamma curve. The color gamut widens, all the way up to Rec. twenty twenty. And the bit depth grows to ten or twelve bits, so the bigger range does not fall apart into bands. That whole package is what Rec. twenty-one hundred standardizes, and Episode Ten takes that standard apart.",
    "Start with color. Measure a gamut against every color a human can see, the C I E nineteen thirty-one diagram, and the gaps are stark. Rec. twenty twenty covers seventy-five point eight percent of all visible colors. D C I P three covers fifty-three point six percent. Rec. seven oh nine, the old S D R standard, covers just thirty-five point nine percent. A wider gamut stretches the same bits further apart — which is why H D R delivery uses ten or twelve bits, and why production formats like Aces store the picture as sixteen-bit half-floats, to keep gradients smooth. And Aces, the Academy's encoding system, was built for exactly this job.",
    "Now the transfer function. P Q, the Perceptual Quantizer, published as S M P T E S T twenty eighty-four, replaces gamma completely. Its values, from zero to one, map onto zero to ten thousand candelas per square meter: ten thousand nits. It is built around how we actually perceive banding. Twelve bits of P Q show no visible banding at all, where a simple power curve stretched to the same range would need fifteen bits. P Q is the engine inside H D R ten, H D R ten plus, and Dolby Vision.",
    "H L G, Hybrid Log-Gamma, takes a different road. It was developed jointly by the B B C and N H K. In the shadows it behaves like the familiar gamma curve. In the highlights it switches to a logarithmic curve, which is where the hybrid name comes from. Because the shadow half follows the familiar gamma curve, H L G is backward compatible: an S D R display that can handle the Rec. twenty twenty container can still show a watchable picture. The H L G format itself pairs B T twenty twenty primaries with ten-bit depth.",
    "Brightness that extreme needs instructions. H D R ten carries static metadata: one description for the whole film. S T twenty eighty-six records the mastering display's color volume, while Max C L L and Max F A L L record the brightest pixel and the brightest average frame. Useful, but fixed. H D R ten plus makes that metadata dynamic: it updates scene by scene, or even frame by frame, so every display tone-maps with the full picture, not one average guess.",
    "Dolby Vision came first. Launched in twenty fourteen, it was the first H D R format available. It also uses dynamic metadata, adjusting the picture per shot or per frame, to match what your display can actually do. Some profiles deliver two layers: a base layer, plus an enhancement layer that rebuilds the full-quality image on top. And its mastering displays must cover at least ninety-nine percent of D C I P three. H D R, in the end, is range, color, and instructions, working together.",
]
DISPLAY = [
    t.replace("H D R ten plus", "HDR10+").replace("H D R ten", "HDR10")
     .replace("H D R", "HDR").replace("P Q", "PQ").replace("H L G", "HLG")
     .replace("C I E nineteen thirty-one", "CIE 1931").replace("D C I P three", "DCI-P3")
     .replace("Aces", "ACES").replace("S D R", "SDR")
     .replace("S M P T E S T twenty eighty-four", "SMPTE ST 2084")
     .replace("S T twenty eighty-six", "ST 2086")
     .replace("B B C", "BBC").replace("N H K", "NHK")
     .replace("B T twenty twenty", "BT.2020")
     .replace("Max C L L", "MaxCLL").replace("Max F A L L", "MaxFALL")
     .replace("Rec. twenty twenty", "Rec.2020")
     .replace("Rec. twenty-one hundred", "Rec.2100")
     .replace("Rec. seven oh nine", "Rec.709")
     .replace("seventy-five point eight", "75.8")
     .replace("fifty-three point six", "53.6")
     .replace("thirty-five point nine", "35.9")
     .replace("ninety-nine", "99")
     .replace("twenty fourteen", "2014")
    for t in NARR
]


# ---------- timed mid-beat sub-section titles (audit fix, Nov 27, 2026) ----
# The series audit found sub-sections that start MID-BEAT and never got an
# on-screen title (the build only titles beat starts). Each entry: (beat,
# title, anchor phrase in NARR, earliest start). The title is header-style,
# shown for TITLE_DUR seconds from the sub-section's first sentence, timed
# by narration word share (the Ep1 overlays.py anchoring pattern). The
# earliest start keeps a title out of the beat-start header's slot when the
# word-share point falls inside it (beat 3's PQ follows the extended
# "Transfer: PQ/HLG" header; beat 5's Metadata follows the beat header).
TIMED_TITLES = [
    (2, "ACES", "And Aces", 0.0),
    (3, "PQ", "P Q, the Perceptual Quantizer", 3.7),
    (5, "Metadata", "carries static metadata", 3.0),
    (5, "HDR10+", "H D R ten plus makes", 0.0),
]
TITLE_DUR = 3.6


def _words(text):
    return re.sub(r"[^a-z0-9 ]", " ", text.lower()).split()


def timed_title_windows(beat, seg_dur):
    """[(start, end, text)] of timed titles for beat (1-based)."""
    words = _words(NARR[beat - 1])
    total = max(1, len(words))
    out = []
    for b, text, anchor, earliest in TIMED_TITLES:
        if b != beat:
            continue
        aw = _words(anchor)
        pos = None
        for i in range(len(words) - len(aw) + 1):
            if words[i:i + len(aw)] == aw:
                pos = i
                break
        start = (pos / total) * seg_dur if pos is not None else earliest
        start = max(start, earliest)
        end = start + TITLE_DUR
        if end > seg_dur - 0.3:
            end = seg_dur - 0.3
            start = max(0.0, end - TITLE_DUR)
        out.append((start, end, text))
    return out


def title_slug(text):
    return re.sub(r"[^a-z0-9]", "", text.lower().replace("+", "plus"))


def title_fc(base, beat, seg_dur, hdr_dir, side, first_input=2, hdr_dur=2.9):
    """Overlay filter chain: the beat's topic header at t=0, then its
    timed mid-beat sub-section titles. PNG inputs must be appended to the
    ffmpeg command in the returned order, starting at input `first_input`
    (header first, then timed titles). `base` is the incoming video
    label; returns (png_paths, filter_fragment, out_label)."""
    pngs = [os.path.join(hdr_dir, f"header-{side}-beat{beat}.png")]
    wins = [(0.0, hdr_dur, None)]
    for (s, e, text) in timed_title_windows(beat, seg_dur):
        pngs.append(os.path.join(
            hdr_dir, f"header-{side}-beat{beat}-{title_slug(text)}.png"))
        wins.append((s, e - s, text))
    if side == "portrait":
        # PERSISTENT PORTRAIT TITLES (owner, Nov 28, 2026): a portrait
        # subsection title fades in at its start and does NOT fade out;
        # it stays until the next title's start (or the segment end).
        # Paired (start, png) list sorted by start so a mid-beat title
        # that is listed out of order still hands off correctly.
        paired = sorted(zip([w[0] for w in wins], pngs))
        starts = [s for s, _p in paired]
        pngs = [p_ for _s, p_ in paired]
        frag, prev = [], base
        for k, (s, _png) in enumerate(paired):
            end = starts[k + 1] if k + 1 < len(starts) else seg_dur
            frag.append(f"[{first_input + k}:v]format=rgba,"
                        f"fade=t=in:st={s:.2f}:d=0.3:alpha=1[tt{k}]")
            frag.append(f"{prev}[tt{k}]overlay=0:0:"
                        f"enable='between(t,{s:.2f},{end:.2f})'[tw{k}]")
            prev = f"[tw{k}]"
        return pngs, ";".join(frag), prev
    frag, prev = [], base
    for k, ((s, dur_, _t), _png) in enumerate(zip(wins, pngs)):
        frag.append(f"[{first_input + k}:v]format=rgba,"
                    f"fade=t=in:st={s:.2f}:d=0.3:alpha=1,"
                    f"fade=t=out:st={s + dur_ - 0.3:.2f}:d=0.3:alpha=1[tt{k}]")
        en = (f":enable='between(t,{s:.2f},{s + dur_:.2f})'"
              if k > 0 else "")
        frag.append(f"{prev}[tt{k}]overlay=0:0{en}[tw{k}]")
        prev = f"[tw{k}]"
    return pngs, ";".join(frag), prev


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
