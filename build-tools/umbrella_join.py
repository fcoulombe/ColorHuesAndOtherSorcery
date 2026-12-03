#!/usr/bin/env python3
"""Safe CHAOS joins for one episode (concat FILTER + re-encode).

Usage: python3 umbrella_join.py <episode_dir>

OPENING SEGMENT (user requirement, Nov 26, 2026): the old sequence
sting (music) -> title card (2.5 s SILENT) -> episode killed momentum.
Now the opening is ONE segment: video = sting + title card; audio = the
official dub master (episode/dub-intro-melodica.wav, 12.63 s; the sting
is its first ~6 s) trimmed to the segment length with a ~0.8 s fade-out,
so the music plays continuously under the title card and hands off to
the narration. Total joined durations are unchanged (same 8.5 s opening).

WHY the concat filter: the shared sting/outro files were re-encoded for
the CHAOS rebrand at 24 fps (timebase 1/12288) vs the episodes' 30 fps
(1/15360); the old stream-copy concat in the episodes' build.py inflates
the video stream (~+54 s phantom duration). This join normalizes
fps/sample-rate through the concat filter, like build_audition_umbrella.py.

Parts are snapshotted into out/joinparts-umbrella/ first so a join runs
against one consistent set of series assets.

Inputs : out/<plain landscape>, out/<plain portrait>,
         title-landscape.mp4 / title-portrait.mp4 in the episode folder,
         ../../episode/series-intro-sting[-portrait].mp4,
         ../../episode/series-outro-sting[-portrait].mp4,
         ../../episode/dub-intro-melodica.wav
Outputs: the 4 joined cuts beside the plains, named
         <plain>-with-intro.mp4 and <plain>-with-intro-outro.mp4.
"""
import json
import os
import subprocess
import sys

FADE = 0.8  # seconds of audio fade-out at the end of the opening segment


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def snap_to(src, dst):
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-c", "copy", dst])
    return dst


def make_opening(sting, title, master, dst):
    """Opening segment: sting video + title video, continuous dub audio."""
    total = dur(sting) + dur(title)
    fc = ("[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];"
          "[v0][v1]concat=n=2:v=1:a=0[v];"
          f"[2:a]aresample=48000,atrim=0:{total:.3f},"
          f"afade=t=out:st={total - FADE:.3f}:d={FADE}[a]")
    run(["ffmpeg", "-y", "-i", sting, "-i", title, "-i", master,
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", dst])
    print("opening", os.path.basename(dst), f"{dur(dst):.2f}s")
    return dst


def join(parts, dst, workdir, tag):
    snap = []
    for i, p in enumerate(parts):
        q = os.path.join(workdir, f"{tag}{i}.mp4")
        snap.append(snap_to(p, q))
    n = len(parts)
    fc = ";".join(
        [f"[{i}:v]fps=30,format=yuv420p[v{i}]" for i in range(n)]
        + [f"[{i}:a]aresample=48000[a{i}]" for i in range(n)]
        + ["".join(f"[v{i}][a{i}]" for i in range(n))
           + f"concat=n={n}:v=1:a=1[v][a]"])
    cmd = ["ffmpeg", "-y"]
    for s in snap:
        cmd += ["-i", s]
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", dst]
    run(cmd)
    print("joined", os.path.basename(dst), f"{dur(dst):.2f}s")


def main():
    ep = os.path.abspath(sys.argv[1])
    out = os.path.join(ep, "out")
    shared = os.path.abspath(os.path.join(ep, "..", "..", "episode"))
    workdir = os.path.join(out, "joinparts-umbrella")
    os.makedirs(workdir, exist_ok=True)
    master = os.path.join(shared, "dub-intro-melodica.wav")

    plains = {}
    for f in os.listdir(out):
        if not f.endswith(".mp4") or "with-intro" in f:
            continue
        if "landscape" in f:
            plains["land"] = os.path.join(out, f)
        elif "portrait" in f:
            plains["port"] = os.path.join(out, f)
    assert set(plains) == {"land", "port"}, f"plains not found: {plains}"

    sting = {"land": os.path.join(shared, "series-intro-sting.mp4"),
             "port": os.path.join(shared, "series-intro-sting-portrait.mp4")}
    outro = {"land": os.path.join(shared, "series-outro-sting.mp4"),
             "port": os.path.join(shared, "series-outro-sting-portrait.mp4")}
    title = {"land": os.path.join(ep, "title-landscape.mp4"),
             "port": os.path.join(ep, "title-portrait.mp4")}

    for orient in ("land", "port"):
        src = plains[orient]
        base = src[:-4]
        opening = make_opening(
            snap_to(sting[orient], os.path.join(workdir, f"{orient}-sting.mp4")),
            snap_to(title[orient], os.path.join(workdir, f"{orient}-title.mp4")),
            master, os.path.join(workdir, f"{orient}-opening.mp4"))
        outro_snap = snap_to(outro[orient],
                             os.path.join(workdir, f"{orient}-outro.mp4"))
        d_open, d_plain, d_outro = dur(opening), dur(src), dur(outro_snap)
        wi = base + "-with-intro.mp4"
        join([opening, src], wi, workdir, orient + "i")
        wio = base + "-with-intro-outro.mp4"
        join([opening, src, outro_snap], wio, workdir, orient + "io")
        # Explicit VIDEO-duration check (the stream-copy trap inflates the
        # video stream while audio stays correct): joined video duration
        # must equal opening + plain (+ outro) within 0.35 s.
        for path, expected in ((wi, d_open + d_plain),
                               (wio, d_open + d_plain + d_outro)):
            got = dur(path)
            ok = abs(got - expected) < 0.35
            print(("DURATION OK  " if ok else "DURATION FAIL"),
                  os.path.basename(path), f"got {got:.2f}s, "
                  f"expected {expected:.2f}s")
            assert ok, f"joined duration mismatch: {path}"
    print("JOINS DONE", ep)


if __name__ == "__main__":
    main()
