"""Rebuild the merged episode \u2014 What is Refraction: Dispersion and Critical Angle?

Created Dec 27, 2026 (REFRACTION MERGE PASS, owner ruling, Color chat):
Dispersion (former Ep34) is beat 1 and the Critical Angle (former
Ep35, slug total-internal-reflection) is beat 2, narration inherited
verbatim from both single-beat episodes. Outputs (out/):
dispersion-and-critical-angle-episode-landscape.mp4 / -portrait-native.mp4
(the with-intro / with-intro-outro cuts are join_umbrella.py's).

Method (mirror of intro/build.py + ep6 header pattern): per beat, loop
the beat's clip to the narration length (narration slowed atempo 0.92,
clip audio replaced, stereo 48 kHz). Each beat opens with a programmatic
topic header overlay (~2.9 s, inside the beat's duration). Portrait:
NO persistent panel \u2014 the landscape segment is composited full-frame
via blurred pad, header overlaid at the start, burned-in captions
(.ass, word share, from panels.py).
Title card + sting/outro joins use -48k stream-copy concat, as ep1/ep6.
"""
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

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
# Diagnosis (from sdr, where these beats originally lived and the
# owner flagged a join as "the sound cuts" three times despite a
# measured 0.89 s of air): the gap was never the problem -- its CONTENT
# was. Every pause inside a beat sits on the take's noise floor
# (fitted: ~-54 dBFS RMS, literally 0% zero samples), but apad pads the
# tail with EXACT DIGITAL ZERO, so at every join the floor falls off a
# cliff to nothing and the next beat slams back in. Fix: keep every
# duration and TAIL_PAD value identical, but mix a room-tone bed (pink
# noise, low-passed, gained to the beat's own fitted floor level) under
# the segment: silent until 0.25 s before the fitted take ends, fading
# in under the decaying tail, then continuing at floor level through
# the whole pad. The join then reads as a long natural pause on the
# same floor.
# Probe fix (Dec 2, 2026): this file was forked from sdr, whose
# takes open with pure floor, so it probed the floor from the take's
# HEAD. Ep18's beat 1 take (the old ep13 beat 5, re-recorded Dec 1
# with the framing sentence spliced at its head) opens with a fade-in
# from near-silence (head RMS -96.4 dBFS), which dragged the fitted
# bed down to -76..-77 dBFS against the take's own pause floor of
# ~-52..-60 dBFS; the built final's beat 1->2 join gap measured
# -63.1 dBFS -- not dead air, but ~20 dB quieter than designed. The
# floor is therefore probed at the centres of the take's first
# substantial pauses (per-frame RMS scan of the fitted chain, median
# of up to three), falling back to the head probe, then to the
# series-typical -54 dBFS -- the same method the Dec 1, 2026 port
# used for ep9/ep11/ep14/ep15/ep17. Same gain rule: bed = the beat's
# own floor.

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


NBEATS = 2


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


# ---------- topic headers ----------
from PIL import Image as _Image, ImageDraw as _ImageDraw, ImageFont as _ImageFont  # noqa: E402

HEADERS = ['Dispersion: One Glass, Many Indices',
           'Total Internal Reflection: The Bend That Gives Up']
HDR_DIR = os.path.join(HERE, "headers")
os.makedirs(HDR_DIR, exist_ok=True)
_FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def make_header(W, H, text, out):
    im = _Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = _ImageDraw.Draw(im)
    fs = 40 if W > H else 34
    f = _ImageFont.truetype(_FB, fs)
    tw = dr.textlength(text, font=f)
    # shrink-to-fit: portrait header ink must stay within x 72..648
    max_ink = W - 144 if W <= H else W - 200
    while tw > max_ink and fs > 18:
        fs -= 1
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

SEG_HDR_FILTER = ("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
                  "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")

# Beat-join tail room (audit Nov 28, 2026, build-tools/beat-join-audit.md):
# segment duration was exactly the fitted narration length, so a beat whose
# raw take ends flush gets its last word's decay clipped at the join. These
# beats carry extra tail room (pad = 0.70 - measured tail) so the join
# after them has ~0.6-0.8 s of air. Narration audio itself is untouched;
# the chain pads with apad, but since Dec 1, 2026 the pad is bridged by
# the room-tone bed above (apad's exact digital zeros read as a cut);
# the visual fills via loop_fc.
# Ep17 takes (recorded Dec 4, 2026) measured the same way — fitted
# trailing tails (ASR speech_end vs fitted take length) 0.61 s /
# 0.46 s / 0.26 s for beats 1–3, so the pads below bring every join
# to ~0.73 s of air. Beat 4 is last: no pad.
TAIL_PAD = {1: 0.40}

seg_durs = {}
for beat in range(1, NBEATS + 1):
    clip = os.path.join(HERE, "clips", f"beat{beat}.mp4")
    audio = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    hdr = os.path.join(HDR_DIR, f"header-landscape-beat{beat}.png")
    frag = loudnorm_fc(audio)
    fitdur = dur(audio) / ATEMPO
    d = fitdur + TAIL_PAD.get(beat, 0.0)
    seg_durs[beat] = d
    bed_db = _bed_gain_db(audio, frag)
    bed_st = max(0.0, fitdur - 0.25)
    run(["ffmpeg", "-y", "-i", clip, "-i", audio,
         "-loop", "1", "-framerate", "30", "-i", hdr,
         "-f", "lavfi", "-i",
         f"anoisesrc=color=pink:duration={d:.3f}:sample_rate=48000:amplitude=0.5",
         "-filter_complex", loop_fc(clip, d, out="lv")
         # NOTE (Dec 3, 2026): the second apad=whole_dur is load-bearing.
         # loudnorm's output PTS runs ahead of its sample count (up to
         # ~0.1 s on these takes), so apad+atrim alone — which pad/cut
         # by PTS — leaves the narration up to ~0.1 s SHORT of samples;
         # the missing samples land in the segment tail and the plain
         # assembly then pads the gap with digital silence at the join
         # (measured 69–104 ms exact-zero holes at the Ep9 joins before
         # this fix). apad=whole_dur pads by SAMPLE COUNT to exactly
         # the segment length; the added samples sit in the tail under
         # the room-tone bed, where they belong.
         + f";[1:a]atempo={ATEMPO},{frag},apad,atrim=0:{d:.3f},apad=whole_dur={d:.3f},asetpts=PTS-STARTPTS[nar]"
         + f";[3:a]lowpass=f=9000,volume={bed_db:.2f}dB,atrim=0:{d:.3f},"
           f"afade=t=in:st={bed_st:.3f}:d=0.25,asetpts=PTS-STARTPTS[bed]"
         + ";[nar][bed]amix=inputs=2:duration=first:normalize=0[a];"
         + SEG_HDR_FILTER.replace("[0:v]", "[lv]")
         # Both streams are trimmed to exactly d IN THE GRAPH and the
         # output -t is d+0.3 of pure mux headroom (Dec 3, 2026): with
         # -t == d, ffmpeg ends the encode on the video's last frame
         # and drops the AAC frames still queued in the audio encoder
         # — up to ~0.1 s of the segment's bed-carried tail, which the
         # plain assembly then backfills with digital silence at the
         # join (the measured 69–104 ms holes). Graph-trimmed streams
         # end the encode by EOF instead, and the audio tail flushes
         # in full (verified on beat 1: decoded audio 60.587 s with
         # content to the end, vs 60.501 s truncated before).
         + f";[v]trim=0:{d:.3f},setpts=PTS-STARTPTS[vv]",
         "-map", "[vv]", "-map", "[a]", "-t", f"{d + 0.3:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    # Captions time against the fitted SPEECH length, not the padded
    # segment: the TAIL_PAD tail is silence and must not stretch cues.
    panels.write_ass(beat - 1, d - TAIL_PAD.get(beat, 0.0))
print("landscape segments done")


def assemble_plain(parts, dst):
    """Assemble a plain cut from its segments by DECODE + concat
    filter — NOT stream-copy concat (owner audio fix, Dec 3, 2026,
    ported from ycbcr). Stream copy loses every segment's AAC
    priming/edit-list compensation mid-file: the priming samples
    then decode as dead air plus a smeared ramp at EVERY beat head
    in the plain. Decoding each segment on its own lets the demuxer
    honour its edit list — priming skipped, exactly as when the
    segment plays alone — and the concat filter lays the decoded
    streams end to end. Per-input aresample=48000:async=1 is the
    series' standard guard on decode -> re-encode passes; video
    re-encodes at crf 12, the visually-transparent setting
    join_umbrella's plain-normalise pass already uses."""
    args = ["ffmpeg", "-y", "-v", "error"]
    for p in parts:
        args += ["-i", p]
    fc = "".join(f"[{i}:v]fps=30,format=yuv420p,settb=AVTB[v{i}];"
                 f"[{i}:a]aresample=48000:async=1[a{i}];"
                 for i in range(len(parts)))
    fc += "".join(f"[v{i}][a{i}]" for i in range(len(parts)))
    fc += f"concat=n={len(parts)}:v=1:a=1[v][a]"
    run(args + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p",
                "-r", "30", "-c:a", "aac", "-b:a", "160k",
                "-ar", "48000", "-ac", "2", dst])


with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{SEG}/seg{beat}.mp4'\n")
land = os.path.join(OUT, "dispersion-and-critical-angle-episode-landscape.mp4")
assemble_plain([os.path.join(SEG, f"seg{b}.mp4")
                for b in range(1, NBEATS + 1)], land)
print("landscape done", dur(land))

# Portrait: NO persistent panel — blurred pad fills 720x1280, header briefly.
for beat in range(1, NBEATS + 1):
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    # Caption font (Inter SemiBold) is bundled in build-tools/fonts/ so
    # libass renders identical captions on the VM and the Mac — point
    # the subtitles filter at it explicitly (Nov 27, 2026 caption rollout).
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    hdr = os.path.join(HDR_DIR, f"header-portrait-beat{beat}.png")
    run(["ffmpeg", "-y", "-i", os.path.join(SEG, f"seg{beat}.mp4"),
         "-loop", "1", "-framerate", "30", "-i", hdr,
         "-filter_complex",
         "[0:v]split[a][b];"
         "[a]scale=720:1280:force_original_aspect_ratio=increase,"
         "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
         "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v0];"
         "[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[hdr];[v0][hdr]overlay=0:0[v1];"  # persistent portrait title (owner, Nov 28, 2026): fade-in only, no fade-out — stays all beat
         f"[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v];"
         # same graph-trim + mux-headroom treatment as the landscape
         # segments (see the note there): the portrait re-encode would
         # otherwise drop the same AAC tail frames at its joins.
         f"[v]trim=0:{seg_durs[beat]:.3f},setpts=PTS-STARTPTS[vv];"
         # Audio timestamp hygiene (Dec 3, 2026): a segment's audio
         # PTS drifts ahead of its sample count (the loudnorm stage's
         # internal resampling, up to ~0.1 s over a beat, baked into
         # the seg file's packet timestamps). Re-encoding it raw made
         # the portrait segments present their bed-carried tails up to
         # ~0.1 s early and pad the difference with digital silence —
         # the same zero holes at the joins as the landscape pass had.
         # aresample=async=1 (the series' standard guard on decode ->
         # re-encode passes) re-lays the samples on a uniform grid;
         # asetpts then rebases, atrim cuts by content position, and
         # apad=whole_dur pins the exact sample count.
         f"[0:a]aresample=48000:async=1,asetpts=PTS-STARTPTS,"
         f"atrim=0:{seg_durs[beat]:.3f},"
         f"apad=whole_dur={seg_durs[beat]:.3f}[aa]",
         "-map", "[vv]", "-map", "[aa]", "-t", f"{seg_durs[beat] + 0.3:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
print("portrait segments done")

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for beat in range(1, NBEATS + 1):
        f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port = os.path.join(OUT, "dispersion-and-critical-angle-episode-portrait-native.mp4")
assemble_plain([os.path.join(PSEG, f"pseg{b}.mp4")
                for b in range(1, NBEATS + 1)], port)
print("portrait done", dur(port))


# ---------- episode title card (2.5s, silent, stereo 48k) ----------
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance  # noqa: E402
EP_LABEL = ""  # no episode number on cards — title only (owner ruling, Dec 26, 2026)
EP_TITLE = "What is Refraction: Dispersion and Critical Angle?"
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
    f_title = _fit(dr, EP_TITLE, 84 if W > 800 else 58, maxw)
    lines = [EP_TITLE]
    if dr.textlength(EP_TITLE, font=f_title) > maxw:
        lines, cur = [], ""
        for w_ in EP_TITLE.split():
            t = (cur + " " + w_).strip()
            if dr.textlength(t, font=f_title) <= maxw:
                cur = t
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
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


def _ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", p48])
    return p48


def with_sting(src, sting, dst):
    sting48 = _ensure48(sting)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro done", dst, dur(dst))


def with_sting_outro(src, sting, outro, dst):
    sting48 = _ensure48(sting)
    outro48 = _ensure48(outro)
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting
                         else "title-landscape.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", dst])
    print("with-intro-outro done", dst, dur(dst))


