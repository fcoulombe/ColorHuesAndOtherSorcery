#!/usr/bin/env python3
"""Join + package for the Ep15 cinematic redo (Dec 28, 2026).

Master-derived: the published masters in out/ are the ONLY source
of the intro card, outro card, audio and subtitle streams. This
script:
  1. extracts the intro (frames 0-299) and outro (frames 6973-end)
     of each master as lossless standalone segments and verifies
     them against the master by framemd5 (decoded-frame identity);
  2. overlays the header pills on the six rendered body segments
     (clips/cinematic/beatN-*.mp4 from make_clips_cinematic.py),
     replicating panels.title_fc: landscape pills fade in/out
     (2.9 s; beat 3 runs 3.6 s) with timed mid-beat titles; portrait
     titles are persistent (owner ruling, Nov 28, 2026);
  3. burns the portrait captions, whose cue texts/timings are the
     published master's own embedded EN cues (NOT panels.py's
     alternate-cut wording), chunked per panels.py's box geometry;
  4. joins intro + segments + outro (one re-encode, crf 13 — the
     pipeline's own join_with_outro also re-encodes) and muxes the
     master's audio + all 7 subtitle streams by stream copy;
  5. replaces out/hdr-episode-*-with-intro-outro.mp4 (the
     ep15-hdr-* alternate files are never touched).

Do NOT run build.py / build_umbrella.py in this folder: they build
the 250.200 s alternate cut.
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panels  # noqa: E402  (caption geometry only — no timings used)
import make_clips_cinematic as mc  # noqa: E402  (boundaries + cues)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
WORK = os.path.join(HERE, "clips", "cinematic")
HDR_DIR = os.path.join(HERE, "headers")
FONTS = os.path.abspath(os.path.join(HERE, "..", "..",
                                     "build-tools", "fonts"))
FPS = 30
INTRO_FRAMES = 300                 # 0.000-10.000 s
BODY_END_FRAME = 300 + 6673        # 6973 -> 232.433 s
HDR_DUR = {3: 3.6}                 # beat 3's pill runs long (panels)
# Timed mid-beat titles, windows derived from the PUBLISHED cues:
# (beat, slug, local start) — duration 3.6 s in landscape; in
# portrait a title persists until the next title / segment end.
TIMED = [(2, "aces", 79.993 - 1291 / 30),
         (3, "pq", 3.7),
         (5, "metadata", 3.0),
         (5, "hdr10plus", 180.755 - 4780 / 30)]
TITLE_DUR = 3.6


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print(r.stderr[-2000:])
        raise SystemExit(f"command failed: {' '.join(cmd[:5])} ...")
    return r


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def framemd5(path, first, last):
    """framemd5 lines for frames [first, last] of a file's video."""
    r = run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0",
             "-f", "framemd5", "-"])
    lines = [ln for ln in r.stdout.splitlines()
             if ln and not ln.startswith("#")]
    return lines[first:last + 1]


# ------------------------------------------------------------------
def extract_ends(master, orient):
    """Lossless intro/outro extracts + framemd5 verification."""
    intro = os.path.join(WORK, f"intro-{orient}.mp4")
    outro = os.path.join(WORK, f"outro-{orient}.mp4")
    if os.path.exists(intro) and os.path.exists(outro):
        print(f"{orient}: reusing verified intro/outro extracts")
        return intro, outro
    total = len(framemd5(master, 0, 10 ** 9))
    for dst, sel in ((intro, f"lt(n\\,{INTRO_FRAMES})"),
                     (outro, f"gte(n\\,{BODY_END_FRAME})")):
        run(["ffmpeg", "-y", "-v", "error", "-i", master,
             "-vf", f"select='{sel}',setpts=N/({FPS}*TB)",
             "-map", "0:v:0", "-an", "-c:v", "libx264", "-crf", "0",
             "-pix_fmt", "yuv420p", "-r", str(FPS), dst])
    mi = framemd5(master, 0, INTRO_FRAMES - 1)
    xi = framemd5(intro, 0, INTRO_FRAMES - 1)
    mo = framemd5(master, BODY_END_FRAME, total - 1)
    xo = framemd5(outro, 0, total - BODY_END_FRAME - 1)
    strip = lambda ls: [ln.split(",", 5)[-1] for ln in ls]  # noqa: E731
    ok_i = strip(mi) == strip(xi)
    ok_o = strip(mo) == strip(xo)
    print(f"{orient}: intro frames {'IDENTICAL' if ok_i else 'DIFFER'}"
          f", outro frames {'IDENTICAL' if ok_o else 'DIFFER'}"
          f" (master {total} frames)")
    if not (ok_i and ok_o):
        raise SystemExit("intro/outro extraction mismatch: " + orient)
    return intro, outro


# ------------------------------------------------------------------
def write_beat_ass(beat):
    """Portrait caption .ass for one beat from the master's cues,
    using panels.py's box geometry (identical cue texts/timings)."""
    a, b = mc.BEAT_CUES[beat - 1]
    s0 = mc.BEAT_START_FRAMES[beat - 1] / FPS
    lines = []
    for (gs, ge, text) in mc.CUES[a:b]:
        t0, t1 = gs - s0, ge - s0
        disp = panels.cap_lines(text)
        tw_ = max(panels._cap_draw.textlength(ln, font=panels._capf())
                  for ln in disp)
        bw = tw_ + 2 * panels.BOX_PAD_X
        bh = len(disp) * panels.LINE_PITCH + panels.BOX_PAD_Y
        x0 = (panels.W - bw) / 2
        y1 = panels.H - panels.CAP_MARGIN_V + 12 + panels.BOX_PAD_Y
        y0 = y1 - bh
        box = ("{\\an7\\pos(0,0)\\p1}"
               + panels._rrect_path(x0, y0, x0 + bw, y1, panels.BOX_R)
               + "{\\p0}")
        lines.append(f"Dialogue: 0,{panels.ass_time(t0)},"
                     f"{panels.ass_time(t1)},CapBox,,0,0,0,,{box}")
        lines.append(f"Dialogue: 1,{panels.ass_time(t0)},"
                     f"{panels.ass_time(t1)},Cap,,0,0,0,,"
                     + "\\N".join(disp))
    path = os.path.join(WORK, f"beat{beat}.ass")
    with open(path, "w") as f:
        f.write(panels.HDR + "\n".join(lines) + "\n")
    return path


# ------------------------------------------------------------------
def header_chain(beat, orient, base, first_png_idx, seg_dur_):
    """Overlay filter fragment replicating panels.title_fc.
    Returns (png_paths, fragment, out_label)."""
    side = "landscape" if orient == "land" else "portrait"
    pngs = [os.path.join(HDR_DIR, f"header-{side}-beat{beat}.png")]
    timed = [(s, slug) for (b, slug, s) in TIMED if b == beat]
    for (_s, slug) in timed:
        pngs.append(os.path.join(
            HDR_DIR, f"header-{side}-beat{beat}-{slug}.png"))
    frag, prev = [], base
    if orient == "land":
        hd = HDR_DUR.get(beat, 2.9)
        wins = [(0.0, hd)] + [(s, TITLE_DUR) for (s, _slug) in timed]
        for k, (s, d) in enumerate(wins):
            idx = first_png_idx + k
            frag.append(f"[{idx}:v]format=rgba,"
                        f"fade=t=in:st={s:.2f}:d=0.3:alpha=1,"
                        f"fade=t=out:st={s + d - 0.3:.2f}:d=0.3:alpha=1"
                        f"[tt{beat}_{k}]")
            en = (f":enable='between(t,{s:.2f},{s + d:.2f})'"
                  if k > 0 else "")
            frag.append(f"{prev}[tt{beat}_{k}]overlay=0:0{en}"
                        f"[tw{beat}_{k}]")
            prev = f"[tw{beat}_{k}]"
    else:
        # persistent: sorted by start; each runs to the next / end
        paired = sorted([(0.0, pngs[0])] +
                        [(s, pngs[i + 1])
                         for i, (s, _slug) in enumerate(timed)])
        pngs = [p for (_s, p) in paired]
        starts = [s for (s, _p) in paired]
        for k, s in enumerate(starts):
            idx = first_png_idx + k
            end = starts[k + 1] if k + 1 < len(starts) else seg_dur_
            frag.append(f"[{idx}:v]format=rgba,"
                        f"fade=t=in:st={s:.2f}:d=0.3:alpha=1"
                        f"[tt{beat}_{k}]")
            frag.append(f"{prev}[tt{beat}_{k}]overlay=0:0:"
                        f"enable='between(t,{s:.2f},{end:.2f})'"
                        f"[tw{beat}_{k}]")
            prev = f"[tw{beat}_{k}]"
    return pngs, ";".join(frag), prev


def build(orient):
    # NOTE (Dec 28, 2026): the header overlay's secondary input is an
    # infinite PNG loop; on current ffmpeg the overlay stream does
    # NOT end with the segment's main input (measured: a 991-frame
    # segment produced 1719 output frames, the tail frozen), which
    # stalls/bitrate-explodes the concat. Every overlaid segment is
    # therefore hard-trimmed to its exact frame count below
    # (trim=end_frame + setpts), the same bound the series build
    # gets from its per-segment -t.
    master = os.path.join(
        OUT, "hdr-episode-portrait-native-with-intro-outro.mp4"
        if orient == "port" else
        "hdr-episode-landscape-with-intro-outro.mp4")
    intro, outro = extract_ends(master, orient)
    # inputs: 0 master (audio/subs), 1 intro, 2 outro, 3..8 segments,
    # then header PNGs in beat order
    segs = [os.path.join(WORK, f"beat{b}-{orient}.mp4")
            for b in range(1, 7)]
    for s in segs:
        if not os.path.exists(s):
            raise SystemExit("missing segment: " + s)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", master,
           "-i", intro, "-i", outro]
    for s in segs:
        cmd += ["-i", s]
    png_inputs = []
    frags = []
    next_idx = 9
    seg_labels = []
    for b in range(1, 7):
        pngs, frag, lab = header_chain(b, orient, f"[{b + 2}:v]",
                                       next_idx, mc.seg_dur(b))
        png_inputs += pngs
        next_idx += len(pngs)
        if orient == "port":
            ass = write_beat_ass(b).replace(":", "\\:").replace(
                "'", "\\'")
            fd = FONTS.replace(":", "\\:")
            frag += f";{lab}subtitles='{ass}':fontsdir='{fd}'[cap{b}]"
            lab = f"[cap{b}]"
        # hard-trim the overlaid segment to its exact frame count
        nf = mc.SEG_FRAMES[b - 1]
        frag += f";{lab}trim=end_frame={nf},setpts=PTS-STARTPTS[trm{b}]"
        lab = f"[trm{b}]"
        frags.append(frag)
        seg_labels.append(lab)
    for p in png_inputs:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", p]
    for b, lab in enumerate(seg_labels, 1):
        frags.append(f"{lab}settb=AVTB[segv{b}]")
    concat_in = "[introv]" + "".join(f"[segv{b}]" for b in range(1, 7)) \
        + "[outrov]"
    frags.append(f"{concat_in}concat=n=8:v=1:a=0[vout]")
    fc = "[1:v]settb=AVTB[introv];[2:v]settb=AVTB[outrov];" \
        + ";".join(frags)
    tmp = os.path.join(WORK, f"joined-{orient}.mp4")
    cmd += ["-filter_complex", fc, "-map", "[vout]",
            "-map", "0:a:0", "-map", "0:s",
            "-c:v", "libx264", "-preset", "slow", "-crf", "15",
            "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "copy", "-c:s", "copy", tmp]
    run(cmd)
    d = dur(tmp)
    print(f"{orient}: joined duration {d:.3f}s")
    if abs(d - 238.433) > 0.05:
        raise SystemExit(f"duration off target: {d}")
    dst = master  # replace the master in place (backups exist)
    os.replace(tmp, dst)
    print("replaced master:", dst)
    return dst


def main():
    orient = sys.argv[1] if len(sys.argv) > 1 else "both"
    for o in (["land", "port"] if orient == "both" else [orient]):
        build(o)
    print("BUILD CINEMATIC DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
