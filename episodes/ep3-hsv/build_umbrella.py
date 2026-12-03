#!/usr/bin/env python3
"""Rebuild Episode 3 — What is a Color Model? HSV from the assets here.

Outputs (out/):
  ep3-hsv-episode-landscape.mp4 / -with-intro.mp4 / -with-intro-outro.mp4
  ep3-hsv-episode-portrait-native.mp4 / -with-intro.mp4 / -with-intro-outro.mp4

Method (same as Episodes 1-2): per beat, loop the beat's clip to the
narration length (narration slowed atempo 0.92, clip audio replaced,
everything stereo 48 kHz). Portrait (v2 pattern, owner feedback Nov 25,
2026 — no persistent panel): each landscape segment fills the 720x1280
frame via blurred-pad (blurred darkened enlargement behind, sharp visual
full-width at centre), with burned-in captions from panels.py timed by word
share. Clips are animated diagrams from make_clips.py rendered at the
exact segment durations, so the loop plays each exactly once. Topic
headers are overlay PNGs added here (Nov 28, 2026 — they used to be
baked into the clips): landscape brief, portrait PERSISTENT.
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


# ---------- topic headers (overlay system, Nov 28, 2026) ----------
# Ep3 was the series outlier: its titles were BAKED INTO the landscape
# clips by make_clips.py (black band, orange left text, ~3.2 s), so in
# portrait they shrank mid-frame and looked nothing like Ep2's. The
# baked headers are retired in make_clips.py (header()/header_at()
# return None) and the titles now live here as overlay PNGs, like
# every other episode:
#   * LANDSCAPE: brief (~3.2 s), recreating the old baked band's look
#     (black band across the top, orange left-aligned text).
#   * PORTRAIT: Ep2-style top banner (dark banner, white centred text,
#     orange top rule, top of the 720x1280 frame) and PERSISTENT —
#     it stays for the whole subsection (owner, Nov 28, 2026).
# Title list is panels.TITLES (the aligned source). Beat 4's "What is
# Lightness?" sub-section starts mid-beat at word share 28/77 (the
# timing make_clips.py used); in landscape it shows briefly there,
# in portrait it REPLACES "Value vs Lightness" and persists to the
# beat's end.
from PIL import Image as _Image, ImageDraw as _ImageDraw, ImageFont as _ImageFont  # noqa: E402

HEADERS = panels.TITLES
LIGHTNESS_TITLE = "What is Lightness?"
LIGHTNESS_FRAC = 28.0 / 77.0
HDR_DIR = os.path.join(HERE, "headers")
os.makedirs(HDR_DIR, exist_ok=True)
_FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def _fit_hdr(dr, text, size, maxw):
    while size > 24:
        f = _ImageFont.truetype(_FB, size)
        if dr.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return _ImageFont.truetype(_FB, size)


def make_header_land(text, out):
    """Landscape overlay recreating the retired baked band."""
    im = _Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    dr = _ImageDraw.Draw(im)
    dr.rectangle([0, 24, 1280, 116], fill=(0, 0, 0, 200))
    f = _fit_hdr(dr, text, 44, 1280 - 72)
    dr.text((36, 44), text, font=f, fill=(255, 255, 255, 255))
    im.save(out)


def make_header_port(text, out):
    """Portrait overlay: Ep2-style top banner (see ep2 overlays.py
    render_port_header): dark banner at y 96-176, orange top rule,
    white centred text."""
    im = _Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
    dr = _ImageDraw.Draw(im)
    f = _fit_hdr(dr, text, 40, 620)
    dr.rectangle([24, 96, 696, 176], fill=(10, 10, 14, 215))
    dr.rectangle([24, 96, 696, 101], fill=(255, 128, 0, 255))
    tw = dr.textlength(text, font=f)
    dr.text(((720 - tw) / 2, 118), text, font=f, fill=(245, 245, 245, 255))
    im.save(out)


for _i, _htxt in enumerate(HEADERS, 1):
    make_header_land(_htxt, os.path.join(HDR_DIR, f"header-landscape-beat{_i}.png"))
    make_header_port(_htxt, os.path.join(HDR_DIR, f"header-portrait-beat{_i}.png"))
make_header_land(LIGHTNESS_TITLE, os.path.join(HDR_DIR, "header-landscape-beat4-lightness.png"))
make_header_port(LIGHTNESS_TITLE, os.path.join(HDR_DIR, "header-portrait-beat4-lightness.png"))
print("headers done")


# Beat-join tail room (audit Nov 28, 2026, build-tools/beat-join-audit.md):
# segment duration was exactly the fitted narration length, so a beat whose
# raw take ends flush gets its last word's decay clipped at the join. These
# beats carry extra tail silence (pad = 0.70 - measured tail) so the join
# after them has ~0.6-0.8 s of air. Narration audio itself is untouched;
# the audio chain pads with apad and the visual fills via loop_fc.
TAIL_PAD = {1: 0.476, 3: 0.440}

seg_durs = {}
for beat in range(1, NBEATS + 1):
    clip = os.path.join(HERE, "clips", f"beat{BEAT_CLIP[beat]}.mp4")
    audio = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO + TAIL_PAD.get(beat, 0.0)
    seg_durs[beat] = d
    _hdr = os.path.join(HDR_DIR, f"header-landscape-beat{beat}.png")
    _inputs = ["ffmpeg", "-y", "-i", clip, "-i", audio,
               "-loop", "1", "-framerate", "30", "-i", _hdr]
    _hfc = ("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
            "fade=t=out:st=2.6:d=0.6:alpha=1[hdr];[lv][hdr]overlay=0:0[v]")
    if beat == 4:
        _ls = d * LIGHTNESS_FRAC
        _inputs += ["-loop", "1", "-framerate", "30", "-i",
                    os.path.join(HDR_DIR, "header-landscape-beat4-lightness.png")]
        _hfc = ("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
                "fade=t=out:st=2.6:d=0.6:alpha=1[hdr];[lv][hdr]overlay=0:0[vv];"
                f"[3:v]format=rgba,fade=t=in:st={_ls:.2f}:d=0.3:alpha=1,"
                f"fade=t=out:st={_ls + 3.3:.2f}:d=0.3:alpha=1[lh];"
                f"[vv][lh]overlay=0:0:enable='between(t,{_ls:.2f},{_ls + 3.6:.2f})'[v]")
    run(_inputs +
        ["-filter_complex", loop_fc(clip, d, out="lv") + f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)},apad[a];" + _hfc,
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    panels.write_ass(beat - 1, d)
print("landscape segments done")

with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{SEG}/seg{beat}.mp4'\n")
land = os.path.join(OUT, "ep3-hsv-episode-landscape.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "concat.txt"), "-c", "copy", land])
print("landscape done", dur(land))

for beat in range(1, NBEATS + 1):
    # Portrait: blurred-pad full frame + PERSISTENT subsection banner
    # at the top of the frame (Ep2-style, Nov 28, 2026). The banner
    # fades in and stays for the whole beat; on beat 4 it is replaced
    # mid-beat by "What is Lightness?" at its word-share start, which
    # then persists to the beat's end. No baked title remains in the
    # clip, so nothing is duplicated.
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    _d = seg_durs[beat]
    _phdr = os.path.join(HDR_DIR, f"header-portrait-beat{beat}.png")
    _pinputs = ["ffmpeg", "-y", "-i", os.path.join(SEG, f"seg{beat}.mp4"),
                "-loop", "1", "-framerate", "30", "-i", _phdr]
    _pfc = (f"[0:v]split[a][b];"
            f"[a]scale=720:1280:force_original_aspect_ratio=increase,"
            f"crop=720:1280,gblur=sigma=28,eq=brightness=-0.18[bg];"
            f"[b]scale=720:405[fg];[bg][fg]overlay=0:(1280-405)/2[v1];")
    if beat == 4:
        _ls = _d * LIGHTNESS_FRAC
        _pinputs += ["-loop", "1", "-framerate", "30", "-i",
                     os.path.join(HDR_DIR, "header-portrait-beat4-lightness.png")]
        _pfc += (f"[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[hdr];"
                 f"[v1][hdr]overlay=0:0:enable='between(t,0,{_ls:.2f})'[v2];"
                 f"[2:v]format=rgba,fade=t=in:st={_ls:.2f}:d=0.3:alpha=1[lh];"
                 f"[v2][lh]overlay=0:0:enable='between(t,{_ls:.2f},{_d:.2f})'[v3];"
                 f"[v3]subtitles='{ass}':fontsdir='{fontsdir}'[v]")
    else:
        _pfc += (f"[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[hdr];"
                 f"[v1][hdr]overlay=0:0[v2];"
                 f"[v2]subtitles='{ass}':fontsdir='{fontsdir}'[v]")
    run(_pinputs +
        ["-filter_complex", _pfc,
         "-map", "[v]", "-map", "0:a", "-t", f"{_d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
print("portrait segments done")

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port = os.path.join(OUT, "ep3-hsv-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))


# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026)
EP_TITLE = "What is a Color Model? HSV"
COVER = os.path.join(HERE, "..", "..", "cover-page-image.png")
FB_T = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR_T = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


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


print("UMBRELLA PLAIN CUTS DONE")
