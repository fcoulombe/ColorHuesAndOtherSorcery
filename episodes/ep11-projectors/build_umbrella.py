#!/usr/bin/env python3
"""Rebuild Episode 11 — Projectors Technology

Outputs (out/):
  ep11-projectors-episode-landscape.mp4 / -with-intro.mp4 / -with-intro-outro.mp4
  ep11-projectors-episode-portrait-native.mp4 / -with-intro.mp4 / -with-intro-outro.mp4

Method: per beat, loop the beat's clip to the narration length (narration
slowed atempo 0.92, clip audio replaced, everything stereo 48 kHz). Each
beat opens with a programmatic topic-header overlay (~2.9 s, inside the
beat's duration). Portrait (owner correction, Nov 25, 2026): no persistent
panel — the beat's portrait-native visual (clips/portrait/) fills the
720x1280 frame, header overlaid at the start, burned-in captions timed by
word share from panels.py (panels.py now serves captions only).
"""
import json
import math
import os
import re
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

# ---------- room-tone bed under the TAIL_PAD tail (Dec 1, 2026) ----------
# Ported from ep13-sdr, where the owner flagged the beat 3->4 join as
# "the sound cuts" three times despite a measured 0.89 s of air: the gap
# was never the problem -- its CONTENT was. Every pause inside a beat
# sits on the take's noise floor (fitted: ~-54 dBFS RMS, literally 0%
# zero samples), but apad pads the tail with EXACT DIGITAL ZERO, so at
# every join the floor falls off a cliff to nothing and the next beat
# slams back in. Fix: keep every duration and TAIL_PAD value identical,
# but mix a room-tone bed (pink noise, low-passed, gained to the beat's
# own fitted floor level) under the segment: silent until 0.25 s before
# the fitted take ends, fading in under the decaying tail, then
# continuing at floor level through the whole pad. The join then reads
# as a long natural pause on the same floor.
# Probe adaptation vs ep13: ep13's takes open with pure floor, so it
# probes the head; THESE takes fade in over ~20 ms of digital zero and
# most carry an audible breath (~-45 dB) before the first word, which
# inflates a head probe by up to ~30 dB (ep17 beats 1/5, ep9 beat 7,
# ep11 beats 3/6, ep14 beat 6). The floor here is therefore probed at
# the centres of the take's first substantial pauses (per-frame
# RMS scan of the fitted chain, median of up to three), falling back
# to ep13's head probe, then to the series-typical -54 dBFS. Same
# gain rule: bed = the beat's own floor.

def _probe_rms_db(args):
    """Overall RMS level (dBFS) of an ffmpeg input+filter via astats."""
    out = subprocess.run(["ffmpeg", "-v", "info"] + args + ["-f", "null", "-"],
                         capture_output=True, text=True)
    vals = re.findall(r"RMS level dB:\s*(-?[0-9.]+)", out.stderr)
    return float(vals[-1]) if vals else None


_BED_SRC_DB = None  # RMS of the raw bed source, probed once per build


def _pause_floor_db(audio, frag):
    """Fitted floor (dBFS) from the centres of the take's first pauses,
    via a per-frame RMS scan of the fitted chain (astats metadata,
    reset per frame): a pause is a run of ~0.1 s frames under
    -44 dBFS RMS (bridging a single louder frame), >=0.3 s long,
    starting >=0.5 s in; the floor is the median of up to three
    pause centres. Peak-based silencedetect fragments these takes'
    breathy pauses -- on ep17 beat 1 it finds none at all, and the
    head-probe fallback there reads ~7 dB hot. None when the take
    has no such pause."""
    try:
        out = subprocess.run(
            ["ffmpeg", "-i", audio, "-af",
             f"atempo={ATEMPO},{frag},aresample=48000,"
             "astats=metadata=1:reset=1,"
             "ametadata=mode=print:key=lavfi.astats.Overall.RMS_level",
             "-f", "null", "-"], capture_output=True, text=True)
        ts, rms, cur = [], [], None
        for line in out.stderr.splitlines():
            m = re.search(r"pts_time:([0-9.]+)", line)
            if m:
                cur = float(m.group(1))
            m = re.search(r"RMS_level=(-?[0-9.]+|-inf)", line)
            if m and cur is not None:
                ts.append(cur)
                rms.append(float(m.group(1)) if m.group(1) != "-inf"
                           else -120.0)
                cur = None
        runs, k = [], 0
        while k < len(rms):
            if rms[k] < -44.0:
                s = last = k
                gap = 0
                k += 1
                while k < len(rms):
                    if rms[k] < -44.0:
                        last, gap = k, 0
                    else:
                        gap += 1
                        if gap > 1:
                            break
                    k += 1
                runs.append((s, last))
            else:
                k += 1
        vals = []
        for s, e in runs:
            if ts[s] >= 0.5 and ts[e] - ts[s] >= 0.30:
                mid = (s + e) // 2
                seg = rms[max(s, mid - 1):min(e, mid + 1) + 1]
                v = 10.0 * math.log10(
                    sum(10.0 ** (r / 10.0) for r in seg) / len(seg))
                if v >= -85.0:
                    vals.append(v)
                if len(vals) >= 3:
                    break
        if not vals:
            return None
        vals.sort()
        return vals[len(vals) // 2]
    except Exception:
        return None

def _bed_gain_db(audio, frag):
    """Volume (dB) bringing the bed source to this beat's fitted floor
    (probed through the beat's own fitted chain; see the header note
    for the probe order). Falls back to the series-typical floor
    (-54 dBFS) if the probes fail."""
    global _BED_SRC_DB
    try:
        if _BED_SRC_DB is None:
            _BED_SRC_DB = _probe_rms_db(
                ["-f", "lavfi", "-i",
                 "anoisesrc=color=pink:duration=2:sample_rate=48000:amplitude=0.5",
                 "-af", "lowpass=f=9000,astats"])
        floor = _pause_floor_db(audio, frag)
        if floor is None or floor < -85.0:
            floor = _probe_rms_db(
                ["-i", audio, "-af",
                 f"atempo={ATEMPO},{frag},atrim=0:0.10,astats"])
        if _BED_SRC_DB is None or floor is None:
            return -33.25  # -54.0 floor vs the source's ~-20.75
        floor = max(-70.0, min(-45.0, floor))
        return floor - _BED_SRC_DB
    except Exception:
        return -33.25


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

HEADERS = ["How a projector makes colour", "DLP", "3LCD", "LCoS",
           "Light sources", "White vs colour brightness"]
HDR_DIR = os.path.join(HERE, "headers")
os.makedirs(HDR_DIR, exist_ok=True)
_FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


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
print("headers done")

# ---------- timed mid-beat sub-section titles (Nov 27, 2026) ----------
# Beat 5 is a light-source survey: LED, Laser-phosphor and RGB laser
# each start mid-beat and previously had no title at their start (only
# persistent chart row labels — subsection-title audit: UNTITLED).
# Each now gets a header-style title at its narration start, timed by
# word share of the spoken narration (the series' caption-timing
# basis): (beat, title, slug, words before its first sentence,
# total words in the beat). Titles are the manuscript sub-section
# names (source.md ### headings; "RGB laser" trims "### RGB laser /
# pure laser", the same minor-trim precedent as DLP/LCoS).
MID_TITLES = [
    (5, "LED", "led", 28, 90),
    (5, "Laser-phosphor", "laser-phosphor", 45, 90),
    (5, "RGB laser", "rgb-laser", 65, 90),
]
TITLE_DUR = 3.6  # seconds on screen (Ep1 timed-header standard)


def mid_png(beat, slug, orient):
    return os.path.join(HDR_DIR, f"header-{orient}-beat{beat}-{slug}.png")


for _bt, _ti, _slug, _b, _t in MID_TITLES:
    make_header(1280, 720, _ti, mid_png(_bt, _slug, "landscape"))
    make_header(720, 1280, _ti, mid_png(_bt, _slug, "portrait"))


def mid_starts(beat, d):
    """[(start_seconds, slug)] for this beat's mid-beat titles."""
    return [(d * b / t, slug)
            for (bt, _ti, slug, b, t) in MID_TITLES if bt == beat]


def hdr_filters(specs, in_label, final="[v]", persistent_ends=None):
    """Overlay chain for the timed headers. specs: [(input_index,
    fade_in_start, fade_out_start)]. The beat-start header keeps its
    historic timing (in at 0, out at 2.6); mid-beat titles fade in at
    their sub-section's start and out TITLE_DUR later. Everything else
    on the page is untouched (visual standard #12).
    PERSISTENT PORTRAIT MODE (owner, Nov 28, 2026): when
    persistent_ends is given (one end time per spec, portrait only),
    each title fades IN at its start and does NOT fade out — it stays
    until its end (the next title's start, or the segment end), when
    the next title replaces it. Landscape never passes this."""
    parts, prev = [], in_label
    for k, (inp, st, fo) in enumerate(specs):
        out = final if k == len(specs) - 1 else f"[hv{k}]"
        if persistent_ends is not None:
            en = persistent_ends[k]
            parts.append(f"[{inp}:v]format=rgba,fade=t=in:st={st:.2f}:d=0.3:alpha=1[th{k}]")
            parts.append(f"{prev}[th{k}]overlay=0:0:enable='between(t,{st:.2f},{en:.2f})'{out}")
        else:
            parts.append(f"[{inp}:v]format=rgba,fade=t=in:st={st:.2f}:d=0.3:alpha=1,"
                         f"fade=t=out:st={fo:.2f}:d=0.3:alpha=1[th{k}]")
            parts.append(f"{prev}[th{k}]overlay=0:0{out}")
        prev = out
    return ";".join(parts)


# Verification aid: EP_ONLY_BEATS=5 python3 build_umbrella.py rebuilds
# only those beats' segments and skips the concats. Unset (the Mac
# build) = full build, unchanged.
ONLY_BEATS = {int(x) for x in os.environ.get("EP_ONLY_BEATS", "").split(",") if x}

# Beat-join tail room (audit Nov 28, 2026, build-tools/beat-join-audit.md):
# segment duration was exactly the fitted narration length, so a beat whose
# raw take ends flush gets its last word's decay clipped at the join. These
# beats carry extra tail silence (pad = 0.70 - measured tail) so the join
# after them has ~0.6-0.8 s of air. Narration audio itself is untouched;
# the audio chain pads with apad and the visual fills via loop_fc.
# Since Dec 1, 2026 the pad is bridged by the room-tone bed above
# (apad's exact digital zeros read as a cut -- see the bed header).
TAIL_PAD = {4: 0.700, 5: 0.456}

seg_durs = {}
for beat in range(1, NBEATS + 1):
    if ONLY_BEATS and beat not in ONLY_BEATS:
        continue
    clip = os.path.join(HERE, "clips", f"beat{BEAT_CLIP[beat]}.mp4")
    audio = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    hdr = os.path.join(HDR_DIR, f"header-landscape-beat{beat}.png")
    dfit = dur(audio) / ATEMPO
    d = dfit + TAIL_PAD.get(beat, 0.0)
    seg_durs[beat] = d
    inputs = ["-i", clip, "-i", audio,
              "-loop", "1", "-framerate", "30", "-i", hdr]
    specs = [(2, 0.0, 2.6)]
    for k, (st, slug) in enumerate(mid_starts(beat, dfit)):
        inputs += ["-loop", "1", "-framerate", "30", "-i",
                   mid_png(beat, slug, "landscape")]
        specs.append((3 + k, st, st + TITLE_DUR - 0.3))
    frag = loudnorm_fc(audio)
    bed_db = _bed_gain_db(audio, frag)
    bed_st = max(0.0, dfit - 0.25)
    bed_idx = 2 + len(specs)  # inputs so far: clip, audio, hdr + mid PNGs
    inputs += ["-f", "lavfi", "-i",
               f"anoisesrc=color=pink:duration={d:.3f}:sample_rate=48000:amplitude=0.5"]
    run(["ffmpeg", "-y"] + inputs + [
         "-filter_complex", loop_fc(clip, d, out="lv")
         + f";[1:a]atempo={ATEMPO},{frag},apad,atrim=0:{d:.3f},asetpts=PTS-STARTPTS[nar]"
         + f";[{bed_idx}:a]lowpass=f=9000,volume={bed_db:.2f}dB,atrim=0:{d:.3f},"
           f"afade=t=in:st={bed_st:.3f}:d=0.25,asetpts=PTS-STARTPTS[bed]"
         + ";[nar][bed]amix=inputs=2:duration=first:normalize=0[a];"
         + hdr_filters(specs, "[lv]"),
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    panels.write_ass(beat - 1, d)
print("landscape segments done")

if not ONLY_BEATS:
    with open(os.path.join(OUT, "concat.txt"), "w") as f:
        for beat in range(1, NBEATS + 1):
            f.write(f"file '{SEG}/seg{beat}.mp4'\n")
    land = os.path.join(OUT, "ep11-projectors-episode-landscape.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
         os.path.join(OUT, "concat.txt"), "-c", "copy", land])
    print("landscape done", dur(land))

# Portrait (owner correction, Nov 25, 2026): NO persistent panel. The
# beat's own portrait-native visual fills the 720x1280 frame; the topic
# header overlays the first ~2.9 s; burned-in captions (.ass) unchanged.
for beat in range(1, NBEATS + 1):
    if ONLY_BEATS and beat not in ONLY_BEATS:
        continue
    if beat not in seg_durs:
        seg_durs[beat] = dur(os.path.join(
            HERE, "audio-umbrella", f"beat{beat}.mp3")) / ATEMPO + TAIL_PAD.get(beat, 0.0)
    pclip = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    # Caption font (Inter SemiBold) is bundled in build-tools/fonts/ so
    # libass renders identical captions on the VM and the Mac — point
    # the subtitles filter at it explicitly (Nov 27, 2026 caption rollout).
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    hdr = os.path.join(HDR_DIR, f"header-portrait-beat{beat}.png")
    inputs = ["-i", pclip,
              "-i", os.path.join(SEG, f"seg{beat}.mp4"),
              "-loop", "1", "-framerate", "30", "-i", hdr]
    specs = [(2, 0.0, 2.6)]
    _mids = mid_starts(beat, seg_durs[beat])
    for k, (st, slug) in enumerate(_mids):
        inputs += ["-loop", "1", "-framerate", "30", "-i",
                   mid_png(beat, slug, "portrait")]
        specs.append((3 + k, st, st + TITLE_DUR - 0.3))
    # persistent portrait titles: each title's end is the next title's
    # start, or the segment end for the last one (Nov 28, 2026)
    _starts = [0.0] + [st for st, _slug in _mids]
    _ends = _starts[1:] + [seg_durs[beat]]
    run(["ffmpeg", "-y"] + inputs + [
         "-filter_complex",
         loop_fc(pclip, seg_durs[beat], out="lv")
         + ";" + hdr_filters(specs, "[lv]", final="[v1]", persistent_ends=_ends)
         + f";[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v]",
         "-map", "[v]", "-map", "1:a", "-t", f"{seg_durs[beat]:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
print("portrait segments done")

if not ONLY_BEATS:
    with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
        for beat in range(1, NBEATS + 1):
            f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
    port = os.path.join(OUT, "ep11-projectors-episode-portrait-native.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
         os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
    print("portrait done", dur(port))


# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026)
EP_TITLE = "Projectors Technology"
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

print('UMBRELLA BUILD DONE - plain cuts only')
