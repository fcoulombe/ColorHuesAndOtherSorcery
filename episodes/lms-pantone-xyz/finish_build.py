#!/usr/bin/env python3
"""Resumable completion driver for the Ep4 visual rework (Nov 26).

The shared VM is running many episode builds at once and foreground
processes get killed at tool timeouts, so this runs detached (nohup)
and skips any clip that already probes as a valid 10 s clip.
Stages: encode beats 2/3 from existing PNG frames -> render beats
4/5/6 landscape -> render all portrait clips -> build.py.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)

import anim  # noqa: E402
import make_clips as mc  # noqa: E402


def valid(path):
    if not os.path.exists(path):
        return False
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return abs(float(r.stdout.strip()) - 10.0) < 0.2
    except ValueError:
        return False


def stage(name, fn):
    print(f"STAGE {name}", flush=True)
    fn()
    print(f"STAGE {name} DONE", flush=True)


# 1) encode beats 2/3 from the PNG frames already on disk
for idx in (2, 3):
    out = os.path.join(mc.CLIPS, f"beat{idx}.mp4")
    if not valid(out):
        stage(f"encode-beat{idx}",
              lambda i=idx, o=out: mc.encode(os.path.join(mc.FRAMES, f"beat{i}"), o))

# 2) landscape beats 4/5/6
if not valid(os.path.join(mc.CLIPS, "beat4.mp4")):
    stage("land-beat4", lambda: mc.render_diagram(4, anim.draw_b4))
if not valid(os.path.join(mc.CLIPS, "beat5.mp4")):
    stage("land-beat5", lambda: mc.render_diagram(5, anim.draw_b5))
if not valid(os.path.join(mc.CLIPS, "beat6.mp4")):
    stage("land-beat6", lambda: mc.render_gen(6))

# 3) portrait clips
PCLIPS = os.path.join(HERE, "clips", "portrait")
PFRAMES = os.path.join(HERE, "frames_anim_portrait")
os.makedirs(PCLIPS, exist_ok=True)
os.makedirs(PFRAMES, exist_ok=True)
PW, PH = 720, 1280
jobs = [(1, lambda: mc.render_diagram(1, anim.draw_b1, PW, PH, PCLIPS, PFRAMES)),
        (2, lambda: mc.render_gen(2, PW, PH, PCLIPS, PFRAMES, portrait=True)),
        (3, lambda: mc.render_diagram(3, anim.draw_b3, PW, PH, PCLIPS, PFRAMES)),
        (4, lambda: mc.render_diagram(4, anim.draw_b4, PW, PH, PCLIPS, PFRAMES)),
        (5, lambda: mc.render_diagram(5, anim.draw_b5, PW, PH, PCLIPS, PFRAMES)),
        (6, lambda: mc.render_gen(6, PW, PH, PCLIPS, PFRAMES, portrait=True))]
for idx, fn in jobs:
    if not valid(os.path.join(PCLIPS, f"beat{idx}.mp4")):
        stage(f"port-beat{idx}", fn)

# 4) full build
stage("build.py", lambda: subprocess.run(
    [sys.executable, os.path.join(HERE, "build.py")], check=True))
print("ALL STAGES DONE", flush=True)
