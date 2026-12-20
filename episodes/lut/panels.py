#!/usr/bin/env python3
"""Captions for Episode 9 — What is a LUT? (720x1280 portrait .ass).

New portrait pattern (owner correction, Nov 25, 2026): no persistent panel —
panels.py serves captions only; write_ass() splits the DISPLAY narration
across each beat, timed by sentence_windows(): ASR-anchored onsets from
timings.json when it exists (make_timings.py — Nov 30, 2026 fix for
captions drifting seconds off the narration under word share), else word
share over the beat's SPEECH duration (never the padded segment length)."""
import json
import os
import re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280

TITLES = [
    "Compute It Once, Look It Up Forever",
    "One Dimension, Then Three",
    "Table or Math?",
    "The Look in a File",
]
NARR = [
    "Every colour transform you have met so far is math. A matrix multiplies the colour; a curve bends each channel — and a renderer does that arithmetic for every pixel, every frame. A lookup table — a lut — asks a different question: why compute the same answers forever? Compute the transform once, ahead of time, for a spread of input colours, and write the answers down. After that, a pixel is not calculated. It is looked up. The idea comes from film. In the digital intermediate chain — film scanned, graded on a computer, printed back to film — the lut was how the grade travelled: one table telling every machine in the chain what the colourist's choices did to the picture. The trade is as old as computing itself: memory, spent once, buys back arithmetic spent on every pixel, forever.",
    "Start with one dimension. A one D lut is a curve stored as a table: one list of output values per channel. The transfer functions from Episode Seven — gamma, the s R G B curve — fit in one exactly, because each channel minds its own business. But the moment channels talk to each other — a matrix mixes them — one list per channel is not enough. So the table grows: a three D lut is a lattice, a cube of stored colours spread over the whole R G B cube. Your pixel's colour is a point inside it, and the answer is read from the lattice around that point. Real cubes run seventeen, thirty-three, or sixty-five points per side — thirty-three is the working standard — and your colour almost never lands exactly on a point, so the reader interpolates. Most tools blend the eight corners of the little cell your colour fell into — trilinear interpolation; some grading tools prefer a tetrahedral blend of four. Classic practice feeds the table a log encoded image, ten bits per channel, and writes the result straight into the display buffer.",
    "So why not lut everything — or nothing? Do the math, and the transform is exact: no interpolation, no rounding between stored points, no banding from a coarse lattice. Do the math, and the transform stays alive: change one number — the exposure, the gamma — and the curve updates everywhere, instantly. And a formula costs no memory at all. The table's answer is speed, and it is not close. A whole chain of transforms — a matrix, two curves, a tone map — is a pile of arithmetic per pixel; baked into a lut, the chain is a single read. Better still, the table is a texture, and the hardware that samples textures interpolates it for free: a modern G P U grades full H D frames through a three D lut at sixty frames a second and beyond; display controllers carry luts of their own. And the table holds what math cannot: a transform nobody has a formula for — measured data, the response of a film stock, a colourist's afternoon of decisions — because the table does not care where its numbers came from.",
    "Which is why a lut is not only plumbing. A colourist's grade, exported as a cube file, is the look itself — in a file you can email. Film stock emulation is a lut; a show's signature grade is one. On set, the camera shoots flat — log encoded, nothing baked in — while the monitor applies the show lut: the director sees the intended final look, and the negative stays flexible. Game studios art-direct whole scenes with one: the mood of a level, carried in a single texture. Photographers call the same file a preset. But know what a lut is not. It is a snapshot, not the transform: change the grade, and you bake a new one. It cannot look at the picture — nothing in it knows where a pixel sits, or what surrounds it. Make the lattice coarse, and the gaps between its points show up as banding. And a colour outside the cube's range simply has no answer waiting. A lut freezes a transform so the world can use it at the speed of a memory read — engineering and art, in the same small file.",
]


def _display(t):
    t = t.replace("s R G B", "sRGB").replace("R G B", "RGB")
    t = t.replace("G P U", "GPU").replace("H D", "HD")
    t = t.replace("one D", "1D").replace("three D", "3D")
    t = re.sub(r"\bluts\b", "LUTs", t)
    t = re.sub(r"\blut\b", "LUT", t)
    return t


DISPLAY = [_display(t) for t in NARR]


def ass_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


# Beat-join tail room, 1-based beat -> seconds (mirrors build_umbrella.py's
# TAIL_PAD; the audio chain appends this much silence AFTER the fitted
# narration, so captions must be timed inside segment minus pad).
TAIL_PAD = {1: 0.36, 2: 0.43, 3: 0.45}

_TIMINGS = None


def _timings():
    global _TIMINGS
    if _TIMINGS is None:
        p = os.path.join(HERE, "timings.json")
        _TIMINGS = json.load(open(p)) if os.path.exists(p) else False
    return _TIMINGS or None


def sentence_windows(idx, speech_dur):
    """Per-sentence (start, end, word_starts|None) for beat idx (0-based),
    segment-relative seconds. ASR-anchored when timings.json exists
    (word_starts = fitted onset of every DISPLAY word of the sentence);
    otherwise word share over the speech duration."""
    t = _timings()
    if t:
        return [(s["start"], s["end"], s["word_starts"])
                for s in t["beats"][idx]["sentences"]]
    sents = split_sentences(DISPLAY[idx])
    tot = sum(len(s.split()) for s in sents)
    out, t0 = [], 0.0
    for s in sents:
        d = speech_dur * len(s.split()) / tot
        out.append((t0, t0 + d, None))
        t0 += d
    return out


def chunk_bounds(chunks, win):
    """(start, end) per cue chunk of ONE sentence, given its window
    (w0, w1, word_starts|None) from sentence_windows(). With ASR word
    anchors, each chunk starts at its first word's measured onset;
    otherwise the sentence window is shared out by word count."""
    w0, w1, starts = win
    bounds, t = [], w0
    if starts:
        idx = 0
        for c in chunks:
            bounds.append((starts[idx], 0.0))
            idx += len(c.split())
        bounds = [(b[0], bounds[k + 1][0] if k + 1 < len(bounds) else w1)
                  for k, b in enumerate(bounds)]
        return bounds
    tot = sum(len(c.split()) for c in chunks)
    for c in chunks:
        d = (w1 - w0) * len(c.split()) / tot
        bounds.append((t, t + d))
        t += d
    return bounds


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
    """Caption file for beat idx (0-based). `dur` is the beat's fitted
    SPEECH duration (build_umbrella passes segment duration minus
    TAIL_PAD; build.py's segments carry no pad). Cues are sentence/
    clause chunks (cue_chunks) timed by sentence_windows()/chunk_bounds()
    — ASR-anchored when timings.json exists. Each cue is preceded by its
    rounded backing-box drawing, sized from the PIL-measured display
    lines the cue text carries as \\N breaks."""
    wins = sentence_windows(idx, dur)
    timed = []
    for si, s in enumerate(split_sentences(DISPLAY[idx])):
        chunks = cue_chunks(s, "en", measure=lambda t: len(cap_lines(t)))
        for (t0, t1), c in zip(chunk_bounds(chunks, wins[si]), chunks):
            timed.append((t0, t1, c))
    lines = []
    for t, t_end, c in timed:
        d = t_end - t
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
