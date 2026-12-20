#!/usr/bin/env python3
"""Render merged intro cards for every CHAOS episode.

One opening screen per episode: the series sting (cover art + CHAOS +
subtitle + credit) with the EPISODE title faded in on the same screen,
held to 10.0 s total while the dub master plays continuously (fade-out
over the last 0.8 s). Replaces the old sting + separate title card.

Outputs per episode folder: intro-card.mp4 (1280x720) and
intro-card-portrait.mp4 (720x1280). Titles are read from each episode's
build_umbrella.py (EP_LABEL / EP_TITLE). VM-side authoring tool: the
cards are finished assets that get synced to the Mac like the clips.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EPS = os.path.join(ROOT, "episodes")
SHARED = os.path.join(ROOT, "episode")
DUB = os.path.join(SHARED, "dub-intro-melodica.wav")
STING = {"landscape": os.path.join(SHARED, "series-intro-sting-48k.mp4"),
         "portrait": os.path.join(SHARED, "series-intro-sting-portrait-48k.mp4")}
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
ORANGE = (255, 128, 0)
WHITE = (245, 245, 245)
GREY = (190, 190, 200)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(" ".join(cmd[:3]) + " ...\n" + r.stderr[-800:])


def fit(draw, text, path, start, maxw):
    from PIL import ImageFont
    size = start
    while size > 24:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return ImageFont.truetype(path, 24)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def overlay_png(path, W, H, label, title):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if W > H:  # landscape: right column, under "by Francois". The intro
        # card is the ONE place the episode number appears (owner rule,
        # Nov 26, 2026) — label + title here, nowhere else in the episode.
        x0, maxw = 745, 488
        f_label = ImageFont.truetype(FR, 25)
        dr.rectangle([x0, 524, x0 + 120, 528], fill=ORANGE + (255,))
        dr.text((x0, 540), label, font=f_label, fill=GREY + (255,))
        f_title = fit(dr, title, FB, 46, maxw)
        y = 578
        for ln in wrap(dr, title, f_title, maxw)[:2]:
            dr.text((x0, y), ln, font=f_title, fill=WHITE + (255,))
            y += f_title.size + 10
    else:  # portrait: centred title under "by Francois" (no room for the
        # episode label here without crowding the credit, so title only).
        # SOCIAL SAFE ZONE (Nov 27, 2026): the title must end by y=920 —
        # the bottom ~350 px of the 720x1280 frame sit under the Reels /
        # TikTok / Shorts UI. At y=864 the title's glyph bottom lands at
        # ~905 (<=912 even with descenders), just under the credit, which
        # the portrait sting now ends at ~850 (build_sting_portrait.py).
        cx = W // 2
        f_title = fit(dr, title, FB, 36, 620)
        y = 864
        for ln in wrap(dr, title, f_title, 620)[:2]:
            tw = dr.textlength(ln, font=f_title)
            dr.text((cx - tw / 2, y), ln, font=f_title, fill=WHITE + (255,))
            y += f_title.size + 6
    im.save(path)


def make_card(ep_dir, orient, label, title):
    W, H = (1280, 720) if orient == "landscape" else (720, 1280)
    png = os.path.join(ep_dir, f".intro-overlay-{orient}.png")
    overlay_png(png, W, H, label, title)
    out = os.path.join(ep_dir, "intro-card.mp4" if orient == "landscape"
                       else "intro-card-portrait.mp4")
    run(["ffmpeg", "-y", "-v", "error",
         "-i", STING[orient],
         "-loop", "1", "-framerate", "30", "-i", png,
         "-i", DUB,
         "-filter_complex",
         # the sting fades to black over its last ~0.5 s; trim before the
         # fade and freeze the settled bright frame for the hold
         "[0:v]trim=0:5.4,setpts=PTS-STARTPTS,"
         "tpad=stop_mode=clone:stop_duration=5,fps=30,format=yuv420p[base];"
         "[1:v]format=rgba,fade=t=in:st=3.2:d=0.8[ov];"
         "[base][ov]overlay=0:0[v]",
         "-map", "[v]", "-map", "2:a",
         "-af", "afade=t=out:st=9.2:d=0.8",
         "-t", "10",
         "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
         "-video_track_timescale", "15360",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", out])
    os.remove(png)
    return out


def titles_for(ep_dir):
    for name in ("build_umbrella.py", "build.py"):
        p = os.path.join(ep_dir, name)
        if not os.path.exists(p):
            continue
        src = open(p).read()
        t = re.search(r'EP_TITLE\s*=\s*"([^"]+)"', src)
        l = re.search(r'EP_LABEL\s*=\s*"([^"]+)"', src)
        if t:
            return (l.group(1) if l else "", t.group(1))
    return None


def main():
    only = sys.argv[1:]
    done, missing = [], []
    for slug in sorted(os.listdir(EPS)):
        ep_dir = os.path.join(EPS, slug)
        if not os.path.isdir(ep_dir) or (only and slug not in only):
            continue
        tt = titles_for(ep_dir)
        if not tt:
            missing.append(slug)
            continue
        label, title = tt
        for orient in ("landscape", "portrait"):
            make_card(ep_dir, orient, label, title)
        done.append(f"{slug}: {label} - {title}")
        print("card done", slug)
    for d in done:
        print(" ", d)
    if missing:
        print("NO TITLES FOUND:", missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
