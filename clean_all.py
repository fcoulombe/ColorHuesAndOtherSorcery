#!/usr/bin/env python3
"""Cache clean for the CHAOS series — the companion to build_all.py.

Deletes the cached build segments of the chosen episodes:
  episodes/<slug>/out/seg/*.mp4  and  episodes/<slug>/out/pseg/*.mp4

Episode builds skip cached segments whose duration matches, so any
change to narration, titles, captions or margins only takes effect
after the stale segments are removed. By default this script is exactly
those deletions — finals stay, so a failed rebuild never costs the last
good final.

With --out it also deletes everything else in out/ (the finals and the
concat lists), leaving the chosen episodes' out/ folders empty — and,
when every episode is selected, the project-level out/ folder too (the
collected finals and marathons that build_all.py gathers there). A true
full clean before a from-scratch build.

Usage (same episode selection as build_all.py):
  python3 clean_all.py                     # all episodes
  python3 clean_all.py ep24-optics-lenses   # one episode
  python3 clean_all.py ep3 ep5 ep16        # several, by number or folder name
  python3 clean_all.py --from ep7          # from this episode onward
  python3 clean_all.py --dry-run ep8       # show what would be deleted
  python3 clean_all.py --out               # full clean: empty out/ too

Typical rebuild:
  python3 clean_all.py ep3 ep4 ep5
  PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py ep3 ep4 ep5
"""
import glob
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
EPS = os.path.join(ROOT, "episodes")

# Final series order (owner, Dec 4, 2026: Ep11 split + rainbow
# finale, 29 episodes) -- same list as build_all.py. Episodes 16-21,
# 28 and 29 are drafts/planned only (no folders yet); all_slugs()
# filters by os.path.isdir.
# FOLDER RENAME (owner, Dec 6, 2026): produced folders renamed to
# match episode numbers (see the note in build_all.py); the reserved
# finales are now ep29-h273-cicp / ep30-rainbow.
CANONICAL = [
    "ep1-intro", "ep2-whats-a-color-model", "ep3-hsv", "ep4-lms-pantone-xyz",
    "ep5-color-space", "ep6-dynamic-range", "ep7-sdr", "ep8-srgb-texture",
    "ep9-lut", "ep10-bt-standards", "ep11-ycbcr", "ep12-ycbcr-matrix",
    "ep13-ycbcr-texture", "ep14-dci-p3", "ep15-hdr",
    "ep16-pq", "ep17-hlog", "ep18-hdr10-hdr10plus", "ep19-dolby-vision", "ep20-swapchain-colorspace",
    "ep21-rgbm", "ep22-bc6h", "ep23-light-perception", "ep24-optics-lenses",
    "ep25-display-fundamentals", "ep26-projectors", "ep27-screens",
    "ep28-paint", "ep29-h273-cicp", "ep30-rainbow",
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


def clean_episode(slug, dry_run, deep=False):
    removed = 0
    bytes_freed = 0
    targets = []
    for sub in ("seg", "pseg"):
        targets += glob.glob(os.path.join(EPS, slug, "out", sub, "*.mp4"))
    if deep:
        out_dir = os.path.join(EPS, slug, "out")
        if os.path.isdir(out_dir):
            targets += [os.path.join(out_dir, name)
                        for name in os.listdir(out_dir)
                        if os.path.isfile(os.path.join(out_dir, name))]
    for f in targets:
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
    deep = "--out" in argv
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
    kind = "file(s) incl. finals" if deep else "cached segment(s)"
    total_files = 0
    total_bytes = 0
    for slug in slugs:
        n, b = clean_episode(slug, dry_run, deep)
        total_files += n
        total_bytes += b
        print(f"  {slug}: {n} {kind}, {b / 1e6:.1f} MB")
    if deep and len(slugs) == len(all_slugs()):
        root_out = os.path.join(ROOT, "out")
        n = b = 0
        if os.path.isdir(root_out):
            for name in os.listdir(root_out):
                f = os.path.join(root_out, name)
                if os.path.isfile(f):
                    b += os.path.getsize(f)
                    n += 1
                    if not dry_run:
                        os.remove(f)
        total_files += n
        total_bytes += b
        print(f"  (project out/): {n} {kind}, {b / 1e6:.1f} MB")
    print(f"{verb} {total_files} file(s), {total_bytes / 1e6:.1f} MB "
          f"across {len(slugs)} episode(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
