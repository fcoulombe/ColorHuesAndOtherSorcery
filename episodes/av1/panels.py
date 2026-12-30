#!/usr/bin/env python3
"""Captions for Episode 81 (Video Codecs) (720x1280 portrait .ass).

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

TITLES = ['The Royalty-Free Answer', 'Bigger Blocks, More Directions', 'Loop Restoration and Film Grain', 'A Still Picture and the Hardware Wait']
NARR = ['The last episodes followed two families: the em-peg line, from H two six four to H two six five, and the open line, from V P nine and its relatives. A V one is where the open line answers H two six five head on. It comes from the Alliance for Open Media, an industry consortium launched in two thousand and fifteen to build media technology anyone could use without paying royalties. Its members, as the Alliance names them, span streaming services, browser makers, and chip companies — the whole chain a web codec has to travel. A V one was designed as the royalty-free successor to V P nine: the same job, moving pictures over the internet, at four K and beyond, on any modern device at any bandwidth, but a generation more efficient. Its bitstream specification was released in two thousand and eighteen, frozen so chip makers could build it in silicon. No licence fee to encode, no licence fee to decode, no fee to distribute. That freedom was the point, as much as the compression itself.', 'The compression comes from giving the encoder more, and finer, choices at every step the earlier episodes described. Where V P nine started from sixty-four by sixty-four blocks, A V one starts from superblocks up to one hundred and twenty-eight by one hundred and twenty-eight, and splits them in many more shapes, T shapes and long thin strips among them, so flat areas stay in one big block, saving bits on describing them, and busy edges get small ones that follow the picture. Inside a frame, prediction can point in fifty-six directions, against eight in V P nine, so an edge at almost any angle can be guessed well from its neighbours. Between frames, motion is no longer just sliding sideways in straight lines: warped motion can follow a zoom, a rotation, or a camera pan that changes shape as it moves, and overlapped block motion compensation blends neighbouring predictions at the edges, so block borders do not show as seams. Every extra choice is a chance to guess the picture better — and less left over to store.', 'After prediction, A V one cleans up its work inside the decoding loop. Loop restoration repairs detail lost before the frame becomes a reference, so errors are not copied forward. Then comes the trick film lovers should know. Grain is almost random, and random detail is the most expensive to store. So A V one strips grain, sends the clean picture, and carries a description of it — its strength and its texture. The decoder synthesizes grain from that description and lays it over the picture. The grain you see is not the filmed grain, but looks like it, and costs almost nothing. Its makers claim about thirty percent better compression than V P nine and H two six five at the same quality, though the exact gain depends on the picture and the encoder. The price was speed: the first encoder was an unoptimized reference, far slower than what it replaced.', "An A V one frame is a still picture: A V I F, the A V one image file format. It stores an A V one intra frame inside an H E I F style box, picking up where Web P left off. A V I F is lossless or lossy, carries transparency, and keeps its range: up to twelve-bit color, with H D R and wide gamut. Adoption took the hardware. Netflix first streamed A V one to phones in two thousand and twenty, and to televisions the year after. As of late twenty twenty-six, Netflix reports more than a third of its viewing streams in A V one, and hardware decoding sits in chips, from Apple's A seventeen Pro to N V I D I A's R T X forty series cards, which encode it in hardware. The pictures now travel small. What they mean is a labelling question."]


def _display(t):
    # Spoken-form -> display-form conversions for captions.
    t = t.replace('A V I F', 'AVIF')
    t = t.replace('A V one', 'AV1')
    t = t.replace('V P nine', 'VP9')
    t = t.replace('H two six five', 'H.265')
    t = t.replace('H two six four', 'H.264')
    t = t.replace('em-peg', 'MPEG')
    t = t.replace('H E I F', 'HEIF')
    t = t.replace('H D R', 'HDR')
    t = t.replace('N V I D I A', 'NVIDIA')
    t = t.replace('R T X forty series', 'RTX 40 series')
    t = t.replace('A seventeen Pro', 'A17 Pro')
    t = t.replace('Web P', 'WebP')
    t = t.replace('one hundred and twenty-eight by one hundred and twenty-eight', '128×128')
    t = t.replace('sixty-four by sixty-four', '64×64')
    t = t.replace('fifty-six directions', '56 directions')
    t = t.replace('against eight in', 'against 8 in')
    t = t.replace('two thousand and fifteen', '2015')
    t = t.replace('two thousand and eighteen', '2018')
    t = t.replace('two thousand and twenty', '2020')
    t = t.replace('December twenty twenty-six', 'December 2026')
    t = t.replace('late twenty twenty-six', 'late 2026')
    t = t.replace('about thirty percent', 'about 30%')
    t = t.replace('up to twelve-bit color', 'up to 12-bit color')
    t = t.replace('four K', '4K')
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
TAIL_PAD = {1: 0.30, 2: 0.19, 3: 0.34}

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
