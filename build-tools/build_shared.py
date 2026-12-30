#!/usr/bin/env python3
"""Generate the shared series assets in episode/ that every episode
build consumes but no episode build creates:

  episode/dub-intro-melodica.wav              the dub master the intro
                                              cards play (12.63 s)
  episode/series-intro-sting-48k.mp4          series sting, landscape
  episode/series-intro-sting-portrait-48k.mp4 series sting, portrait
  episode/series-outro-sting-48k.mp4          series outro, landscape
  episode/series-outro-sting-portrait-48k.mp4 series outro, portrait

All five are BUILD OUTPUTS (the episode/ folder is gitignored) and
this script regenerates whichever are missing; build_all.py runs it
once before the episode loop, so a fresh clone builds end to end with
no out-of-band prep. Nothing here overwrites an existing file.

The melodica is synthesised by build-tools/dub_hook1d_soft.py — a
seeded Python generator whose output is byte-identical to the master
the published cards were built with (verified Dec 30, 2026) — so it
is source code, not an asset. The sting frames are rendered by
build-tools/build_sting_landscape.py / build_sting_portrait.py from
the tracked cover art; the intro sting's audio is the melodica's
first 6 s at 48 kHz stereo (correlation 0.9998 against the original
sting, Dec 30, 2026). The outro is the intro's video with a silent
track — OUTRO == INTRO, owner decision Nov 26, 2026, which is what
build_outro_*.py render (their frame code is identical to the sting
renderers'); the regenerated stings match the originals at ~49 dB
PSNR, the difference being the x264 encode chain only.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SHARED = os.path.join(ROOT, "episode")
MELODICA = os.path.join(SHARED, "dub-intro-melodica.wav")

# orient -> (frame renderer, frame-dir env var, intro sting, outro sting)
STINGS = {
    "landscape": ("build_sting_landscape.py", "STING_FRAMES_LANDSCAPE",
                  "series-intro-sting-48k.mp4",
                  "series-outro-sting-48k.mp4"),
    "portrait": ("build_sting_portrait.py", "STING_FRAMES_PORTRAIT",
                 "series-intro-sting-portrait-48k.mp4",
                 "series-outro-sting-portrait-48k.mp4"),
}


def run(cmd, env=None):
    r = subprocess.run(cmd, env=env)
    if r.returncode != 0:
        raise SystemExit(f"command failed (exit {r.returncode}): "
                         f"{' '.join(cmd[:3])} ...")


def ensure_melodica():
    if os.path.isfile(MELODICA):
        return False
    print("  > dub_hook1d_soft.py (dub melodica master)", flush=True)
    run([sys.executable, os.path.join(HERE, "dub_hook1d_soft.py")])
    if not os.path.isfile(MELODICA):
        raise SystemExit("dub_hook1d_soft.py ran but did not produce "
                         + MELODICA)
    return True


def encode(frames, audio_args, out):
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30",
         "-i", os.path.join(frames, "f%03d.png")] + audio_args +
        ["-t", "6", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", out])


def ensure_stings(orient):
    renderer, env_var, intro_name, outro_name = STINGS[orient]
    intro = os.path.join(SHARED, intro_name)
    outro = os.path.join(SHARED, outro_name)
    if os.path.isfile(intro) and os.path.isfile(outro):
        return False
    frames = os.path.join(SHARED, f".sting-frames-{orient}")
    env = dict(os.environ, **{env_var: frames})
    print(f"  > {renderer} ({orient} sting frames)", flush=True)
    run([sys.executable, os.path.join(HERE, renderer)], env=env)
    try:
        if not os.path.isfile(intro):
            encode(frames, ["-i", MELODICA], intro)
            print(f"  = {intro_name}", flush=True)
        if not os.path.isfile(outro):
            encode(frames, ["-f", "lavfi", "-i",
                            "anullsrc=r=48000:cl=stereo"], outro)
            print(f"  = {outro_name}", flush=True)
    finally:
        shutil.rmtree(frames, ignore_errors=True)
    return True


def main():
    os.makedirs(SHARED, exist_ok=True)
    made = []
    if ensure_melodica():
        made.append("dub-intro-melodica.wav")
    for orient in ("landscape", "portrait"):
        if ensure_stings(orient):
            made.append(f"{orient} stings")
    if made:
        print("Shared assets generated: " + ", ".join(made))
    else:
        print("Shared assets: all present, nothing generated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
