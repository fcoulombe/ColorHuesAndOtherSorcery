#!/usr/bin/env python3
"""Assemble the French Studio track (dub-fr) for ep4-lms-pantone-xyz.

Mirrors the Ep2/Ep3 dub-fr assembly: the published final's own sting
under the 10 s card, each beat's fitted-prenorm take rendered through
the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc,
copied verbatim below) and padded to the build's segment length
(dur(EN umbrella)/ATEMPO; this episode has no TAIL_PAD), then a silent
tail out to the published final's exact duration. Output: AAC 128k,
48 kHz stereo, language fra.
"""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
BEATS = 6
# Path to the published English final on the build machine (dub timing
# reference only). Set locally; not part of this repository.
PUBLISHED_FINAL = os.environ.get("CHAOS_PUBLISHED_FINAL", "published-final.mp4")
OUT_NAME = "ep4-lms-pantone-xyz-french-audio-track.m4a"
ATEMPO = 0.92
CARD = 10.0


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-1500:])
        raise SystemExit("command failed: " + " ".join(cmd[:6]))


def _loudnorm_stats(path):
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])


COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"


def loudnorm_fc(audio):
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


total = dur(PUBLISHED_FINAL)
work = os.path.join(HERE, ".assemble")
os.makedirs(work, exist_ok=True)
parts = []

# sting: the published final's own first 10 s
sting = os.path.join(work, "sting.wav")
run(["ffmpeg", "-y", "-v", "error", "-i", PUBLISHED_FINAL, "-t", f"{CARD:.3f}",
     "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", sting])
parts.append(sting)

seg_sum = 0.0
for i in range(1, BEATS + 1):
    en = os.path.join(EP, "audio-umbrella", f"beat{i}.mp3")
    d = dur(en) / ATEMPO
    seg_sum += d
    src = os.path.join(HERE, "fitted-prenorm", f"beat{i}.mp3")
    seg = os.path.join(work, f"seg{i}.wav")
    raw = os.path.join(work, f"seg{i}-chain.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", src,
         "-af", f"atempo={ATEMPO},{loudnorm_fc(src)}",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", raw])
    # loudnorm's internal resampling leaves the chain a few 10s of ms
    # short of the segment length; pad/trim in the PCM domain so every
    # segment is sample-exact (the build's own segments carry the same
    # shortfall as silence at their tails).
    run(["ffmpeg", "-y", "-v", "error", "-i", raw,
         "-af", "apad", "-t", f"{d:.3f}",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", seg])
    parts.append(seg)
    print(f"seg{i}: {d:.3f}s")

tail = total - CARD - seg_sum
assert tail > 0, tail
sil = os.path.join(work, "tail.wav")
run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
     "anullsrc=channel_layout=stereo:sample_rate=48000",
     "-t", f"{tail:.3f}", "-c:a", "pcm_s16le", sil])
parts.append(sil)
print(f"tail: {tail:.3f}s  total target: {total:.3f}s")

lst = os.path.join(work, "concat.txt")
with open(lst, "w") as f:
    for p in parts:
        f.write(f"file '{p}'\n")
out = os.path.join(HERE, OUT_NAME)
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
     "-t", f"{total:.3f}", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
     "-ac", "2", "-metadata:s:a:0", "language=fra", out])
print("wrote", out, dur(out))
