#!/usr/bin/env python3
"""Portrait-native clips for Episode 42 (720x1280, full segment length).

Dec 27, 2026 — 3D UPGRADE: portrait clips are no longer blurred-pad
composites of the landscape clips. They are rendered NATIVELY in
portrait by the same numpy 3D engine as make_clips.py (perspective
camera reframed for portrait in make_clips.portrait_cam: dolly back
x1.35, widened fov), so the portrait cut carries the same genuine 3D
scenes — glass lens with computed Snell refraction, ray bundles,
3D iris, candle, sensor — framed for 720x1280 instead of padded.
Portrait clips carry no in-clip text by design (the topic header and
the burned-in captions are added by build_umbrella.py), exactly as
before. Optional argv beat numbers restrict the render to those
beats, mirroring make_clips.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_clips as mc  # noqa: E402  (the shared 3D engine + timings)

only = [int(a) for a in sys.argv[1:]]
for beat in range(1, 8):
    if only and beat not in only:
        continue
    mc.render_pipe(beat, mc.clip_dur(beat), portrait=True)
print("all portrait clips done")
