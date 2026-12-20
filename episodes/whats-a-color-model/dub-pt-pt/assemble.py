#!/usr/bin/env python3
"""Assemble the European Portuguese (pt-PT) Studio track for this episode (dub-pt-pt).

Mirrors the French Ep2/Ep3 Studio-track assembly: the episode's own
intro-card sting under the 10 s card, each fitted beat rendered through
the build's audio chain (atempo 0.92 + build_umbrella.py's loudnorm_fc:
gentle compressor + measured loudnorm + residual trim), segment lengths
= EN raw / 0.92 + the build's TAIL_PAD, then a silent tail so the total
matches the published final's duration exactly. AAC 128k, 48 kHz
stereo, language por. European Portuguese (pt-PT).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
BEATS = ["ch1", "ch2", "ch3", "ch4", "ch5", "ch6"]
TAIL_PAD = {}
TARGET = 213.500
OUT = os.path.join(HERE, "whats-a-color-model-portuguese-portugal-audio-track.m4a")
ATEMPO = 0.92
CARD = 10.0
COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"
TMP = os.path.join(HERE, "assemble-tmp")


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
    return r


def loudnorm_stats(path):
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])


def loudnorm_fc(audio):
    """Verbatim copy of build_umbrella.py's loudnorm_fc logic."""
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
        tmp = os.path.join(TMP, f".lnprobe-{os.getpid()}.m4a")
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", audio, "-af",
                 f"atempo={ATEMPO},{COMP},{ln},aresample=48000",
                 "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                 tmp], check=True, capture_output=True)
            o = loudnorm_stats(tmp)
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


def main():
    os.makedirs(TMP, exist_ok=True)
    parts = []

    sting = os.path.join(TMP, "sting.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i",
         os.path.join(EP, "intro-card.mp4"), "-map", "0:a",
         "-af", "aresample=48000,apad,atrim=0:10.000",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", sting])
    parts.append(sting)

    total = CARD
    for idx, b in enumerate(BEATS, start=1):
        en = dur(os.path.join(EP, "audio-umbrella", b + ".mp3"))
        seg_dur = en / ATEMPO + TAIL_PAD.get(idx, 0.0)
        fitted = os.path.join(HERE, "fitted", b + ".mp3")
        frag = loudnorm_fc(fitted)
        seg = os.path.join(TMP, f"seg{idx}.wav")
        run(["ffmpeg", "-y", "-v", "error", "-i", fitted,
             "-af", f"atempo={ATEMPO},{frag},apad,atrim=0:{seg_dur:.4f}",
             "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", seg])
        got = dur(seg)
        print(f"{b}: seg target {seg_dur:.3f}  rendered {got:.3f}")
        total += got
        parts.append(seg)

    tail = TARGET - total
    if tail < 0:
        raise SystemExit(f"segments overrun target: tail {tail:.3f}")
    tailf = os.path.join(TMP, "tail.wav")
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         "anullsrc=r=48000:cl=stereo", "-t", f"{tail:.4f}",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", tailf])
    parts.append(tailf)
    print(f"tail {tail:.3f} s; total before encode {total + tail:.3f}")

    lst = os.path.join(TMP, "concat.txt")
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    full = os.path.join(TMP, "full.wav")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", lst, "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", full])
    run(["ffmpeg", "-y", "-v", "error", "-i", full,
         "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
         "-metadata:s:a:0", "language=por", OUT])
    d = dur(OUT)
    st = loudnorm_stats(OUT)
    print(f"OUT {OUT}: {d:.3f} s (target {TARGET})  "
          f"{os.path.getsize(OUT)} B  integrated {st['input_i']} LUFS  "
          f"TP {st['input_tp']} dBTP")


if __name__ == "__main__":
    main()
