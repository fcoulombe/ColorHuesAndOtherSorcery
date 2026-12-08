#!/usr/bin/env python3
"""Captions for Episode 14 — BT Standards (720x1280 .ass, word-share).

Pattern follows Episodes 1/5/6 panels.py: NARR is the TTS text (spaced
spellings), DISPLAY is the caption text. write_ass(idx, dur) is called by
build.py with the real segment duration. Panel PNGs are no longer used by
the current portrait pattern (full-frame visual + burned captions).
"""
import json
import os
import re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
os.makedirs(PANELS, exist_ok=True)
W, H = 720, 1280
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (170, 170, 165); ACC = (255, 128, 0); ACC_TXT = (255, 255, 255)
FD = "/usr/share/fonts/truetype/dejavu"; FB = f"{FD}/DejaVuSans-Bold.ttf"; FR = f"{FD}/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)

TITLES = [
    "ITU-R Recommendations",
    "One Picture: The Triangle",
    "Rec. 601 and Rec. 709",
    "Rec. 2020 and Rec. 2100",
    "BT.1886 — The SDR Display Curve",
]
NARR = [
    "You've probably heard these names: Rec. seven oh nine, Rec. twenty twenty, S T twenty eighty-four. But what are they? Documents — and the two recommendations share an author, the I T U: the International Telecommunication Union, the United Nations agency for communication technology. Its radiocommunication sector, the I T U R, publishes Recommendations: formal documents, each with a series and a number, defining how broadcasting is supposed to work. The B T series is the television series. Rec. seven oh nine, Recommendation B T seven oh nine, is the document that fixed the colors of H D T V. Rec. twenty twenty is its successor for ultra high definition, with a far wider gamut. So a B T number is not a color space by itself: it is the address of the document that defines one. And these documents are not loose suggestions: they pin down the numbers everyone must agree on, so a program made anywhere plays correctly everywhere.",
    "Every standard here can be drawn as one picture. Take the map of all visible colors: the chromaticity diagram. A standard picks three primaries, a red, a green, and a blue, and joins them into a triangle. That triangle is the gamut: every color the system can reproduce lives inside it. And one thing never changes: the white point, D sixty-five, the daylight white sitting in the middle. Standards differ because their triangles differ.",
    "But a standard is more than its triangle: it is a whole package. It pins down the primaries and the white point, and also the resolution, the frame rates, the scanning, the bit depth, and how colors become numbers. Rec. six oh one, from nineteen eighty-two, turned analog television into digital video: seven twenty across, four eighty-six or five seventy-six lines, interlaced, twenty-five or just under thirty frames a second. Rec. seven oh nine, in the nineteen nineties, rebuilt it for high definition: nineteen twenty by ten eighty, sixteen by nine, progressive, frame rates from twenty-four to sixty. Its triangle grows slightly, on the same D sixty-five. And the twist: s R G B uses exactly the same primaries and white point, so H D colors are also the web's colors.",
    "Rec. twenty twenty, from twenty twelve, takes the package to ultra high definition: four K and eight K pictures, progressive only, ten or twelve bits deep, frame rates up to one hundred and twenty. And the triangle leaps: all three primaries sit on the edge of the visible map itself, single wavelengths of pure color. Rec. twenty-one hundred, from twenty sixteen, keeps that wide gamut and that frame-rate range, and changes the one thing left: how brightness is encoded. Out goes the old gamma curve; in come P Q and H L G, two transfer functions built for high dynamic range. That is H D R television, and the pattern is the point: every generation keeps the shape of the package, and widens every number in it.",
    "One piece Rec. seven oh nine left open: what the display itself does with the signal. B T eighteen eighty-six, from twenty eleven, filled that gap: it is the reference display curve for standard dynamic range. Roughly a gamma of two point four, with a small offset at black: the response of the old C R T studio monitors, written down so every screen aims at the same target. It says nothing about color at all: purely how brightness in becomes brightness out.",
]
DISPLAY = [
    t.replace("B T six oh one", "BT.601").replace("Rec. six oh one", "Rec.601")
     .replace("B T eighteen eighty-six", "BT.1886").replace("B T", "BT")
     .replace("I T U R", "ITU-R").replace("I T U", "ITU").replace("D sixty-five", "D65")
     .replace("five twenty-five", "525").replace("six twenty-five", "625")
     .replace("sixty hertz", "60 Hz").replace("fifty hertz", "50 Hz")
     .replace("Y C B C R", "YCbCr").replace("four two two", "4:2:2")
     .replace("D V D", "DVD").replace("nineteen eighty-two", "1982")
     .replace("BT seven oh nine", "BT.709")
     .replace("S T twenty eighty-four", "ST 2084")
     .replace("Rec. seven oh nine", "Rec.709").replace("seven oh nine", "709")
     .replace("One thousand eighty", "1080").replace("nineteen twenty", "1920")
     .replace("sixteen by nine", "16:9").replace("s R G B", "sRGB")
     .replace("H D T V", "HDTV").replace("H D", "HD").replace("Rec. twenty twenty", "Rec.2020")
     .replace("twenty twenty", "2020").replace("twenty twelve", "2012")
     .replace("Rec. twenty-one hundred", "Rec.2100").replace("twenty sixteen", "2016")
     .replace("P Q", "PQ").replace("H L G", "HLG").replace("H D R", "HDR")
     .replace("S D R", "SDR").replace("two point four", "2.4").replace("C R T", "CRT")
     .replace("twenty eleven", "2011").replace("H dot two seven three", "H.273")
     .replace("C I C P", "CICP").replace("I C C", "ICC")
     .replace("A V C", "AVC").replace("H E V C", "HEVC").replace("V V C", "VVC").replace("A V I F", "AVIF")
    for t in NARR
]

DISPLAY = [t.replace("Seven oh nine", "709").replace("HD R", "HDR")
             .replace("nineteen nineties", "1990s")
             .replace("seven twenty", "720").replace("four eighty-six", "486")
             .replace("five seventy-six", "576").replace("ten eighty", "1080")
             .replace("twenty-four to sixty", "24 to 60")
             .replace("twenty-five", "25").replace("just under thirty frames", "just under 30 frames")
             .replace("four K", "4K").replace("eight K", "8K")
             .replace("one hundred and twenty", "120")
             .replace("ten or twelve bits", "10 or 12 bits")
             .replace("H dot two six four", "H.264").replace("H dot two six five", "H.265")
             .replace("six oh one", "601")
            for t in DISPLAY]

# minimal legacy panel stills (unused by current build)
for i in range(len(TITLES)):
    im = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(im)
    dr.text((36, 34), "COLOR, HUES, AND OTHER SORCERY", font=F(FB, 25), fill=ACC_TXT)
    dr.text((36, 72), "Episode 10 · BT Standards", font=F(FR, 24), fill=MUT)
    dr.text((24, 108), TITLES[i], font=F(FB, 32), fill=FG)
    im.save(os.path.join(PANELS, f"beat{i+1}.png"))
print("frames done")

def ass_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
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
    (make_timings.py — Dec 3, 2026 port of the Ep7/Ep8 fix: the old
    word-share timing drifted up to 5.6 s against measured onsets on
    this episode); otherwise word share over the speech duration.
    This episode has no TAIL_PAD: the segment IS the fitted take, so
    `speech_dur` is the full segment duration."""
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


def write_ass(idx, dur):
    """Caption file for beat idx (0-based) timed to the real segment
    length. Cues are sentence/clause chunks (cue_chunks) timed by
    sentence_windows()/chunk_bounds() — ASR-anchored when timings.json
    exists; each cue is preceded by its rounded backing-box drawing,
    sized from the PIL-measured display lines the cue text carries as
    \\N breaks."""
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
