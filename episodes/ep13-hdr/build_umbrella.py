#!/usr/bin/env python3
"""Rebuild Episode 13 — What is HDR? from the assets here.

Outputs (out/):
  ep13-hdr-episode-landscape.mp4 / -with-intro.mp4 / -with-intro-outro.mp4
  ep13-hdr-episode-portrait-native.mp4 / -with-intro.mp4 / -with-intro-outro.mp4

Method: per beat, loop the beat's clip to the narration length (narration
slowed atempo 0.92, clip audio replaced, everything stereo 48 kHz). Each
beat opens with a programmatic topic-header overlay (~2.9 s, inside the
beat's duration). Portrait (owner correction, Nov 25, 2026): no persistent
panel — the beat's portrait-native visual (clips/portrait/) fills the
720x1280 frame, header overlaid at the start, burned-in captions timed by
word share from panels.py (panels.py now serves captions only).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402  (draws the portrait frames on import)

OUT = os.path.join(HERE, "out")
SEG = os.path.join(OUT, "seg")
PSEG = os.path.join(OUT, "pseg")
for d in (OUT, SEG, PSEG):
    os.makedirs(d, exist_ok=True)
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
ATEMPO = 0.92


def _loudnorm_stats(path):
    """Integrated loudness / true peak of a file, via loudnorm analysis."""
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])


COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"
# Gentle delivery compression ahead of loudnorm (owner note, Nov 27,
# 2026): integrated loudness was already matched at -16 LUFS, yet the
# level still wandered between beats -- the takes' delivery dynamics
# differ. A soft 2:1 squeeze above -18 dB evens them out; loudnorm
# after it sets the final level (no makeup gain here). The compressor
# is part of the measured chain too: we measure what we apply.


def loudnorm_fc(audio):
    """Loudness-normalizing filter fragment for one narration file
    (owner note, Nov 26, 2026: voices went up and down in loudness
    between beats). Target: -16 LUFS integrated, true peak <= -1.5 dBTP,
    so every beat of every episode sits at the same level. Three steps:
    (1) measure the narration (atempo applied) and run loudnorm with the
    measured values -- single-pass loudnorm undershoots ~1.5 LU here
    because the narration needs ~+10 LU of gain and its peaks hit the
    true-peak ceiling; (2) loudnorm's dynamic mode still lands ~1 LU
    low, so render that stage to a scratch AAC with the segment encode
    settings, measure the residual in the delivered domain (delivered
    true peaks sit ~3 dB under the ceiling, leaving room) and trim it
    with a fixed gain; (3) fall back to plainer forms if any probe
    cannot be parsed."""
    base = COMP + ",loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
    try:
        probe = subprocess.run(
            ["ffmpeg", "-i", audio, "-af",
             f"atempo={ATEMPO},{COMP},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
             "-f", "null", "-"], capture_output=True, text=True)
        err = probe.stderr
        i = err.rfind('"input_i"')
        m = json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])
        ln = ("loudnorm=I=-16:TP=-1.5:LRA=11"
              f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
              f":measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}"
              f":offset={m['target_offset']}:linear=true")
        frag = COMP + "," + ln + ",aresample=48000"
        tmp = os.path.join(HERE, f".lnprobe-{os.getpid()}.m4a")
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", audio, "-af",
                 f"atempo={ATEMPO},{COMP},{ln},aresample=48000",
                 "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                 tmp], check=True, capture_output=True)
            o = _loudnorm_stats(tmp)
            resid = -16.0 - float(o["input_i"])
            cap = -1.6 - float(o["input_tp"])
            corr = max(0.0, min(resid, cap))
            if corr >= 0.15:
                frag += f",volume={corr:+.2f}dB"
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        return frag
    except Exception:
        return base

BEAT_CLIP = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6}  # beat -> clips/beatN.mp4
NBEATS = 6


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


XFADE = 0.8  # seconds of crossfade covering every loop join


def loop_fc(clip, target, slowed=1.0, out="v"):
    """filter_complex fragment producing [out]: input 0 (the clip) extended
    to at least `target` seconds with a crossfade at every loop join
    instead of a hard cut (owner note, Nov 26, 2026: a loop restart reads
    as a cut, especially when the segment ends soon after it). `slowed`
    pre-slows the clip (setpts factor) before looping."""
    L = dur(clip) * slowed
    pre = f"setpts={slowed}*PTS," if slowed != 1.0 else ""
    if target <= L + 0.05:
        return f"[0:v]{pre}fps=30[{out}]"
    n = 2
    while n * L - (n - 1) * XFADE < target:
        n += 1
    parts = [f"[0:v]{pre}fps=30,split={n}"
             + "".join(f"[s{i}]" for i in range(n))]
    cur, curlen = "[s0]", L
    for i in range(1, n):
        lbl = f"[x{i}]"
        parts.append(f"{cur}[s{i}]xfade=transition=fade:"
                     f"duration={XFADE}:offset={curlen - XFADE:.3f}{lbl}")
        cur, curlen = lbl, curlen + L - XFADE
    parts.append(f"{cur}setpts=PTS-STARTPTS[{out}]")
    return ";".join(parts)


# ---------- topic headers (owner visual standard, Nov 25, 2026) ----------
# Each beat opens with its topic as on-screen text for ~2.9 s (faded in/out),
# inside the beat's existing duration — narration/subtitle timings unchanged.
# Rendered programmatically here, so headers re-render per language.
from PIL import Image as _Image, ImageDraw as _ImageDraw, ImageFont as _ImageFont  # noqa: E402

HEADERS = panels.TITLES  # single title source — panels.py owns the list
HDR_DIR = os.path.join(HERE, "headers")
os.makedirs(HDR_DIR, exist_ok=True)
_FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))


def make_header(W, H, text, out):
    im = _Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = _ImageDraw.Draw(im)
    fs = 40 if W > H else 34
    f = _ImageFont.truetype(_FB, fs)
    tw = dr.textlength(text, font=f)
    bw = min(tw + 110, W - 70)
    bh = 104 if W > H else 100
    x0 = (W - bw) / 2
    y0 = 26 if W > H else 64
    dr.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 16, fill=(10, 10, 14, 195))
    dr.text(((W - tw) / 2, y0 + 16), text, font=f, fill=(245, 245, 245, 255))
    dr.rectangle([W / 2 - 46, y0 + bh - 22, W / 2 + 46, y0 + bh - 17],
                 fill=(255, 128, 0, 255))
    im.save(out)


for i, htxt in enumerate(HEADERS, 1):
    make_header(1280, 720, htxt, os.path.join(HDR_DIR, f"header-landscape-beat{i}.png"))
    make_header(720, 1280, htxt, os.path.join(HDR_DIR, f"header-portrait-beat{i}.png"))
# Timed mid-beat sub-section titles (panels.TIMED_TITLES): same header
# style, rendered alongside the beat headers.
for _beat, _text, _anchor, _earliest in panels.TIMED_TITLES:
    _slug = panels.title_slug(_text)
    make_header(1280, 720, _text, os.path.join(HDR_DIR, f"header-landscape-beat{_beat}-{_slug}.png"))
    make_header(720, 1280, _text, os.path.join(HDR_DIR, f"header-portrait-beat{_beat}-{_slug}.png"))
print("headers done")

# Beat-start header durations: 2.9 s everywhere except beat 3, whose
# restored "Transfer: PQ/HLG" section title runs 3.6 s so the timed "PQ"
# title can follow it (see panels.TIMED_TITLES).
HDR_DUR = {3: 3.6}

seg_durs = {}
for beat in range(1, NBEATS + 1):
    clip = os.path.join(HERE, "clips", f"beat{BEAT_CLIP[beat]}.mp4")
    audio = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO
    seg_durs[beat] = d
    pngs, tfc, vlabel = panels.title_fc("[lv]", beat, d, HDR_DIR,
                                        "landscape",
                                        hdr_dur=HDR_DUR.get(beat, 2.9))
    args = ["ffmpeg", "-y", "-i", clip, "-i", audio]
    for png in pngs:
        args += ["-loop", "1", "-framerate", "30", "-i", png]
    args += ["-filter_complex", loop_fc(clip, d, out="lv")
             + f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a];" + tfc,
             "-map", vlabel, "-map", "[a]", "-t", f"{d:.3f}",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
             os.path.join(SEG, f"seg{beat}.mp4")]
    run(args)
    panels.write_ass(beat - 1, d)
print("landscape segments done")

with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{SEG}/seg{beat}.mp4'\n")
land = os.path.join(OUT, "ep13-hdr-episode-landscape.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "concat.txt"), "-c", "copy", land])
print("landscape done", dur(land))

# Portrait (owner correction, Nov 25, 2026): NO persistent panel. The
# beat's own portrait-native visual fills the 720x1280 frame; the topic
# header overlays the first ~2.9 s; burned-in captions (.ass) unchanged.
for beat in range(1, NBEATS + 1):
    pclip = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    # Caption font (Inter SemiBold) is bundled in build-tools/fonts/ so
    # libass renders identical captions on the VM and the Mac — point
    # the subtitles filter at it explicitly (Nov 27, 2026 caption rollout).
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    pngs, tfc, vlabel = panels.title_fc("[lv]", beat, seg_durs[beat],
                                        HDR_DIR, "portrait",
                                        hdr_dur=HDR_DUR.get(beat, 2.9))
    args = ["ffmpeg", "-y", "-i", pclip,
            "-i", os.path.join(SEG, f"seg{beat}.mp4")]
    for png in pngs:
        args += ["-loop", "1", "-framerate", "30", "-i", png]
    args += ["-filter_complex",
             loop_fc(pclip, seg_durs[beat], out="lv")
             + ";" + tfc + f";{vlabel}subtitles='{ass}':fontsdir='{fontsdir}'[v]",
             "-map", "[v]", "-map", "1:a", "-t", f"{seg_durs[beat]:.3f}",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
             os.path.join(PSEG, f"pseg{beat}.mp4")]
    run(args)
print("portrait segments done")

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port = os.path.join(OUT, "ep13-hdr-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))


# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026)
EP_TITLE = "What is HDR?"
EP_SUB = "High Dynamic Range"
COVER = os.path.join(HERE, "..", "..", "cover-page-image.png")
FB_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR_T = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf" if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))


def _fit(draw, text, size, maxw):
    while size > 30:
        f = ImageFont.truetype(FB_T, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(FB_T, size)


def _title_base(W, H):
    cov = Image.open(COVER).convert("RGB")
    sc = max(W / cov.width, H / cov.height)
    cov = cov.resize((round(cov.width * sc), round(cov.height * sc)))
    x = (cov.width - W) // 2
    y = (cov.height - H) // 2
    cov = cov.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(7))
    cov = ImageEnhance.Brightness(cov).enhance(0.38)
    return cov


def _title_frame(W, H, k, n):
    im = _title_base(W, H)
    dr = ImageDraw.Draw(im)
    cx = W // 2
    f_series = ImageFont.truetype(FB_T, 25 if W > 800 else 19)
    f_ep = ImageFont.truetype(FR_T, 23 if W > 800 else 18)
    series = "CHAOS"
    tw = dr.textlength(series, font=f_series)
    dr.text((cx - tw / 2, H * 0.36), series, font=f_series, fill=(255, 128, 0))
    tw = dr.textlength(EP_LABEL, font=f_ep)
    dr.text((cx - tw / 2, H * 0.36 + 60), EP_LABEL, font=f_ep, fill=(190, 190, 200))
    maxw = W - 110
    words = EP_TITLE.split()
    lines, cur = [], ""
    f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
    if dr.textlength(EP_TITLE, font=f_title) > maxw:
        for w_ in words:
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=f_title) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
    else:
        lines = [EP_TITLE]
    y = H * 0.36 + 116
    for ln in lines:
        tw = dr.textlength(ln, font=f_title)
        dr.text((cx - tw / 2, y), ln, font=f_title, fill=(245, 245, 245))
        y += f_title.size + 12
    dr.rectangle([cx - 60, y + 8, cx + 60, y + 12], fill=(255, 128, 0))
    f_sub = ImageFont.truetype(FR_T, 30 if W > 800 else 24)
    tw = dr.textlength(EP_SUB, font=f_sub)
    dr.text((cx - tw / 2, y + 26), EP_SUB, font=f_sub, fill=(210, 210, 215))
    fade = min(1.0, k / 15, (n - 1 - k) / 15)
    return ImageEnhance.Brightness(im).enhance(max(0.0, fade))


def make_title(W, H, out):
    n = 120
    fd = os.path.join(HERE, "title_frames_" + ("landscape" if W > H else "portrait"))
    os.makedirs(fd, exist_ok=True)
    for k in range(n):
        _title_frame(W, H, k, n).save(os.path.join(fd, f"{k:03d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i",
         os.path.join(fd, "%03d.png"),
         "-ss", "6", "-i", os.path.abspath(os.path.join(HERE, "..", "..", "episode", "dub-intro-melodica.wav")), "-t", "4",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "-af", "afade=t=out:st=3.2:d=0.8", "-shortest", out])
    print("title done", out, f"{dur(out):.2f}s")


# retired (merged intro card): make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
# retired (merged intro card): make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))


def with_sting(src, sting, dst):
    sting48 = sting.replace(".mp4", "-48k.mp4")
    if not os.path.exists(sting48):
        run(["ffmpeg", "-y", "-i", sting, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", sting48])
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro done", dst, dur(dst))


def with_sting_outro(src, sting, outro, dst):
    sting48 = sting.replace(".mp4", "-48k.mp4")
    outro48 = outro.replace(".mp4", "-48k.mp4")
    for p in (sting48, outro48):
        if not os.path.exists(p):
            srcp = p.replace("-48k.mp4", ".mp4")
            run(["ffmpeg", "-y", "-i", srcp, "-c:v", "copy", "-c:a", "aac",
                 "-b:a", "160k", "-ar", "48000", p])
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro-outro done", dst, dur(dst))



print("UMBRELLA PLAINS DONE")
