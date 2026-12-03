#!/usr/bin/env python3
"""Rebuild 2 for Episode 11 — after two visual fixes found in frame review:
(1) panels.py .ass Style was missing the Alignment field (captions rendered
at the top of the portrait frame instead of the bottom);
(2) landscape beat-2 label "Apple · wide-gamut displays · white point D65"
ran off the right edge (shortened to "… · D65"), and the portrait beat-1
R coordinate label overlapped its vertex dot (offset moved).
Redo: .ass files, landscape seg2, landscape concat, all portrait segs,
portrait concat, and the four sting/outro joins (titles already exist).
A full `python3 build.py` remains the from-scratch path.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

OUT = os.path.join(HERE, "out")
SEG = os.path.join(OUT, "seg")
PSEG = os.path.join(OUT, "pseg")
HDR_DIR = os.path.join(HERE, "headers")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
ATEMPO = 0.92
SEG_HDR_FILTER = ("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
                  "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


seg_durs = {b: dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO
            for b in (1, 2, 3)}
for b in (1, 2, 3):
    panels.write_ass(b - 1, seg_durs[b])
print("ass regenerated", flush=True)

# landscape seg2 (new clip) with its topic header, same recipe as build.py
beat = 2
clip = os.path.join(HERE, "clips", "beat2.mp4")
audio = os.path.join(HERE, "audio", "beat2.mp3")
hdr = os.path.join(HDR_DIR, "header-landscape-beat2.png")
d = seg_durs[2]
run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", clip, "-i", audio,
     "-loop", "1", "-framerate", "30", "-i", hdr,
     "-filter_complex", f"[1:a]atempo={ATEMPO}[a];" + SEG_HDR_FILTER,
     "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
     os.path.join(SEG, "seg2.mp4")])
print("seg2 rebuilt", flush=True)

with open(os.path.join(OUT, "concat.txt"), "w") as f:
    for b in (1, 2, 3):
        f.write(f"file '{SEG}/seg{b}.mp4'\n")
land = os.path.join(OUT, "ep12-dci-p3-episode-landscape.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "concat.txt"), "-c", "copy", land])
print("landscape done", dur(land), flush=True)

# portrait segs (fixed .ass + portrait clips), same recipe as build.py
for beat in (1, 2, 3):
    pclip = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    hdr = os.path.join(HDR_DIR, f"header-portrait-beat{beat}.png")
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", pclip,
         "-i", os.path.join(SEG, f"seg{beat}.mp4"),
         "-loop", "1", "-framerate", "30", "-i", hdr,
         "-filter_complex",
         "[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
         "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
         f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
         "-map", "[v]", "-map", "1:a", "-t", f"{seg_durs[beat]:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
    print("pseg", beat, flush=True)

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for b in (1, 2, 3):
        f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port = os.path.join(OUT, "ep12-dci-p3-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port), flush=True)


def ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", p48])
    return p48


def join(parts, out, tag):
    lst = os.path.join(OUT, f"join-{tag}.txt")
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", lst, "-c", "copy", out])
    print("joined", out, f"{dur(out):.2f}s", flush=True)


sting_l = ensure48(os.path.join(SHARED, "series-intro-sting.mp4"))
sting_p = ensure48(os.path.join(SHARED, "series-intro-sting-portrait.mp4"))
outro_l = ensure48(os.path.join(SHARED, "series-outro-sting.mp4"))
outro_p = ensure48(os.path.join(SHARED, "series-outro-sting-portrait.mp4"))
title_l = os.path.join(HERE, "title-landscape.mp4")
title_p = os.path.join(HERE, "title-portrait.mp4")
join([sting_l, title_l, land],
     os.path.join(OUT, "ep12-dci-p3-episode-landscape-with-intro.mp4"), "wil")
join([sting_p, title_p, port],
     os.path.join(OUT, "ep12-dci-p3-episode-portrait-native-with-intro.mp4"), "wip")
join([sting_l, title_l, land, outro_l],
     os.path.join(OUT, "ep12-dci-p3-episode-landscape-with-intro-outro.mp4"), "wiol")
join([sting_p, title_p, port, outro_p],
     os.path.join(OUT, "ep12-dci-p3-episode-portrait-native-with-intro-outro.mp4"), "wiop")
print("REBUILD2 DONE", flush=True)
