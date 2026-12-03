#!/usr/bin/env python3
"""Targeted rebuild after the portrait caption-zone layout fixes
(Nov 26): re-render portrait clips 1/3/5, rebuild their psegs with
build.py's exact parameters, re-concat portrait, redo portrait joins.
Landscape outputs and seg_durs.json are untouched."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
import anim  # noqa: E402
import make_clips as mc  # noqa: E402

OUT = os.path.join(HERE, "out")
PSEG = os.path.join(OUT, "pseg")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
STEM = "ep4-lms-pantone-xyz-episode"
CLIPS = os.path.join(HERE, "clips", "portrait")
FRAMES = os.path.join(HERE, "frames_anim_portrait")


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


for idx, fn in ((1, anim.draw_b1), (3, anim.draw_b3), (5, anim.draw_b5)):
    mc.render_diagram(idx, fn, 720, 1280, CLIPS, FRAMES)
    print(f"portrait beat{idx} clip redone", flush=True)

seg_durs = json.load(open(os.path.join(OUT, "seg_durs.json")))
for beat in (1, 3, 5):
    d = seg_durs[str(beat)]
    ass = os.path.join(HERE, "panels", f"beat{beat}.ass").replace(":", "\\:")
    hdr = os.path.join(HERE, "headers", f"header-portrait-beat{beat}.png")
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i",
         os.path.join(CLIPS, f"beat{beat}.mp4"),
         "-i", os.path.join(OUT, "seg", f"seg{beat}.mp4"),
         "-loop", "1", "-framerate", "30", "-i", hdr,
         "-filter_complex",
         "[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
         "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
         f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
         "-map", "[v]", "-map", "1:a", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(PSEG, f"pseg{beat}.mp4")])
    print(f"pseg{beat} redone", flush=True)

port = os.path.join(OUT, f"{STEM}-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port), flush=True)


def sting48(path):
    out = path.replace(".mp4", "-48k.mp4")
    if not os.path.exists(out):
        run(["ffmpeg", "-y", "-i", path, "-c:v", "copy", "-c:a", "aac",
             "-b:a", "160k", "-ar", "48000", "-ac", "2", out])
    return out


def join(parts, out, listname):
    lst = os.path.join(OUT, listname)
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", lst, "-c", "copy", out])
    print("joined", out, f"{dur(out):.2f}s", flush=True)


join([sting48(os.path.join(SHARED, "series-intro-sting-portrait.mp4")),
      os.path.join(HERE, "title-portrait.mp4"), port],
     os.path.join(OUT, f"{STEM}-portrait-native-with-intro.mp4"), "wi-port.txt")
join([sting48(os.path.join(SHARED, "series-intro-sting-portrait.mp4")),
      os.path.join(HERE, "title-portrait.mp4"), port,
      sting48(os.path.join(SHARED, "series-outro-sting-portrait.mp4"))],
     os.path.join(OUT, f"{STEM}-portrait-native-with-intro-outro.mp4"), "wio-port.txt")
print("RESUME DONE", flush=True)
