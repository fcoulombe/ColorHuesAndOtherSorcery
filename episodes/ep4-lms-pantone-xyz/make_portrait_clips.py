#!/usr/bin/env python3
"""Portrait-native animated clips for Episode 4 (720x1280) — v2 standard:
no persistent panel; each beat's visual fills the frame. Diagram beats are
re-laid-out natively by anim.py; generated beats 2/6 are blurred-pad full
frame with the same programmatic overlays as landscape.
Output: clips/portrait/beatN.mp4, 10 s — except beat 1 (Nov 28, 2026):
full segment length at 30 fps via make_clips.render_beat1, beat 3
(Nov 28, 2026): full segment length at 30 fps via make_beat3.render_beat3,
and beat 4 (Nov 28, 2026): full segment length at 30 fps via
make_clips.render_beat4. Beat 5 (Nov 28, 2026): full segment length
at 30 fps via make_clips.render_beat5 — the fan sequence plays once,
then the settled fan holds (the 10 s clip's last loop join re-opened
the deck under the closing narration).
"""
import os

import anim
import make_clips as mc

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips", "portrait")
FRAMES = os.path.join(HERE, "frames_anim_portrait")
os.makedirs(CLIPS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
W, H = 720, 1280

if __name__ == "__main__":
    mc.render_beat1(W, H, CLIPS, FRAMES)
    mc.render_gen(2, W, H, CLIPS, FRAMES, portrait=True)
    import make_beat3
    make_beat3.render_beat3(W, H, CLIPS, FRAMES)
    mc.render_beat4(W, H, CLIPS, FRAMES)
    mc.render_beat5(W, H, CLIPS, FRAMES)
    mc.render_gen(6, W, H, CLIPS, FRAMES, portrait=True)
    print("ALL PORTRAIT CLIPS DONE")
