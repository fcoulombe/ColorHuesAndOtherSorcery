#!/usr/bin/env python3
"""Topic headers + supporting-text overlays for Episode 1 — Intro.

Retrofit (Nov 25, 2026, owner's visual standards): every beat opens with an
on-screen topic header (~3.6s) and carries programmatic supporting text
(key terms / values) timed to the narration by word share. Everything is
PIL-rendered from the data below — never baked into generated clips — so it
can be re-rendered per language later. Overlays are applied ON the existing
segments: no time is inserted, audio is stream-copied, durations unchanged
(the 7-language subtitle tracks are timed to the delivered runtimes).

Text pass (Nov 27, 2026, owner feedback on the published cut): the text
must TEACH, not echo the production blueprint. Headers are the
manuscript's own sub-section names where a beat starts one (Intro tab:
"Color", "The Dress: Perception" — per series-episode-map.md); beats
that open or close the episode, or continue a sub-section, get a plain
content title instead. Exception (owner ruling, Nov 27, 2026): a
manuscript name that reads as meaningless to a viewer does not go on
screen — beat 3's "Real World Application" was removed for this reason
and that beat opens with NO header (its HEADERS entry is None). No production
labels ("Cold open", "The promise") ever reach the screen. Headers stay
up 3.6 s, chips 5.8 s, so they can be read.

Chip redesign (Nov 27, 2026, owner feedback round 2: the gloss-style
chips were "still pretty useless and disconnected"; owner chose
"keep the chips, but rework them again" over removing them). New rules:
a chip must ADD information the narration does NOT say — a number, a
date, a proper name, an exact written form, a concrete fact, or a
relationship made visible. NO dictionary definitions or glosses, no
slogans, no narration echoes. MAXIMUM ONE chip per beat; beats may
have none. Prefer chips that annotate the visual on screen. Ep1 went
from 15 chips to 4 (beats 1, 2, 5, 6); full rationale in
chip-redesign.md. DESIGN PASS ONLY — pending owner approval.
"""
import json
import os
import re
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ODIR = os.path.join(HERE, "overlays")
os.makedirs(ODIR, exist_ok=True)
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
ACC = (255, 128, 0)
ACC_TXT = (255, 255, 255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC stays for shapes only
FG = (245, 245, 245)
MUT = (190, 190, 200)
HEADER_DUR = 3.6
CHIP_DUR = 5.8

EP_LABEL = "EPISODE 1"
EP_TITLE = "Colors are complicated"
UNIT = ""  # was "BEAT" — planning language must never render on screen (owner, Nov 26, 2026)
# Beat -> header. Manuscript sub-section names (Intro tab, per
# series-episode-map.md) are used verbatim where the beat starts that
# sub-section; other beats carry a plain content title (see docstring).
HEADERS = [
    "It started with a question about sRGB",  # opening anecdote — no sub-section
    "Color",  # manuscript sub-section
    None,  # was "Real World Application" (manuscript sub-section) — removed by
           # owner ruling Nov 27, 2026: meaningless to a viewer; beat opens bare
    "Everyone thinks they understand color",  # continues Real World Application
    "Everything reads color differently",  # continues Real World Application
    "The Dress: Perception",  # manuscript sub-section
    "How color actually works",  # closing — no sub-section
]
# Narration (display spelling) — only used to time support chips by word share.
NARRATION = [
    "\"sRGB. That thing is pretty straightforward, right?\" That is the question that got me into this mess. I asked it to the head of lookdev at the VFX studio I was working at. He just stared back at me, shell-shocked. You could tell he had one too many color battle scars. And that picked my interest.",
    "So what are colors anyway? When you think about it, a color doesn't really exist without an observer — light bounces off the world, reaches your eye, and your visual system interprets it as a colorful image. Red doesn't really exist, except as a word for a certain hue. And you've probably wondered: is your green the same as my green? We can agree easily that something is red. But try communicating one specific shade of red. Dark, light, vibrant — that's not precise. Try explaining it to the hardware store guy. A photo won't do it either — nobody knows what light it was taken under.",
    "Fast forward five years, and I am still trying to figure out sRGB, and everything else that spins around color science. Because colors are fundamental to computer graphics. You decode color from every image that comes in, and you encode it again on the way to the display. Get it wrong and you get noise, imprecision, clipping: bad visual quality that no algorithm downstream can undo. You land one color fix, and you break three other use cases. That is color hell, my friend.",
    "And here is the paradox. Most people think they understand colors. Deep down, they don't. So the whole topic gets neglected, kicked down the road, hacked and patched, until the very end, when someone finds the one edge case that makes bad colors a show-stopper. Then you are back-paddling, applying fixes that change colors not just on one product, but on a whole line of products.",
    "Why is it this fragile? Because color is not one thing. Cameras and sensors interpret it differently. File formats store it differently. APIs, libraries, and hardware each read it their own way. And the standards keep evolving. If you don't define color strictly, your whole pipeline suffers, quietly, at every step.",
    "And at the receiving end sits the strangest part of the pipeline: your visual system. Everyone has one, and everyone's is slightly different. Remember the dress nobody could agree on, blue and black, or white and gold? Same image. Different colors. Because your brain is incredibly flexible: it involuntarily fills in information, guessing the light, before you ever see the result.",
    "So: same numbers, different colors. Same image, different brains. If you want to learn how to dig yourself out of color hell, how color actually works, from light, to numbers, to your screen, this is for you. Let's untangle it.",
]
# (anchor phrase in the narration, on-screen text) per beat. Chip
# redesign (Nov 27, 2026 — see docstring and chip-redesign.md): at most
# ONE chip per beat, only where it adds information the narration never
# states (a date, a proper name, an exact written form, a concrete fact,
# or a relationship made visible), ideally annotating the visual on
# screen. No definitions, no glosses, no echoes. Beats 3, 4 and 7 carry
# no chip on purpose: everything true there is already said out loud.
SUPPORT = [
    # Beat 1: the narration never expands sRGB or says where it came from.
    [("sRGB", "sRGB = standard RGB (HP & Microsoft, 1996)")],
    # Beat 2: annotates the Pantone swatch book on screen in scene 2 —
    # the narration never names it or mentions numbered shades.
    [("hardware store guy", "Pantone gives every shade a name and a number")],
    [],
    [],
    # Beat 5: the device-chain visual made legible — the narration lists
    # the readers piecemeal but never draws the path an image travels.
    # Anchored at the list's first item so the chip sits inside scene 1
    # (the chain clip; scene 2 is the multi-device desk shot).
    [("Cameras and sensors", "Camera → File → GPU / API → Display")],
    # Beat 6: the narration never dates the Dress or resolves it — the
    # real dress (Roman Originals) is blue and black; the photo went
    # viral in February 2015. Anchored early so the chip stays inside
    # scene 1 (the dress; scene 2 is the eye close-up).
    [("Everyone has one", "February 2015 — the real dress is blue and black")],
    [],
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
    if HEADERS[idx] is None:
        return None  # beat carries no header (owner ruling — see HEADERS)
    p = os.path.join(ODIR, f"header_land_{idx + 1}.png")
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    # Header = topic title only. No episode-number kicker: the number
    # lives on the intro card and nowhere else (owner rule, Nov 26, 2026).
    title = HEADERS[idx]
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
    if HEADERS[idx] is None:
        return None  # beat carries no header (owner ruling — see HEADERS)
    p = os.path.join(ODIR, f"header_port_{idx + 1}.png")
    im = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    title = HEADERS[idx]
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


def _apply(seg_in, seg_out, items):
    """items: list of (start, end, png_path[, persistent]). Video re-encoded, audio copied."""
    if not items:
        # Beat carries no overlays at all (header removed, no chips):
        # pass the segment through untouched.
        shutil.copyfile(seg_in, seg_out)
        return
    d = dur(seg_in)
    args = ["ffmpeg", "-y", "-i", seg_in]
    for _item in items:
        args += ["-loop", "1", "-t", f"{d:.3f}", "-i", _item[2]]
    fc, prev = [], "[0:v]"
    for k, item in enumerate(items):
        s, e, _png = item[0], item[1], item[2]
        # Persistent items (portrait subsection titles, owner Nov 28,
        # 2026): fade IN only — no fade-out; the overlay stays until
        # its end (next title's start or the segment end).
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
    items = []
    if HEADERS[idx] is not None:
        items.append((0.0, HEADER_DUR, render_land_header(idx)))
    for j, (s, e, text) in enumerate(chip_windows(idx, d)):
        items.append((s, e, render_chip(idx, j, text)))
    _apply(seg_in, seg_out, items)


def apply_port(pseg_in, pseg_out, idx):
    """Portrait: episode title (beat 1, brief) then the subsection
    title, which now PERSISTS for the whole beat (owner, Nov 28, 2026:
    "it's good to remember what this is talking about"); support chips
    stay brief. Beats whose HEADERS entry is None carry no title at
    all — the previous beat's title does not carry over (each segment
    is rendered separately)."""
    d = dur(pseg_in)
    if idx == 0:
        items = [(0.0, HEADER_DUR, render_port_ep_title())]
        if HEADERS[idx] is not None:
            items.append((HEADER_DUR + 0.1, d, render_port_header(idx), True))
        min_start = 2 * HEADER_DUR + 0.6
    else:
        items = []
        if HEADERS[idx] is not None:
            items.append((0.0, d, render_port_header(idx), True))
        min_start = HEADER_DUR + 0.5
    for j, (s, e, text) in enumerate(chip_windows(idx, d, min_start)):
        items.append((s, e, render_port_chip(idx, j, text)))
    _apply(pseg_in, pseg_out, items)


if __name__ == "__main__":
    for i in range(len(HEADERS)):
        render_land_header(i)
        render_port_header(i)
    print("overlay PNGs rendered")
