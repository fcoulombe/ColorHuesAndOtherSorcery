#!/usr/bin/env python3
"""Portrait frames + captions for Episode 6 — Dynamic Range (720x1280).

Header + clip-card window are drawn here; the chapter clip is overlaid by
build.py at (24,158), size 672x378. Panel below carries one idea per beat.
Captions: narration split across the beat by word share (.ass, Aegisub).
Same pattern as Episode 1's panels.py.
"""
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
RED = (255, 70, 60)
CYAN = (90, 200, 255)
FD = "/usr/share/fonts/truetype/dejavu"
FB = f"{FD}/DejaVuSans-Bold.ttf"
FR = f"{FD}/DejaVuSans.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


TITLES = [
    "Dynamic range: count in stops",
    "The squeeze",
    "Gamma: a deliberate bend",
    "Why gamma works: your eyes",
    "BT.1886: gamma as transfer function",
    "Tone mapping",
    "The toe and the shoulder",
]
NARR = [
    "Dynamic range is a ratio: the largest value a system can handle, divided by the smallest. For light, we usually count it in stops. One stop is a doubling of light. Two stops, four times as much. Ten stops, about a thousand times. A real scene at sunset can hold fourteen stops or more, from deep shadow to the bright sky. That gap, between the brightest and the darkest, is the range everything else has to fit.",
    "Here is the problem. Cameras can capture all of that, and files can keep it — but an S D R screen can't show it all. A good S D R display might manage eight or nine stops. The scene has fourteen. So somewhere between the world and your screen, the range has to shrink. That shrinking is called dynamic range compression. Done badly, shadows crush to black and highlights blow out to white. Done well, everything survives, just closer together.",
    "The oldest tool for that squeeze is gamma. Gamma is a power law: V out equals A times V in, raised to the power gamma. With A equal to one, input and output both live between zero and one. Raise the power, and the midtones and shadows lift or sink, while black stays black and white stays white. Gamma is not a flaw in old screens. It is a deliberate bend, applied on purpose.",
    "Why bend the signal at all? Because your eyes do something similar. Human brightness perception follows roughly a power function. You are far more sensitive to small differences in the dark than in the bright. In shadow, a tiny step is obvious. In bright light, the same step is invisible. So gamma encoding spends the limited bits where your eyes notice, and saves them where they do not. Without it, highlights hoard bits nobody can see, and the shadows fall apart into visible bands.",
    "Last episode we met the transfer functions that move light into numbers and back. Gamma is the transfer function of the S D R world. The reference display standard, B T eighteen eighty-six, defines the display side as a pure power law with a gamma of two point four. That number is no accident: it approximates the response of the old C R T tubes every early display was built around. Every S D R screen you own is graded against it.",
    "Tone mapping is the modern, smarter squeeze. Instead of one fixed curve for everything, it maps a high dynamic range scene into the limited range of a display, scene by scene. The goal is not just to fit the numbers. It is to preserve the detail and the color appearance of the original: texture in the clouds, faces in the shade. And it protects the highlight headroom, the brightest part of the scene, rolling it off gently instead of clipping it flat to white.",
    "That gentle roll-off has a name, and so does its twin at the bottom. Filmic curves borrow their anatomy from film. The high end of the curve is the shoulder: instead of running straight into the ceiling and clipping, it bends, compressing the brightest highlights. The low end is the toe: it flattens gradually, compressing the deepest shadows instead of dropping them off a cliff. The middle stays straight, so mid-tones keep their normal contrast. And this is how you reach more stops. The stops beyond the display's range are not thrown away — they are squeezed into the toe and the shoulder, several stops of highlight folded into the roll-off. They carry less separation than mid-tones, but they survive. Gentle beats gone.",
]
DISPLAY = [t.replace("S D R", "SDR").replace("B T eighteen eighty-six", "BT.1886")
             .replace("C R T", "CRT") for t in NARR]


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
    dr.text((36, 72), "Episode 6 · Dynamic Range", font=F(FR, 24), fill=MUT)
    tf = F(FB, 37)
    title = TITLES[idx]
    while dr.textlength(title, font=tf) > W - 48 and tf.size > 24:
        tf = F(FB, tf.size - 2)
    dr.text((24, 108), title, font=tf, fill=FG)
    dr.rounded_rectangle([24, 158, 696, 536], 14, outline=(70, 70, 76), width=3)
    dr.line([36, 1030, 684, 1030], fill=(60, 60, 66), width=2)
    return im, dr


def stops_bar(dr, x, y, w, stops, total, col, label):
    dr.text((x, y), label, font=F(FB, 24), fill=MUT)
    y += 38
    seg = w / total
    for i in range(stops):
        c = col if i < stops else (40, 40, 46)
        dr.rectangle([x + i * seg + 1, y, x + (i + 1) * seg - 1, y + 54],
                     fill=c, outline=(20, 20, 24), width=1)
    for i in range(stops, total):
        dr.rectangle([x + i * seg + 1, y, x + (i + 1) * seg - 1, y + 54],
                     outline=(60, 60, 66), width=1)
    return y + 54


def panel1(dr):
    dr.text((48, 585), "One stop = light × 2", font=F(FB, 34), fill=FG)
    stops_bar(dr, 48, 660, 624, 14, 14, (255, 190, 60), "A SUNSET SCENE — 14 STOPS")
    stops_bar(dr, 48, 830, 624, 8, 14, CYAN, "A GOOD SDR DISPLAY — 8 STOPS")
    dr.text((48, 985), "The gap is what has to fit", font=F(FR, 26), fill=MUT)


def panel2(dr):
    dr.text((48, 585), "DYNAMIC RANGE COMPRESSION", font=F(FB, 31), fill=FG)
    stops_bar(dr, 48, 650, 624, 14, 14, (255, 190, 60), "SCENE — 14 STOPS")
    ar = 190
    dr.polygon([(ar - 55, 800), (ar + 55, 800), (ar, 850)], fill=ACC)
    stops_bar(dr, 48, 862, 380, 8, 8, CYAN, "SDR DISPLAY — 8 STOPS")
    dr.text((470, 905), "Badly: crushed\n+ blown out", font=F(FR, 24), fill=RED)


def mini_plot(dr, x, y, w, h, curves):
    for i in range(1, 4):
        gx = x + w * i / 4
        gy = y + h * i / 4
        dr.line([gx, y, gx, y + h], fill=(45, 45, 52), width=1)
        dr.line([x, gy, x + w, gy], fill=(45, 45, 52), width=1)
    dr.rectangle([x, y, x + w, y + h], outline=(90, 90, 96), width=2)
    xs = np.linspace(0, 1, 120)
    for fn, col, wd in curves:
        pts = [(x + v * w, y + h - fn(v) * h) for v in xs]
        dr.line(pts, fill=col, width=wd)


def panel3(dr):
    dr.text((48, 600), "Vout = A · Vin^γ", font=F(FB, 54), fill=FG)
    mini_plot(dr, 120, 700, 480, 260,
              [(lambda v: v, (150, 150, 158), 3),
               (lambda v: v ** (1 / 2.2), CYAN, 5),
               (lambda v: v ** 2.2, ACC, 5),
               (lambda v: v ** 2.4, RED, 5)])
    dr.text((48, 985), "γ = 1.0 · 2.2 · 2.4 — black and white stay pinned",
            font=F(FR, 24), fill=MUT)


def panel4(dr):
    dr.text((48, 585), "Sensitivity: a power function", font=F(FB, 30), fill=FG)
    # dark end: fine steps, clearly distinct
    x0, y = 48, 660
    for i in range(10):
        v = (i / 40) ** 2.2
        g = int(v * 255) + 12
        dr.rectangle([x0 + i * 63, y, x0 + i * 63 + 58, y + 90], fill=(g, g, g))
    dr.text((48, 765), "In shadow, a tiny step is obvious", font=F(FR, 26), fill=FG)
    # bright end: same-size light steps, indistinguishable
    y = 830
    for i in range(10):
        v = 0.82 + i * 0.018
        g = int((v ** 2.2) * 255)
        dr.rectangle([x0 + i * 63, y, x0 + i * 63 + 58, y + 90], fill=(g, g, g))
    dr.text((48, 935), "In bright light, the same step vanishes", font=F(FR, 26), fill=FG)
    dr.text((48, 985), "Gamma spends bits where eyes notice", font=F(FB, 26), fill=ACC_TXT)


def panel5(dr):
    dr.text((48, 590), "BT.1886", font=F(FB, 76), fill=ACC_TXT)
    dr.text((48, 685), "The SDR display reference", font=F(FR, 30), fill=FG)
    mini_plot(dr, 120, 745, 480, 210,
              [(lambda v: v, (110, 110, 118), 3),
               (lambda v: v ** 2.4, ACC, 6)])
    dr.text((48, 980), "A pure power law, γ = 2.4 — the old CRT's answer, kept",
            font=F(FR, 23), fill=MUT)


def panel6(dr):
    dr.text((48, 585), "Fit the range, keep the scene", font=F(FB, 31), fill=FG)
    def scurve(v):
        return v * v * (3 - 2 * v) * 0.35 + v * 0.65
    mini_plot(dr, 120, 650, 480, 240,
              [(lambda v: min(v * 1.6, 1.0), RED, 4),
               (scurve, ACC, 6)])
    dr.text((48, 915), "Red: hard clip — highlights flat to white", font=F(FR, 25), fill=RED)
    dr.text((48, 955), "Orange: the shoulder rolls off — headroom kept", font=F(FR, 25), fill=ACC_TXT)


def panel7(dr):
    dr.text((48, 585), "Bend the ends, keep the stops", font=F(FB, 31), fill=FG)
    def filmic(v):
        t = np.tanh((v - 0.5) * 2.2) / np.tanh(1.1)
        return 0.5 + 0.5 * t
    mini_plot(dr, 120, 650, 480, 240,
              [(lambda v: min(max((v * 14 - 3) / 8, 0.0), 1.0), RED, 4),
               (filmic, ACC, 6)])
    dr.text((150, 855), "Toe", font=F(FB, 26), fill=ACC_TXT)
    dr.text((520, 665), "Shoulder", font=F(FB, 26), fill=ACC_TXT)
    dr.text((48, 915), "Red: straight line — the ends clip and stops die", font=F(FR, 25), fill=RED)
    # FR 19, not 25 like the line above: with the SDR qualifier added
    # (Nov 29, 2026) the sentence measures 817 px at size 25 — wider
    # than the 672 px available; 19 keeps the full wording on one line.
    dr.text((48, 955), "Orange: toe + shoulder squeeze 14 stops into an SDR display's 8", font=F(FR, 19), fill=ACC_TXT)


PANELS_FN = [panel1, panel2, panel3, panel4, panel5, panel6, panel7]
for i in range(7):
    im, dr = base(i)
    PANELS_FN[i](dr)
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
