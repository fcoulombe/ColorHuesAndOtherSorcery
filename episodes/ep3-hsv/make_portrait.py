#!/usr/bin/env python3
"""LEGACY MIRROR — NOT part of build_all (build_umbrella.py is the
production path; it now applies the PERSISTENT portrait subsection
banner, Nov 28, 2026). This script predates that change and does NOT
apply the banner — do not use it for production portrait rebuilds.

Portrait rebuild — v2 pattern (owner feedback Nov 25, 2026): no
persistent panel. Each beat's animated landscape visual fills the
720x1280 frame via blurred-pad (blurred, darkened enlargement fills the
frame; the sharp visual sits full-width at centre). The beat's topic
header is inside the animated clip itself (~3 s at beat start, from
make_clips.py). Burned-in captions (.ass from panels.py, word-share) are
unchanged. Sources: out/seg/segN.mp4 from build.py. Outputs overwrite
the portrait files in out/ and re-join the with-intro / with-intro-outro
versions with the same -48k stream-copy concat as build.py. (build.py
already does this inline; this script mirrors ep5's for portrait-only
rebuilds.)"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out"); SEG = os.path.join(OUT, "seg"); PSEG = os.path.join(OUT, "pseg")
os.makedirs(PSEG, exist_ok=True)
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", p],
                       capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


durs = {}
for beat in range(1, 7):
    seg = os.path.join(SEG, f"seg{beat}.mp4")
    durs[beat] = dur(seg)
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    run(["ffmpeg", "-y", "-i", seg,
         "-filter_complex",
         f"[0:v]split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=28,eq=brightness=-0.18[bg];"
         f"[b]scale=720:405[fg];[bg][fg]overlay=0:(1280-405)/2[v1];[v1]subtitles='{ass}'[v]",
         "-map", "[v]", "-map", "0:a", "-t", f"{durs[beat]:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
    print("pseg", beat, round(durs[beat], 2))
with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for beat in range(1, 7):
        f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port = os.path.join(OUT, "ep3-hsv-episode-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port))


def ensure48(p):
    p48 = p.replace(".mp4", "-48k.mp4")
    if not os.path.exists(p48):
        run(["ffmpeg", "-y", "-i", p, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", p48])
    return p48


sting48 = ensure48(os.path.join(SHARED, "series-intro-sting-portrait.mp4"))
outro48 = ensure48(os.path.join(SHARED, "series-outro-sting-portrait.mp4"))
title = os.path.join(HERE, "title-portrait.mp4")
lst = os.path.join(OUT, "wi-p.txt")
with open(lst, "w") as f:
    f.write(f"file '{sting48}'\nfile '{title}'\nfile '{port}'\n")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
     os.path.join(OUT, "ep3-hsv-episode-portrait-native-with-intro.mp4")])
lst = os.path.join(OUT, "wio-p.txt")
with open(lst, "w") as f:
    f.write(f"file '{sting48}'\nfile '{title}'\nfile '{port}'\nfile '{outro48}'\n")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
     os.path.join(OUT, "ep3-hsv-episode-portrait-native-with-intro-outro.mp4")])
print("portrait joins done")
