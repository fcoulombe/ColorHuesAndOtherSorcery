#!/usr/bin/env python3
"""Portrait-native clips for Episode 35 (720x1280, 10 s each).

Pattern (owner correction, Nov 25, 2026): NO persistent panel. Each
landscape beat visual is composited full-frame: a blurred, darkened
enlargement fills 720x1280 and the sharp visual sits full-width at centre.
The topic header is added by build.py (~2.9 s at beat start). For beat 1
the generated lens clip is treated the same way.

Dec 17, 2026: beat 5's landscape clip is now carried by the approved
aperture plate (clips/plate-aperture.mp4, wired in make_clips.py);
this composite derives its portrait version from that landscape clip
exactly like every other beat, so portrait and landscape carry the
same content. Optional argv beat numbers restrict the render to
those beats (mirroring make_clips.py), e.g. `make_portrait_clips.py 5`
re-renders beat 5 only.
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "clips", "portrait")
os.makedirs(OUT, exist_ok=True)
only = [int(a) for a in sys.argv[1:]]
for beat in range(1, 8):
    if only and beat not in only:
        continue
    src = os.path.join(HERE, "clips", f"beat{beat}.mp4")
    dst = os.path.join(OUT, f"beat{beat}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src,
                    "-filter_complex",
                    "[0:v]split[a][b];"
                    "[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=28,eq=brightness=-0.18[bg];"
                    "[b]scale=720:405[fg];[bg][fg]overlay=0:(1280-405)/2[v]",
                    "-map", "[v]", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", dst], check=True)
    print("portrait clip", dst)
