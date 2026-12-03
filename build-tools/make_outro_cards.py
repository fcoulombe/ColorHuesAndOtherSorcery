#!/usr/bin/env python3
"""Render per-episode outro cards for every CHAOS episode.

The closing mirror of make_intro_cards.py (owner decision, Nov 28,
2026: "Hue the outros per episode too"). The series outro used to be
a single shared asset (episode/series-outro-sting[-portrait]-48k.mp4,
series orange) hard-referenced by every join_umbrella.py. Each
episode now gets its own outro card in its episode folder:

  outro-card-landscape.mp4   (1280x720)
  outro-card-portrait.mp4    (720x1280)

made by running the shared outro's video through the SAME ffmpeg
hue=h=<deg> rotation the intro cards use, with the episode's
golden-angle rotation from make_intro_cards.EPISODE_HUES (imported,
never re-typed). The outro is silent; its audio is stream-copied
untouched. Duration (6.000 s), geometry and timing are unchanged —
only the hue moves. Ep1 = 0 degrees: its cards are plain stream
copies of the shared outro, generated anyway for uniformity.

join_umbrella.py prefers the episode-local outro card and falls back
to the shared series outro when no local card exists, exactly like
the intro card lookup. VM-side authoring tool: the cards are
finished assets that get synced to the Mac like the intro cards.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EPS = os.path.join(ROOT, "episodes")
SHARED = os.path.join(ROOT, "episode")
OUTRO = {"landscape": os.path.join(SHARED, "series-outro-sting-48k.mp4"),
         "portrait": os.path.join(SHARED,
                                  "series-outro-sting-portrait-48k.mp4")}

sys.path.insert(0, HERE)
from make_intro_cards import hue_for  # noqa: E402


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(" ".join(cmd[:3]) + " ...\n" + r.stderr[-800:])


def make_outro_card(ep_dir, orient, hue=0.0):
    out = os.path.join(ep_dir, f"outro-card-{orient}.mp4")
    if hue:
        # Rotate the shared outro's video; audio stream-copied (the
        # outro is silent, and its layout must stay bit-identical).
        run(["ffmpeg", "-y", "-v", "error", "-i", OUTRO[orient],
             "-vf", f"hue=h={hue:g}",
             "-c:v", "libx264", "-preset", "veryfast",
             "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "copy", out])
    else:
        run(["ffmpeg", "-y", "-v", "error", "-i", OUTRO[orient],
             "-c", "copy", out])
    return out


def main():
    only = sys.argv[1:]
    done = []
    for slug in sorted(os.listdir(EPS)):
        ep_dir = os.path.join(EPS, slug)
        if not os.path.isdir(ep_dir) or (only and slug not in only):
            continue
        for orient in ("landscape", "portrait"):
            make_outro_card(ep_dir, orient, hue=hue_for(slug))
        done.append(f"{slug}: hue {hue_for(slug):g}")
        print("outro card done", slug)
    for d in done:
        print(" ", d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
