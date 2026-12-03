#!/usr/bin/env python3
"""Cache clean for the CHAOS series — the companion to build_all.py.

Deletes the cached build segments of the chosen episodes:
  episodes/<slug>/out/seg/*.mp4  and  episodes/<slug>/out/pseg/*.mp4

Episode builds skip cached segments whose duration matches, so any
change to narration, titles, captions or margins only takes effect
after the stale segments are removed. This script is exactly those
deletions — nothing else is touched: finals, panels, subtitles and
clips all stay.

Usage (same episode selection as build_all.py):
  python3 clean_all.py                     # all episodes
  python3 clean_all.py ep9-optics-lenses   # one episode
  python3 clean_all.py ep3 ep5 ep16        # several, by number or folder name
  python3 clean_all.py --from ep7          # from this episode onward
  python3 clean_all.py --dry-run ep8       # show what would be deleted

Typical rebuild:
  python3 clean_all.py ep3 ep4 ep5
  PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py ep3 ep4 ep5
"""
import glob
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
EPS = os.path.join(ROOT, "episodes")

CANONICAL = [
    "ep1-intro", "ep2-whats-a-color-model", "ep3-hsv", "ep4-lms-pantone-xyz",
    "ep5-color-space", "ep6-dynamic-range", "ep7-light-perception",
    "ep8-bt-standards", "ep9-optics-lenses", "ep10-display-fundamentals",
    "ep11-projectors", "ep12-screens", "ep13-sdr", "ep14-ycbcr",
    "ep15-dci-p3", "ep16-hdr", "ep17-paint", "ep18-srgb-hardware",
]


def all_slugs():
    return [s for s in CANONICAL if os.path.isdir(os.path.join(EPS, s))]


def resolve(arg, slugs):
    if arg in slugs:
        return arg
    if arg.startswith("ep") and arg[2:].isdigit():
        n = int(arg[2:])
        for s in slugs:
            if int(s.split("-")[0][2:]) == n:
                return s
    return None


def clean_episode(slug, dry_run):
    removed = 0
    bytes_freed = 0
    for sub in ("seg", "pseg"):
        for f in glob.glob(os.path.join(EPS, slug, "out", sub, "*.mp4")):
            bytes_freed += os.path.getsize(f)
            removed += 1
            if not dry_run:
                os.remove(f)
    return removed, bytes_freed


def main(argv):
    if "--help" in argv or "-h" in argv:
        print(__doc__)
        return 0
    dry_run = "--dry-run" in argv
    slugs = all_slugs()
    args = [a for a in argv if not a.startswith("--")]
    if "--from" in argv:
        start = resolve(argv[argv.index("--from") + 1], slugs)
        if start is None:
            sys.exit("--from: unknown episode")
        slugs = slugs[slugs.index(start):]
    elif args:
        picked = []
        for a in args:
            s = resolve(a, slugs)
            if s is None:
                sys.exit(f"unknown episode: {a}")
            picked.append(s)
        slugs = picked
    verb = "Would delete" if dry_run else "Deleted"
    total_files = 0
    total_bytes = 0
    for slug in slugs:
        n, b = clean_episode(slug, dry_run)
        total_files += n
        total_bytes += b
        print(f"  {slug}: {n} cached segment(s), {b / 1e6:.1f} MB")
    print(f"{verb} {total_files} file(s), {total_bytes / 1e6:.1f} MB "
          f"across {len(slugs)} episode(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
