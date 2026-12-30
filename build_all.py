#!/usr/bin/env python3
"""Master build for the CHAOS series — builds episodes end to end.

Before the episodes, one shared prep step runs once:
  build-tools/build_shared.py — generates any missing shared series
  assets in episode/ (the synthesised dub melodica and the four
  series sting videos the card tools and joins consume), so a fresh
  clone needs no out-of-band prep.

For each episode folder under episodes/, runs in order:
  0. make_clips.py       (animated beat clips; the script skips clips
                          already rendered at the right duration)
  0. intro/outro cards   (build-tools/make_intro_cards.py /
                          make_outro_cards.py for this episode, only
                          when a card file is missing)
  1. build_umbrella.py   (plain cuts + title cards, Rueful Umbrella narration)
  2. make_subtitles.py   (re-times the 7 subtitle tracks)
  3. join_umbrella.py    (sting + title + plain [+ outro] joins, verified)

Usage:
  python3 build_all.py                     # all episodes, in order
  python3 build_all.py optics-lenses   # one episode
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
TOOLS = os.path.join(ROOT, "build-tools")
FINAL_OUT = os.path.join(ROOT, "out")
STEPS = ["build_umbrella.py", "make_subtitles.py", "join_umbrella.py"]
INTRO_CARDS = ["intro-card.mp4", "intro-card-portrait.mp4"]
OUTRO_CARDS = ["outro-card-landscape.mp4", "outro-card-portrait.mp4"]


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
    # Canonical episodes only (fix, Nov 27, 2026): build_all used to scan
    # episodes/ for any "ep*" folder, so stray scratch copies
    # (intro-swap, intro-frbuild) were picked up as episodes and
    # failed the run. Only the canonical series ever builds now.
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


def ensure_shared():
    """Generate the shared series assets in episode/ that the card
    tools and joins consume (build-tools/build_shared.py creates only
    the missing ones). Nothing downstream can build without them, so
    a failure here stops the build."""
    print("  > build-tools/build_shared.py (shared series assets)",
          flush=True)
    r = subprocess.run([sys.executable,
                        os.path.join(TOOLS, "build_shared.py")], cwd=ROOT)
    return r.returncode == 0


def build_episode(slug):
    folder = os.path.join(EPS, slug)
    print(f"\n{'=' * 70}\n{slug}\n{'=' * 70}", flush=True)
    # Prep: the episode's animated beat clips. make_clips.py skips
    # clips already rendered at the right duration, so this is cheap
    # on a rebuild and essential on a fresh clone.
    script = os.path.join(folder, "make_clips.py")
    if os.path.exists(script):
        print("  > make_clips.py", flush=True)
        r = subprocess.run([sys.executable, script], cwd=folder)
        if r.returncode != 0:
            print(f"  ! make_clips.py FAILED (exit {r.returncode})")
            return False
    else:
        print("  - make_clips.py: not present, skipped")
    # Prep: the episode's intro/outro cards, generated when missing
    # (cards are build outputs — a fresh clone has none, and the join
    # hard-fails without the intro card).
    for tool, names in (("make_intro_cards.py", INTRO_CARDS),
                        ("make_outro_cards.py", OUTRO_CARDS)):
        if all(os.path.isfile(os.path.join(folder, n)) for n in names):
            continue
        print(f"  > build-tools/{tool} {slug}", flush=True)
        r = subprocess.run([sys.executable, os.path.join(TOOLS, tool),
                            slug], cwd=ROOT)
        if r.returncode != 0 or not all(
                os.path.isfile(os.path.join(folder, n)) for n in names):
            print(f"  ! {tool} FAILED (exit {r.returncode})")
            return False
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
    if not ensure_shared():
        print("Shared series assets could not be generated — build stopped.")
        return 1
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
