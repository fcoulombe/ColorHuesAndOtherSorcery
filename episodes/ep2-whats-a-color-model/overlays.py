#!/usr/bin/env python3
"""Topic headers + supporting-text overlays for Episode 2 — What is a Color Model?.

Retrofit (Nov 25, 2026, owner's visual standards): every chapter opens with an
on-screen topic header (~2.9s) and carries programmatic supporting text
(key terms / values) timed to the narration by word share. Everything is
PIL-rendered from the data below — never baked into generated clips — so it
can be re-rendered per language later. Overlays are applied ON the existing
segments: no time is inserted, audio is stream-copied, durations unchanged
(the 7-language subtitle tracks are timed to the delivered runtimes).
"""
import json
import os
import re
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ODIR = os.path.join(HERE, "overlays")
os.makedirs(ODIR, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FG = (245, 245, 245)
MUT = (190, 190, 200)
HEADER_DUR = 3.6
CHIP_DUR = 4.6

EP_LABEL = "EPISODE 2"
EP_TITLE = "What Is a Color Model?"
UNIT = ""  # was "CHAPTER" — planning language must never render on screen (owner, Nov 26, 2026)
HEADERS = [
    "A Color Model Is Math",
    "RGB Color Model",
    "Many Kinds of Models",
    "Color Depth",
    "Quantization: The Staircase",
    "Banding: When Steps Show",
]
# Timed MID-BEAT sub-section titles (sub-section title audit, Nov 27,
# 2026): chapter 3 contains three manuscript sub-sections that start
# mid-beat. Each gets a header-style title with its EXACT manuscript name
# at the moment the narration reaches it (word-share timing, like the
# chips). "Additive Color" lands with the additive/subtractive diagram
# (build_umbrella.py's first ch3 switch), "CMYK Color Model" while the
# diagram is still up, before the paint shot. The ADDITIVE/SUBTRACTIVE
# support chips that used to stand in for titles were removed — these
# are the titles now.
MID_TITLES = {
    2: [("Some are additive", "Additive Color"),
        ("Others are subtractive", "Subtractive Color"),
        ("That is C M Y K", "CMYK Color Model")],
}
# Narration (as spoken) — only used to time support chips by word share.
NARRATION = [
    "A color model is a mathematical way to write a color down. Instead of pointing at a color, you describe it with a short list of numbers, called a tuple: three numbers, or sometimes four. That is all a model is. A recipe for turning a color into numbers, and numbers back into a color. And the model alone is not absolute. Those numbers do not name one exact real color until a color space maps them to one.",
    "The model behind every screen is R G B: red, green, and blue, the three additive primaries of light. Every color is just a mix: how much red, how much green, how much blue. All zero is black. All maximum is white. Red is the long wavelength primary, green sits in the middle of the spectrum, and blue is the short wavelength end. Three numbers, millions of colors.",
    "There are lots of different color models. H S V: hue, saturation, and value. Y C B C R splits brightness from color, for video. L M S copies your eyes: one number per cone type. Some are additive: start from black, add light. R G B is one. Others are subtractive: start from white, and each layer of ink, dye, or paint takes light away. That is C M Y K: cyan, magenta, yellow, and black, the printer's inks. Real paint is messier than the model, which is why blue and yellow paint make green, not grey.",
    "But which numbers are allowed? In a computer, each component is an integer with a limited set of values. That limit is the color depth. One bit per component gives two values: zero or one. Eight bits give two hundred fifty six values, zero to two hundred fifty five. Sixteen bits give over sixty five thousand. Add all three components, and eight bits each is the famous twenty four bit color: about sixteen point seven million possible colors.",
    "Limiting the values like this is called quantization. The real world is continuous: a sunset changes smoothly, with no steps. Quantization forces that smooth change onto a staircase. Every in-between color is rounded to the nearest allowed step. Bit depth is the size of that staircase. More bits, finer steps. Fewer bits, coarser steps.",
    "And you can see it. At eight bits per channel, a sky gradient has two hundred fifty six steps, and it looks smooth. Drop to seven bits, then six, then five, then four — just sixteen steps — and the smooth sky slowly breaks into visible bands. That is banding, or posterization. So remember: a color model writes color as numbers. Bit depth quantizes those numbers. And that quantization is what decides how smooth your colors can be.",
]
# (anchor phrase in the narration, on-screen text) per chapter.
SUPPORT = [
    [("three numbers", "e.g. red = (255, 0, 0)"),
     ("tuple", "A color = a tuple of numbers"),
     ("color space maps", "Model + color space = one exact color")],
    [("All zero is black", "All zero = black · all max = white"),
     ("long wavelength", "R = long λ · G = middle · B = short λ")],
    [("lots of different color models", "HSV · YCbCr · LMS · RGB · CMYK · …"),
     ("blue and yellow paint", "Real paint: blue + yellow → green")],
    [("That limit is the color depth", "Levels per channel = 2^n"),
     ("two hundred fifty six", "8 bits = 256 levels · 0–255"),
     ("sixty five thousand", "16 bits = 65,536 levels"),
     ("sixteen point seven million", "24-bit color ≈ 16.7 million colors")],
    [("called quantization", "Quantization = rounding to allowed steps"),
     ("staircase", "Smooth slope → staircase"),
     ("More bits", "More bits = finer steps")],
    [("two hundred fifty six steps", "8 bits · 256 steps — smooth"),
     ("sixteen steps", "4 bits · 16 steps — banding"),
     ("visible bands", "Banding (posterization): the steps show")],
]


def F(path, size):
    return ImageFont.truetype(path, size)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def _fit(dr, text, size, maxw, font=FB):
    while size > 22:
        f = F(font, size)
        if dr.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return F(font, size)


def render_land_header(idx):
    return render_land_header_text(HEADERS[idx], f"header_land_{idx + 1}.png")


def render_land_header_text(title, name):
    p = os.path.join(ODIR, name)
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    # Header = topic title only. No episode-number kicker: the number
    # lives on the intro card and nowhere else (owner rule, Nov 26, 2026).
    tf = _fit(dr, title, 54, 1120)
    tw = dr.textlength(title, font=tf)
    dr.rounded_rectangle([40, 34, 40 + tw + 36, 126],
                         12, fill=(10, 10, 14, 178))
    dr.text((58, 52), title, font=tf, fill=FG + (255,))
    dr.rectangle([58, 52 + tf.size + 12, 58 + 120, 52 + tf.size + 16], fill=ACC + (255,))
    im.save(p)
    return p


def render_chip(idx, j, text):
    p = os.path.join(ODIR, f"chip_land_{idx + 1}_{j + 1}.png")
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    tf = _fit(dr, text, 33, 1120)
    tw = dr.textlength(text, font=tf)
    x0, y0 = 40, 720 - 104
    dr.rounded_rectangle([x0, y0, x0 + tw + 52, y0 + 62], 10, fill=(10, 10, 14, 190))
    dr.rectangle([x0, y0, x0 + 7, y0 + 62], fill=ACC + (255,))
    dr.text((x0 + 24, y0 + 13), text, font=tf, fill=FG + (255,))
    im.save(p)
    return p


def render_port_header(idx):
    return render_port_header_text(HEADERS[idx], f"header_port_{idx + 1}.png")


def render_port_header_text(title, name):
    p = os.path.join(ODIR, name)
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    tf = _fit(dr, title, 40, 620)
    y0, y1 = 96, 176
    dr.rectangle([24, y0, 696, y1], fill=(10, 10, 14, 215))
    dr.rectangle([24, y0, 696, y0 + 5], fill=ACC + (255,))
    tw = dr.textlength(title, font=tf)
    dr.text(((720 - tw) / 2, y0 + 22), title, font=tf, fill=FG + (255,))
    im.save(p)
    return p


def render_port_ep_title():
    """Episode-title banner (portrait, beat 1 only, shown before the topic)."""
    p = os.path.join(ODIR, "header_port_eptitle.png")
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    kick = "COLOR SCIENCE FOR COMPUTER GRAPHICS"
    tf = _fit(dr, EP_TITLE, 44, 620)
    y0, y1 = 96, 200
    dr.rectangle([24, y0, 696, y1], fill=(10, 10, 14, 215))
    dr.rectangle([24, y0, 696, y0 + 5], fill=ACC + (255,))
    kw = dr.textlength(kick, font=F(FB, 20))
    dr.text(((720 - kw) / 2, y0 + 13), kick, font=F(FB, 20), fill=ACC_TXT + (255,))
    tw = dr.textlength(EP_TITLE, font=tf)
    dr.text(((720 - tw) / 2, y0 + 44), EP_TITLE, font=tf, fill=FG + (255,))
    im.save(p)
    return p


def render_port_chip(idx, j, text):
    p = os.path.join(ODIR, f"chip_port_{idx + 1}_{j + 1}.png")
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    tf = _fit(dr, text, 30, 600)
    tw = dr.textlength(text, font=tf)
    x0, y0 = 36, 1052
    dr.rounded_rectangle([x0, y0, x0 + tw + 52, y0 + 64], 10, fill=(10, 10, 14, 195))
    dr.rectangle([x0, y0, x0 + 7, y0 + 64], fill=ACC + (255,))
    dr.text((x0 + 24, y0 + 15), text, font=tf, fill=FG + (255,))
    im.save(p)
    return p


def _words(text):
    return re.sub(r"[^a-z0-9 ]", " ", text.lower()).split()


def chip_windows(idx, d, min_start=None):
    """(start, end, text) per support chip, anchored by word share."""
    if min_start is None:
        min_start = HEADER_DUR + 0.5
    words = _words(NARRATION[idx])
    total = max(1, len(words))
    raw = []
    for anchor, text in SUPPORT[idx]:
        aw = _words(anchor)
        pos = None
        for i in range(len(words) - len(aw) + 1):
            if words[i:i + len(aw)] == aw:
                pos = i
                break
        frac = (pos / total) if pos is not None else 0.5
        raw.append((max(frac * d, min_start), text))
    out = []
    for s, text in raw:
        if out and s < out[-1][1] + 0.4:
            s = out[-1][1] + 0.4
        e = s + CHIP_DUR
        if e > d - 0.3:
            e = d - 0.3
            s = max(min_start, e - CHIP_DUR)
        out.append((s, e, text))
    return out


def mid_windows(idx, d):
    """(start, end, title) per timed mid-beat sub-section title,
    anchored by word share like the chips."""
    words = _words(NARRATION[idx])
    total = max(1, len(words))
    out = []
    for anchor, title in MID_TITLES.get(idx, []):
        aw = _words(anchor)
        pos = None
        for i in range(len(words) - len(aw) + 1):
            if words[i:i + len(aw)] == aw:
                pos = i
                break
        s = (pos / total * d) if pos is not None else 0.0
        out.append((s, min(s + HEADER_DUR, d - 0.3), title))
    return out


def _apply(seg_in, seg_out, items):
    """items: list of (start, end, png_path). Video re-encoded, audio copied."""
    d = dur(seg_in)
    args = ["ffmpeg", "-y", "-i", seg_in]
    for _item in items:
        args += ["-loop", "1", "-t", f"{d:.3f}", "-i", _item[2]]
    fc, prev = [], "[0:v]"
    for k, item in enumerate(items):
        s, e, _png = item[0], item[1], item[2]
        # Persistent items (portrait subsection titles, owner Nov 28,
        # 2026): fade IN only — no fade-out; stays until its end (the
        # next title's start or the segment end).
        persistent = len(item) > 3 and item[3]
        if persistent:
            fc.append(f"[{k + 1}:v]format=rgba,fade=t=in:st={s:.2f}:d=0.3:alpha=1[ov{k}]")
        else:
            fo = max(s + 0.3, e - 0.4)
            fc.append(f"[{k + 1}:v]format=rgba,fade=t=in:st={s:.2f}:d=0.3:alpha=1,"
                      f"fade=t=out:st={fo:.2f}:d=0.4:alpha=1[ov{k}]")
        fc.append(f"{prev}[ov{k}]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[v{k}]")
        prev = f"[v{k}]"
    args += ["-filter_complex", ";".join(fc), "-map", prev, "-map", "0:a",
             "-t", f"{d:.3f}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-r", "30", "-c:a", "copy", seg_out]
    subprocess.run(args, check=True, capture_output=True)


def apply_land(seg_in, seg_out, idx):
    d = dur(seg_in)
    items = [(0.0, HEADER_DUR, render_land_header(idx))]
    for j, (s, e, title) in enumerate(mid_windows(idx, d)):
        items.append((s, e, render_land_header_text(
            title, f"header_land_mid_{idx + 1}_{j + 1}.png")))
    for j, (s, e, text) in enumerate(chip_windows(idx, d)):
        items.append((s, e, render_chip(idx, j, text)))
    _apply(seg_in, seg_out, items)


def apply_port(pseg_in, pseg_out, idx):
    """Portrait: episode title (beat 1, brief) then the subsection
    title, which now PERSISTS until the next subsection title or the
    segment end (owner, Nov 28, 2026). Mid-beat titles (ch3: Additive
    Color / Subtractive Color / CMYK Color Model) replace the current
    title at their timed start and then persist. Support chips stay
    brief."""
    d = dur(pseg_in)
    mids = mid_windows(idx, d)
    starts = [s for (s, _e, _t) in mids]
    if idx == 0:
        first_end = starts[0] if starts else d
        items = [(0.0, HEADER_DUR, render_port_ep_title()),
                 (HEADER_DUR + 0.1, first_end, render_port_header(idx), True)]
        min_start = HEADER_DUR + 3.1
    else:
        first_end = starts[0] if starts else d
        items = [(0.0, first_end, render_port_header(idx), True)]
        min_start = HEADER_DUR + 0.5
    for j, (s, e, title) in enumerate(mids):
        end = starts[j + 1] if j + 1 < len(starts) else d
        items.append((s, end, render_port_header_text(
            title, f"header_port_mid_{idx + 1}_{j + 1}.png"), True))
    for j, (s, e, text) in enumerate(chip_windows(idx, d, min_start)):
        items.append((s, e, render_port_chip(idx, j, text)))
    _apply(pseg_in, pseg_out, items)


if __name__ == "__main__":
    for i in range(len(HEADERS)):
        render_land_header(i)
        render_port_header(i)
    print("overlay PNGs rendered")
