#!/usr/bin/env python3
"""Master build for the CHAOS series — builds episodes end to end.

For each episode folder under episodes/, runs in order:
  1. build_umbrella.py   (plain cuts + title cards, Rueful Umbrella narration)
  2. make_subtitles.py   (re-times the 7 subtitle tracks)
  3. join_umbrella.py    (sting + title + plain [+ outro] joins, verified)

Usage:
  python3 build_all.py                     # all episodes, in order
  python3 build_all.py ep24-optics-lenses   # one episode
  python3 build_all.py ep3 ep5 ep16        # several, by number or folder name
  python3 build_all.py --from ep7          # from this episode onward
  python3 build_all.py --collect-only      # skip building; just collect finals
  python3 build_all.py --marathon          # after building, also concatenate
                                           # the series marathon files

After each episode builds, its publishable cuts — the with-intro-outro
landscape and portrait videos in its out/ folder — are copied into the
project-level out/ folder, so all finished episodes end up in one place.

With --marathon, once the build (and collect) finishes, the
with-intro-outro finals in out/ are also concatenated in episode order
into out/series-marathon-landscape.mp4 and
out/series-marathon-portrait.mp4 — one file per orientation for a
full-series review watch. Stream copy only, no re-encode; an
orientation is skipped with a warning unless all of its finals are
present, and a marathon failure never fails the build. See
build_marathon() for the subtitle-track note.

Steps an episode doesn't have are skipped. A failure in one episode is
reported and the build continues with the next; the exit code is non-zero
if any episode failed. ffmpeg/ffprobe are taken from PATH — on macOS use
the ffmpeg-full build:  PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH \\
    python3 build_all.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
EPS = os.path.join(ROOT, "episodes")
FINAL_OUT = os.path.join(ROOT, "out")
STEPS = ["build_umbrella.py", "make_subtitles.py", "join_umbrella.py"]


def collect(slug):
    """Copy an episode's publishable cuts into the project-level out/
    folder. Only the two canonical names are taken —
    <slug>-episode-landscape-with-intro-outro.mp4 and
    <slug>-episode-portrait-native-with-intro-outro.mp4 — so files left
    over from older naming schemes are never picked up."""
    src = os.path.join(EPS, slug, "out")
    names = [f"{slug}-episode-landscape-with-intro-outro.mp4",
             f"{slug}-episode-portrait-native-with-intro-outro.mp4"]
    names = [f for f in names if os.path.isfile(os.path.join(src, f))]
    if not names:
        return 0
    os.makedirs(FINAL_OUT, exist_ok=True)
    for f in names:
        shutil.copy2(os.path.join(src, f), os.path.join(FINAL_OUT, f))
    print(f"  = collected {len(names)} publishable cut(s) -> out/")
    return len(names)


# Canonical series order -- 29-episode order (owner, Dec 4, 2026):
# the combined Y'CbCr episode SPLIT in two -- Episode 11 "What is
# YCbCr?" (ep11-ycbcr: the model + a new origins beat) and Episode 12
# "What is YCbCr matrix?" (ep12-ycbcr-matrix: matrix + variations) --
# the texture episode became Episode 13, everything after it shifted
# +1 (the six HDR-arc drafts are Episodes 16-21), and a new finale,
# Episode 29 "What is a rainbow?" (ep29-rainbow, draft in doc-review),
# was appended after H.273/CICP (Episode 28). Rename pass 3 moved the
# produced folders to match. Draft-only episodes have no folders yet,
# and all_slugs() filters CANONICAL by os.path.isdir, so they join
# the build automatically once produced.
# HDR10/HDR10+ INSERTION (owner, Dec 6, 2026): a NEW Episode 18,
# "What is HDR10 and HDR10+?" (ep18-hdr10-hdr10plus), inserted BEFORE
# Dolby Vision; Dolby Vision -> 19, swapchain -> 20, everything
# after +1, rainbow finale -> 30. The series is now 30 episodes.
# FOLDER RENAME (owner, Dec 6, 2026): the 11 produced folders whose
# slugs still carried pre-renumber numbers were renamed to match
# their episode numbers -- ep17-pq -> ep16-pq, ep18-hlog ->
# ep17-hlog, ep16-swapchain-colorspace -> ep20-swapchain-colorspace,
# ep20-rgbm -> ep21-rgbm, ep21-bc6h -> ep22-bc6h,
# ep22-light-perception -> ep23-light-perception, ep23-optics-lenses
# -> ep24-optics-lenses, ep24-display-fundamentals ->
# ep25-display-fundamentals, ep25-projectors -> ep26-projectors,
# ep26-screens -> ep27-screens, ep27-paint -> ep28-paint -- and the
# reserved slugs for the unproduced finales became ep29-h273-cicp
# and ep30-rainbow. Slug prefixes and episode numbers now agree
# series-wide.
# CICP MOVE (owner, Dec 8, 2026): H.273/CICP moved up to Episode 21
# (folders renamed to match). CICP MOVE REVERSED (owner, Dec 19,
# 2026): H.273/CICP moved back to Episode 29, before the rainbow
# finale; RGBM -> 21, BC6H -> 22, Light -> 23, Optics -> 24,
# Display -> 25, Projectors -> 26, Screens -> 27, Paint -> 28.
# Folders renamed to match the same day (ep21-h273-cicp ->
# ep29-h273-cicp, ep22-rgbm -> ep21-rgbm, and so on).
CANONICAL = [
    "ep1-intro", "ep2-whats-a-color-model", "ep3-hsv", "ep4-lms-pantone-xyz",
    "ep5-color-space", "ep6-dynamic-range", "ep7-sdr", "ep8-srgb-texture",
    "ep9-lut", "ep10-bt-standards", "ep11-ycbcr", "ep12-ycbcr-matrix",
    "ep13-ycbcr-texture", "ep14-dci-p3", "ep15-hdr",
    "ep16-pq", "ep17-hlog", "ep18-hdr10-hdr10plus", "ep19-dolby-vision", "ep20-swapchain-colorspace",
    "ep21-rgbm", "ep22-bc6h", "ep23-light-perception",
    "ep24-optics-lenses", "ep25-display-fundamentals", "ep26-projectors",
    "ep27-screens", "ep28-paint", "ep29-h273-cicp", "ep30-rainbow",
]


def all_slugs():
    # Canonical episodes only (fix, Nov 27, 2026): build_all used to scan
    # episodes/ for any "ep*" folder, so stray scratch copies
    # (ep1-intro-swap, ep1-intro-frbuild) were picked up as episodes and
    # failed the run. Only the canonical series ever builds now.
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


def build_episode(slug):
    folder = os.path.join(EPS, slug)
    print(f"\n{'=' * 70}\n{slug}\n{'=' * 70}", flush=True)
    for step in STEPS:
        script = os.path.join(folder, step)
        if not os.path.exists(script):
            print(f"  - {step}: not present, skipped")
            continue
        print(f"  > {step}", flush=True)
        r = subprocess.run([sys.executable, script], cwd=folder)
        if r.returncode != 0:
            print(f"  ! {step} FAILED (exit {r.returncode})")
            return False
    collect(slug)
    return True


MARATHON_ORIENTS = [
    ("landscape", "-episode-landscape-with-intro-outro.mp4",
     "series-marathon-landscape.mp4"),
    ("portrait", "-episode-portrait-native-with-intro-outro.mp4",
     "series-marathon-portrait.mp4"),
]


def _probe(path):
    """Return (duration_seconds, stream_signature) for a media file via
    ffprobe, or (None, None) on failure. The signature is a tuple of
    'type:codec' strings in stream order; two finals with equal
    signatures can be concatenated with every stream copied."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error",
             "-show_entries", "stream=codec_type,codec_name",
             "-show_entries", "format=duration",
             "-of", "json", path],
            capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            return None, None
        info = json.loads(r.stdout)
        sig = tuple(f"{s.get('codec_type')}:{s.get('codec_name')}"
                    for s in info.get("streams", []))
        dur = float(info.get("format", {}).get("duration") or 0) or None
        return dur, sig
    except Exception:
        return None, None


def build_marathon(failed=()):
    """Concatenate the CANONICAL with-intro-outro finals in out/ into one
    series-length review file per orientation:
        out/series-marathon-landscape.mp4
        out/series-marathon-portrait.mp4

    Pure stream copy (ffmpeg concat demuxer, no re-encode). Subtitle
    tracks: the finals do NOT all carry the same streams — Ep1's finals
    embed 7 mov_text tracks while the other episodes' finals are
    video+audio only — and the concat demuxer silently drops mismatched
    streams instead of failing (verified Nov 28, 2026: concatenating
    Ep1 + Ep3 with a plain -c copy exits 0 but loses the subtitles).
    So: if all stream signatures are identical, the copy keeps every
    stream; otherwise only video+audio are mapped, which is the
    deterministic outcome either way. The marathon is a review cut, not
    a publishable — the portrait finals carry burned captions, and the
    landscape soft subtitles live on the per-episode finals.

    An orientation is skipped with a warning unless all CANONICAL finals
    are present in out/. The marathon file names are not per-episode
    canonical names and live only in the project out/, so collect()
    never picks them up. Failures here never fail the build.
    """
    print(f"\n{'=' * 70}\nMARATHON")
    made = []
    for orient, suffix, out_name in MARATHON_ORIENTS:
        try:
            files = [os.path.join(FINAL_OUT, f"{s}{suffix}")
                     for s in CANONICAL]
            missing = [os.path.basename(f) for f in files
                       if not os.path.isfile(f)]
            if missing:
                print(f"  ! MARATHON {orient}: skipped — {len(missing)} of "
                      f"{len(files)} finals missing from out/ (first: {missing[0]})")
                continue
            sigs = set()
            total = 0.0
            for f in files:
                dur, sig = _probe(f)
                if sig is not None:
                    sigs.add(sig)
                if dur:
                    total += dur
            keep_all = len(sigs) == 1
            list_path = None
            tmp_path = os.path.join(FINAL_OUT, out_name + ".part")
            try:
                with tempfile.NamedTemporaryFile(
                        "w", suffix=".txt", delete=False) as lf:
                    for f in files:
                        lf.write("file '%s'\n" % f.replace("'", "'\\''"))
                    list_path = lf.name
                cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat",
                       "-safe", "0", "-i", list_path]
                if not keep_all:
                    cmd += ["-map", "0:v:0", "-map", "0:a:0"]
                # -f mp4: the temp name ends in .part, from which ffmpeg
                # cannot infer the muxer.
                cmd += ["-c", "copy", "-f", "mp4", tmp_path]
                r = subprocess.run(cmd, capture_output=True, text=True)
                if r.returncode != 0 or not os.path.isfile(tmp_path):
                    tail = (r.stderr or "").strip().splitlines()
                    print(f"  ! MARATHON {orient}: ffmpeg failed — "
                          f"{tail[-1] if tail else 'no error output'}")
                    if os.path.isfile(tmp_path):
                        os.remove(tmp_path)
                    continue
                os.replace(tmp_path, os.path.join(FINAL_OUT, out_name))
            finally:
                if list_path and os.path.exists(list_path):
                    os.remove(list_path)
            note = ("all streams copied" if keep_all else
                    "video+audio only — subtitle tracks dropped "
                    "(the finals' stream layouts differ)")
            print(f"  = MARATHON {orient}: {len(files)} episodes, {total / 60:.1f} min "
                  f"-> out/{out_name} ({note})")
            made.append(out_name)
        except Exception as e:  # a marathon failure must not fail the build
            print(f"  ! MARATHON {orient}: failed ({e}) — build continues")
    if failed:
        print(f"  ! MARATHON note: episode(s) that failed this run keep "
              f"their previous finals in the marathon: {', '.join(failed)}")
    print(f"MARATHON summary: {len(made)} file(s) written"
          + (f": {', '.join(made)}" if made else " (none)"))
    return made


def main(argv):
    if "--help" in argv or "-h" in argv:
        print(__doc__)
        return 0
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
    if "--collect-only" in argv:
        total = 0
        for slug in slugs:
            n = collect(slug)
            print(f"  {slug}: {n} file(s)")
            total += n
        print(f"Collected {total} final cut(s) into {FINAL_OUT}")
        if "--marathon" in argv:
            build_marathon()
        return 0
    print(f"Building {len(slugs)} episode(s): {', '.join(slugs)}")
    t0 = time.time()
    results = {}
    for slug in slugs:
        results[slug] = build_episode(slug)
    print(f"\n{'=' * 70}\nSUMMARY ({time.time() - t0:.0f}s)")
    for slug, ok in results.items():
        print(f"  {'OK  ' if ok else 'FAIL'}  {slug}")
    if "--marathon" in argv:
        build_marathon(failed=[s for s, ok in results.items() if not ok])
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
