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
  python3 clean_all.py optics-lenses   # one episode
  python3 clean_all.py ep3 ep5 ep16        # several, by number or folder name
  python3 clean_all.py --from ep7          # from this episode onward
  python3 clean_all.py --dry-run ep8       # show what would be deleted
  python3 clean_all.py --out               # full clean: empty out/ too

Typical rebuild:
  python3 clean_all.py ep3 ep4 ep5
  PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH python3 build_all.py ep3 ep4 ep5
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
EPS = os.path.join(ROOT, "episodes")

# Canonical series order -- DERIVED from build-tools/sections.json
# since the sections refactor (owner decisions, Dec 20, 2026): the
# series is grouped into sections, episode folders are NUMBERLESS
# slugs, and the flat episode number is simply the position in the
# concatenated sections (+ finale). sections.json is the single
# source of truth -- a reshuffle edits that file only; nothing here
# (or anywhere else) keeps a hard-coded numbered order any more.
def _load_canonical():
    path = os.path.join(ROOT, "build-tools", "sections.json")
    with open(path) as f:
        data = json.load(f)
    slugs = [e["slug"] for sec in data["sections"] for e in sec["episodes"]]
    fin = data.get("finale")
    if fin:
        slugs.append(fin["slug"])
    return slugs


CANONICAL = _load_canonical()


def all_slugs():
    return [s for s in CANONICAL if os.path.isdir(os.path.join(EPS, s))]


def resolve(arg, slugs):
    if arg in slugs:
        return arg
    # epN = the flat episode number, resolved through the
    # sections.json-derived CANONICAL order (slugs carry no numbers
    # since the Dec 20, 2026 sections refactor).
    if arg.startswith("ep") and arg[2:].isdigit():
        n = int(arg[2:])
        if 1 <= n <= len(CANONICAL):
            s = CANONICAL[n - 1]
            if s in slugs:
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
