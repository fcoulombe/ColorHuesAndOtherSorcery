#!/usr/bin/env python3
"""Fit European Portuguese (pt-PT) raw takes to the English segment timings (dub-pt-pt).

Mirrors the French pilot's fitted step: atempo = PT-PT raw / EN raw
(EN raw = canonical audio-umbrella take durations), then per-beat
loudnorm to -16 LUFS with the series' gentle compressor ahead of it
(acompressor=threshold=-18dB:ratio=2:attack=20:release=250, the same
COMP string as build_umbrella.py). fitted-prenorm/ holds the
atempo-only files; fitted/ holds the loudnormed ones.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
BEATS = ["beat1", "beat2a", "beat2b", "beat3", "beat4", "beat5", "beat6", "beat7"]
COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def loudness(path):
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    m = json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])
    return float(m["input_i"]), float(m["input_tp"])


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-1200:])
        raise SystemExit("command failed: " + " ".join(cmd[:5]))


rows = []
for b in BEATS:
    en = dur(os.path.join(EP, "audio-umbrella", b + ".mp3"))
    raw = os.path.join(HERE, "raw", b + ".mp3")
    es = dur(raw)
    atempo = es / en
    pre = os.path.join(HERE, "fitted-prenorm", b + ".mp3")
    run(["ffmpeg", "-y", "-v", "error", "-i", raw,
         "-af", f"atempo={atempo:.5f},aresample=48000",
         "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", pre])
    fit = os.path.join(HERE, "fitted", b + ".mp3")
    run(["ffmpeg", "-y", "-v", "error", "-i", pre,
         "-af", f"{COMP},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
         "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", fit])
    fd = dur(fit)
    li, tp = loudness(fit)
    rows.append((b, en, es, atempo, fd, li, tp))
    print(f"{b}: EN {en:.3f}  PT-PT raw {es:.3f}  atempo {atempo:.3f}  "
          f"fitted {fd:.3f}  {li:.2f} LUFS  TP {tp:.2f}")

print("\n| beat | EN (s) | PT-PT raw (s) | atempo | fitted (s) | LUFS | TP |")
print("|------|--------|-----------|--------|------------|------|----|")
for b, en, es, at, fd, li, tp in rows:
    print(f"| {b} | {en:.3f} | {es:.3f} | {at:.3f} | {fd:.3f} | {li:.2f} | {tp:.2f} |")
