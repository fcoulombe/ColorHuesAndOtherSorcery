#!/usr/bin/env python3
"""Portrait frames + captions for Episode 1 — Intro (720x1280).

Header + clip-card window are drawn here; the chapter clip is overlaid by
build.py at (24,158), size 672x378. Panel below carries one idea per beat.
Captions: narration split across the beat by word share (.ass, Aegisub).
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
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))


def F(p, s):
    return ImageFont.truetype(p, s)


TITLES = [
    "The question",
    "So what are colors anyway?",
    "Five years of color hell",
    "The paradox",
    "Everything reads it differently",
    "The dress: it ends in a brain",
    "The promise",
]
NARR = [
    "\"s R G B. That thing is pretty straightforward, right?\" That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest.",
    "So what are colors anyway? When you think about it, a color doesn't really exist without an observer \u2014 light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image. Red doesn't really exist, except as a word for a certain hue. And you've probably wondered: is your green the same as my green? We can agree easily that something is red. But try communicating one specific shade of red. Dark, light, vibrant \u2014 that's not precise. Try explaining it to the hardware store guy. A photo won't do it either \u2014 nobody knows what light it was taken under.",
    "Fast forward five years, and I am still trying to figure out s R G B, and everything else that spins around color science. Because colors are fundamental to computer graphics. You decode color from every image that comes in, and you encode it again on the way to the display. Get it wrong and you get noise, imprecision, clipping: bad visual quality that no algorithm downstream can undo. You land one color fix, and you break three other use cases. That is color hell, my friend.",
    "And here is the paradox. Most people think they understand colors. Deep down, they don't. So the whole topic gets neglected, kicked down the road, hacked and patched, until the very end, when someone finds the one edge case that makes bad colors a show-stopper. Then you are back-paddling, applying fixes that change colors not just on one product, but on a whole line of products.",
    "Why is it this fragile? Because color is not one thing. Cameras and sensors interpret it differently. File formats store it differently. A P I s, libraries, and hardware each read it their own way. And the standards keep evolving. If you don't define color strictly, your whole pipeline suffers, quietly, at every step.",
    "And at the receiving end sits the strangest part of the pipeline: your visual system. Everyone has one, and everyone's is slightly different. Remember the dress nobody could agree on, blue and black, or white and gold? Same image. Different colors. Because your brain is incredibly flexible: it involuntarily fills in information, guessing the light, before you ever see the result.",
    "So: same numbers, different colors. Same image, different brains. If you want to learn how to dig yourself out of color hell, how color actually works, from light, to numbers, to your screen, this is for you. Let's untangle it.",
]
DISPLAY = [t.replace("s R G B", "sRGB").replace("A P I s", "APIs") for t in NARR]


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
    dr.text((36, 72), f"Episode 1 · Intro", font=F(FR, 24), fill=MUT)
    tf = F(FB, 37)
    title = TITLES[idx]
    while dr.textlength(title, font=tf) > W - 48 and tf.size > 24:
        tf = F(FB, tf.size - 2)
    dr.text((24, 108), title, font=tf, fill=FG)
    dr.rounded_rectangle([24, 158, 696, 536], 14, outline=(70, 70, 76), width=3)
    dr.line([36, 1030, 684, 1030], fill=(60, 60, 66), width=2)
    return im, dr


def monitor(dr, x, y, w, h, col, mark=None, good=True):
    dr.rounded_rectangle([x, y, x + w, y + h], 8, fill=col, outline=(90, 90, 96), width=2)
    dr.rectangle([x + w // 2 - 4, y + h, x + w // 2 + 4, y + h + 14], fill=(90, 90, 96))
    if mark == "check":
        dr.line([x + w * 0.3, y + h * 0.55, x + w * 0.45, y + h * 0.72], fill=(60, 255, 120), width=7)
        dr.line([x + w * 0.45, y + h * 0.72, x + w * 0.72, y + h * 0.3], fill=(60, 255, 120), width=7)
    if mark == "x":
        c = (255, 70, 60)
        dr.line([x + w * 0.32, y + h * 0.3, x + w * 0.68, y + h * 0.7], fill=c, width=7)
        dr.line([x + w * 0.68, y + h * 0.3, x + w * 0.32, y + h * 0.7], fill=c, width=7)


def panel1(dr):
    qf = F(FB, 44)
    q = "\u201csRGB \u2014 that thing is\npretty straightforward,\nright?\u201d"
    dr.multiline_text((48, 590), q, font=qf, fill=FG, spacing=10)
    dr.text((48, 800), "Asked to the head of lookdev", font=F(FR, 27), fill=MUT)
    dr.text((48, 840), "at the VFX studio I was working at", font=F(FR, 27), fill=MUT)
    dr.text((48, 905), "The answer was a stare.", font=F(FB, 30), fill=ACC_TXT)


def panel_color(dr):
    dr.text((48, 585), "SO WHAT ARE COLORS", font=F(FB, 40), fill=FG)
    dr.text((48, 635), "ANYWAY?", font=F(FB, 40), fill=FG)
    dr.text((48, 715), "No observer \u2192 no color", font=F(FR, 29), fill=FG)
    dr.text((48, 762), "Your green = my green?", font=F(FR, 29), fill=FG)
    reds = [(90, 10, 20), (120, 15, 25), (150, 20, 30), (175, 25, 35),
            (200, 30, 40), (220, 40, 45), (235, 55, 55), (250, 75, 70)]
    for i, c in enumerate(reds):
        x = 48 + i * 79
        dr.rectangle([x, 830, x + 66, 916], fill=c, outline=(90, 90, 96), width=2)
    dr.text((48, 945), "Which one is \u201cred\u201d \u2014 exactly?", font=F(FR, 26), fill=MUT)


def panel2(dr):
    dr.text((48, 585), "5 YEARS", font=F(FB, 92), fill=ACC_TXT)
    dr.text((48, 695), "of color hell", font=F(FB, 40), fill=FG)
    monitor(dr, 60, 775, 130, 84, (40, 90, 50), "check")
    dr.text((215, 797), "\u2192  One fix lands\u2026", font=F(FB, 30), fill=FG)
    for i, col in enumerate([(120, 60, 40), (110, 45, 90), (60, 60, 120)]):
        monitor(dr, 60 + i * 205, 880, 130, 84, col, "x")
    dr.text((48, 985), "\u2026three other things break", font=F(FR, 25), fill=MUT)


def panel3(dr):
    y = 700
    dr.line([70, y, 650, y], fill=(90, 90, 96), width=5)
    stages = ["DESIGN", "CODE", "TEST", "REVIEW", "SHIP"]
    for i, s in enumerate(stages):
        x = 80 + i * 140
        dr.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(80, 80, 86))
        tw = dr.textlength(s, font=F(FR, 19))
        dr.text((x - tw / 2, y + 26), s, font=F(FR, 19), fill=MUT)
    dr.text((70, 600), "Color: skipped at every stage", font=F(FR, 28), fill=MUT)
    fx = 620
    dr.polygon([(fx, y - 120), (fx + 95, y - 98), (fx, y - 76)], fill=(230, 40, 35))
    dr.line([fx, y - 120, fx, y], fill=FG, width=5)
    dr.text((330, 830), "SHOW-STOPPER", font=F(FB, 46), fill=(255, 70, 60))
    dr.text((330, 890), "\u2026found at the very end", font=F(FR, 26), fill=MUT)


def chain(dr, y, locked):
    labels = ["CAMERA", "FILE", "GPU / API", "DISPLAY"]
    cols = [(255, 60, 60), (255, 165, 0), (255, 220, 60), (80, 200, 255)]
    x = 42
    for i, lab in enumerate(labels):
        wdt = 138
        c = cols[i] if not locked else cols[0]
        if locked:
            c = (255, 128, 0)
        shift = 0 if locked else i * 14
        dr.rounded_rectangle([x, y, x + wdt, y + 74], 10, outline=FG, width=3)
        tw = dr.textlength(lab, font=F(FB, 21))
        dr.text((x + (wdt - tw) / 2, y + 24), lab, font=F(FB, 21), fill=FG)
        dr.rectangle([x + 8, y - 34, x + wdt - 8, y - 14], fill=(c[0], min(255, c[1] + shift), max(0, c[2] - shift)))
        if locked:
            dr.rounded_rectangle([x + wdt / 2 - 11, y + 84, x + wdt / 2 + 11, y + 106], 4, outline=ACC, width=3)
            dr.arc([x + wdt / 2 - 8, y + 70, x + wdt / 2 + 8, y + 92], 180, 360, fill=ACC, width=3)
        if i < 3:
            dr.text((x + wdt + 4, y + 18), "\u2192", font=F(FB, 30), fill=ACC)
        x += wdt + 36


def panel4(dr):
    dr.text((48, 590), "One image, four readings:", font=F(FR, 28), fill=MUT)
    chain(dr, 700, locked=False)
    dr.text((48, 880), "The colors drift at every hop \u2014", font=F(FR, 27), fill=FG)
    dr.text((48, 918), "quietly, unless color is defined strictly", font=F(FR, 27), fill=FG)


def dress(dr, x, y, stripes):
    pts = [(x + 40, y), (x + 80, y), (x + 72, y + 55), (x + 105, y + 150),
           (x + 15, y + 150), (x + 48, y + 55)]
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.polygon(pts, fill=255)
    lay = Image.new("RGB", (W, H), (0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for i, c in enumerate(stripes):
        xx = x + 10 + i * 22
        ld.rectangle([xx, y - 4, xx + 22, y + 154], fill=c)
    return mask, lay


def panel5(im, dr):
    blue = [(30, 40, 140), (10, 10, 12)]
    gold = [(245, 242, 235), (205, 165, 60)]
    for x0, stripes, lab in [(90, [blue[i % 2] for i in range(5)], "BLUE + BLACK"),
                             (400, [gold[i % 2] for i in range(5)], "WHITE + GOLD")]:
        mask, lay = dress(dr, x0, 590, stripes)
        im.paste(lay, (0, 0), mask)
        tw = dr.textlength(lab, font=F(FB, 24))
        dr.text((x0 + 60 - tw / 2, 758), lab, font=F(FB, 24), fill=FG)
    dr.text((48, 830), "Same pixels \u2014 the brain guesses the light:", font=F(FR, 27), fill=MUT)
    dr.text((48, 885), "LIGHT  \u2192  EYE  \u2192  BRAIN", font=F(FB, 36), fill=ACC_TXT)


def panel6(dr):
    dr.text((48, 590), "The chain, locked end to end:", font=F(FR, 28), fill=MUT)
    chain(dr, 700, locked=True)
    dr.text((48, 880), "LET'S UNTANGLE IT.", font=F(FB, 44), fill=FG)
    dr.text((48, 945), "Light \u00b7 color models \u00b7 spaces \u00b7 displays \u00b7 HDR", font=F(FR, 25), fill=MUT)


PANELS_FN = [panel1, panel_color, panel2, panel3, panel4, None, panel6]
for i in range(7):
    im, dr = base(i)
    if i == 5:
        panel5(im, dr)
    else:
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
CAP_MARGIN_V = 330  # raised from 54 (Nov 27, 2026): at 54 the caption box sat in
# the bottom ~55 px of the 720x1280 frame, exactly where Reels / TikTok /
# Shorts park their UI (Page name, description, search pill) — the owner
# could not read the subtitles on the live Facebook Reel. 330 puts the
# caption text ~330 px above the frame bottom and the box bottom at ~305 px,
# so the whole box clears the ~300 px social UI zone (verified by frame
# grabs in verify-cappos/). Portrait only (this .ass feeds only the
# portrait build); the Cap style's MarginV in HDR above must stay EQUAL to
# this value — the box geometry is derived from it. Ep1 pilot: rollout to
# the other episodes pending owner approval (see Context.md).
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
