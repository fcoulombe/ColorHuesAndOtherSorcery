#!/usr/bin/env python3
"""Finish script for the Rueful Umbrella Ep1 audition.

The main build (build_audition_umbrella.py) was killed by a runtime
restart during the portrait with-intro-outro join, leaving a stub
output and no SRT. Everything else (plain landscape/portrait,
landscape with-intro-outro, joinparts snapshots) verified good.
This script redoes ONLY the portrait join (from the existing
joinparts/port*.mp4 snapshots, same concat-filter recipe as
build_audition.py) and the English SRT (word-share, verbatim recipe).
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

OUT = os.path.join(HERE, "out-umbrella")
SEG = os.path.join(OUT, "seg")


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


# --- portrait with-intro-outro join from existing snapshots ---
dst = os.path.join(OUT, "intro-episode-portrait-native-with-intro-outro.mp4")
if os.path.exists(dst):
    os.remove(dst)  # stub left by the killed build
snap = [os.path.join(OUT, "joinparts", f"port{i}.mp4") for i in range(4)]
for s in snap:
    assert os.path.exists(s), s
fc = ("[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];"
      "[2:v]fps=30,format=yuv420p[v2];[3:v]fps=30,format=yuv420p[v3];"
      "[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];"
      "[2:a]aresample=48000[a2];[3:a]aresample=48000[a3];"
      "[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][a]")
run(["ffmpeg", "-y", "-i", snap[0], "-i", snap[1], "-i", snap[2], "-i", snap[3],
     "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", dst])
print("portrait with-intro-outro done", dur(dst), flush=True)


# --- English subtitles (word-share, verbatim from build_audition.py) ---
def srt_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def sentences(text):
    parts = [p.strip() for p in re.split(r"(?<=[.?!])\s+", text.strip())]
    parts = [p for p in parts if p]
    if len(parts) > 1 and len(parts[0].split()) <= 2:
        parts[1] = parts[0] + " " + parts[1]
        parts = parts[1:]
    return [p.strip('"') for p in parts]


measured = [dur(os.path.join(SEG, f"seg{b}r.mp4")) for b in range(1, 8)]
cues, t0 = [], 0.0
for idx, text in enumerate(panels.DISPLAY):
    sents = sentences(text)
    total_words = sum(len(s.split()) for s in sents)
    t = t0
    for s in sents:
        d = measured[idx] * len(s.split()) / total_words
        cues.append((t, t + d, s))
        t += d
    t0 += measured[idx]
srt_path = os.path.join(OUT, "intro.en.srt")
with open(srt_path, "w") as f:
    for i, (a, b, s) in enumerate(cues, 1):
        f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n\n")
print("SRT done", srt_path, len(cues), "cues, ends", f"{cues[-1][1]:.2f}s", flush=True)
print("FINISH ALL DONE", flush=True)
