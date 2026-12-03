#!/usr/bin/env python3
"""Finish step for Episode 11: title cards + sting/outro joins only.

build.py was killed (SIGTERM) after the plain landscape + portrait outputs
were already complete in out/. This script redoes ONLY the remaining stages
(title cards, with-intro, with-intro-outro), reusing build.py's own title
code (with its title-base cache patch) so the output is identical to a full
build.py run. A full `python3 build.py` remains the from-scratch path.
"""
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    import json
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


# --- import build.py's title machinery without running its top-level build:
# build.py executes on import, so instead exec only its title section.
src = open(os.path.join(HERE, "build.py")).read()
start = src.index("# ---------- episode title card")
end = src.index("make_title(1280, 720")
ns = {"__name__": "title_only", "__file__": os.path.join(HERE, "build.py"),
      "run": run, "dur": dur}
exec(compile(src[:src.index("OUT = ")] + "\n" + src[start:end], "build-title", "exec"), ns)
make_title = ns["make_title"]

def encode_title(fd, out):
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i",
         os.path.join(fd, "%03d.png"), "-f", "lavfi", "-i",
         "anullsrc=r=48000:cl=stereo", "-t", "2.5", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k",
         "-ar", "48000", "-ac", "2", "-shortest", out])
    print("title encoded from existing frames", out, flush=True)


# landscape frames (75) already rendered by the killed build.py run
fd_l = os.path.join(HERE, "title_frames_landscape")
if len([f for f in os.listdir(fd_l) if f.endswith(".png")]) >= 75:
    encode_title(fd_l, os.path.join(HERE, "title-landscape.mp4"))
else:
    make_title(1280, 720, os.path.join(HERE, "title-landscape.mp4"))
make_title(720, 1280, os.path.join(HERE, "title-portrait.mp4"))

land = os.path.join(OUT, "ep12-dci-p3-episode-landscape.mp4")
port = os.path.join(OUT, "ep12-dci-p3-episode-portrait-native.mp4")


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
    print("joined", out, f"{dur(out):.2f}s")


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
print("FINISH DONE")
