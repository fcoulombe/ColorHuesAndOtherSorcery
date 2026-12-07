#!/usr/bin/env python3
"""Build Episode 18 (Rueful Umbrella narration) — What is HDR10 and
HDR10+?

Same pipeline shape as the other episodes' umbrella builds: per-beat
segments (landscape + portrait) with the episode's intro/outro cards,
then plain cuts assembled from the segments. Narration speed-fit
0.92, loudness-normalised to -16 LUFS with a gentle compressor so
the voice sits at a consistent level.

Portrait segments take their VIDEO from the native portrait clips
and their AUDIO from the finished landscape segment (the ep15-hdr
arrangement): the landscape pass already loudnorm'd and compressed
the narration, so the portrait pass only re-syncs it (aresample
async, pts reset, trim, pad) — no second loudnorm.

TWO TIMESTAMP FIXES (from ep9-lut, applied here from the start):
(1) The loudnorm filter resamples to 192 kHz internally and can
leave the audio stream's start_time offset by a few ms against the
video; the finished segment then concatenates with a small A/V
offset. Fix: after loudnorm, resample back to 48 kHz with
aresample=async=1 AND reset both streams' timestamps
(asetpts/vsetpts) so both start at exactly 0.
(2) AAC encoding drops a few ms of tail (encoder delay/priming on
short segments); with pad-at-the-front that loss lands on the
narration tail. Fix: give the FILTER GRAPH extra audio tail
(headroom) AND give the MUXER a matching -t so the stored duration
keeps the padded tail instead of the graph's headroom being cut by
an early EOF (double apad pattern)."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels

FF = "ffmpeg"
W, H = 1280, 720
PW, PH = 720, 1280
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
FB = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
FR = os.path.join(FONT_DIR, "DejaVuSans.ttf")
TITLE = panels.TITLES
TAIL_PAD = panels.TAIL_PAD
EP_LABEL = ""
EP_TITLE = "What is HDR10 and HDR10+?"
INTRO_DUR = 10.0
OUTRO_DUR = 6.0

def run(cmd):
    print("+", " ".join(str(c) for c in cmd[:6]), "...", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:])
        raise SystemExit(f"command failed: {cmd[0]}")
    return r

def probe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)

def mix(a, b, u):
    u = clamp(u)
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))

def segments(beat):
    """(raw_mp3, fitted_seconds) for a beat's umbrella take."""
    mp3 = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    return mp3, probe_dur(mp3) / panels.SPEED

# Landscape header: brief — in at the beat's start, out at +2.6s.
SEG_HDR_FILTER = (
    "[0:v]format=rgba[base];"
    "[1:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,"
    "fade=t=out:st={out:.2f}:d=0.5:alpha=1[hdr];"
    "[base][hdr]overlay=0:0[vv]"
)

def portrait_header_png(beat):
    """Portrait title banner for one beat: a translucent dark band
    with the beat title in white bold, drawn at the frame's top
    (below the caption-safe top margin used by the series)."""
    from PIL import Image, ImageDraw, ImageFont
    path = os.path.join(HERE, "headers", f"portrait-beat{beat}.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    title = TITLE[beat - 1]
    size = 40
    while size > 20:
        f = ImageFont.truetype(FB, size)
        if dr.textlength(title, font=f) <= PW - 144:
            break
        size -= 2
    tw_ = dr.textlength(title, font=f)
    x0 = (PW - tw_) / 2
    dr.rounded_rectangle([x0 - 26, 84, x0 + tw_ + 26, 84 + size + 40],
                         14, fill=(10, 10, 14, 205))
    dr.text((x0, 104), title, font=f, fill=(255, 255, 255, 255))
    img.save(path)
    return path

def portrait_header_filter(beat):
    """ffmpeg filter: banner fades IN at the beat start and then
    STAYS for the whole segment (portrait rule: the subsection
    title persists)."""
    return (
        "[0:v]format=rgba[base];"
        "[1:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1[hdr];"
        "[base][hdr]overlay=0:0[vv]"
    )

def header_png(beat):
    """Landscape beat-title header (top-left, white bold on a dark
    chip) — the landscape header for the brief SEG_HDR_FILTER."""
    from PIL import Image, ImageDraw, ImageFont
    path = os.path.join(HERE, "headers", f"beat{beat}.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    title = TITLE[beat - 1]
    f = ImageFont.truetype(FB, 34)
    tw_ = dr.textlength(title, font=f)
    dr.rounded_rectangle([36, 30, 36 + tw_ + 36, 30 + 58], 12,
                         fill=(10, 10, 14, 205))
    dr.text((54, 41), title, font=f, fill=(255, 255, 255, 255))
    img.save(path)
    return path

def assemble_plain(seg_paths, out_path, tmpdir):
    """Concatenate segments into a plain cut by DECODING them (not
    stream-copy): re-encoding through the concat filter keeps each
    segment's audio priming compensation intact, so beat joins land
    exactly on the segment boundaries (the ep11/ep12 lesson)."""
    os.makedirs(tmpdir, exist_ok=True)
    inputs = []
    for p in seg_paths:
        inputs += ["-i", p]
    n = len(seg_paths)
    fc = "".join(f"[{i}:v][{i}:a]" for i in range(n)) + \
        f"concat=n={n}:v=1:a=1[v][a]"
    run([FF, "-y", *inputs, "-filter_complex", fc, "-map", "[v]",
         "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac",
         "-b:a", "160k", "-ar", "48000", out_path])

def build_segment(beat):
    mp3, dur = segments(beat)
    pad = TAIL_PAD.get(beat, 0.0)
    total = dur + pad
    clip = os.path.join(HERE, "clips", f"beat{beat}.mp4")
    out = os.path.join(HERE, "clips", f"seg{beat}.mp4")
    if os.path.exists(out) and abs(probe_dur(out) - total) < 0.30:
        print(f"seg{beat}: cached ({total:.2f}s)")
        return out, total
    hdr = header_png(beat)
    fc = SEG_HDR_FILTER.format(out=2.6)
    # The clip is exactly the fitted length; if a clip ever comes in
    # short, loop it to fill the segment (defensive; the episode's
    # clips are rendered at fitted length).
    run([FF, "-y", "-stream_loop", "-1", "-i", clip, "-loop", "1", "-i", hdr,
         "-i", mp3, "-filter_complex",
         fc +
         f";[2:a]atempo={panels.SPEED},aresample=48000,"
         f"loudnorm=I=-16:TP=-1.5:LRA=11,"
         f"acompressor=threshold=0.5:ratio=2:attack=20:release=250,"
         f"aresample=48000:async=1,asetpts=N/SR/TB,"
         f"apad=whole_dur={total + 0.35:.3f}[a]",
         "-map", "[vv]", "-map", "[a]",
         "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
         "-ar", "48000", out])
    got = probe_dur(out)
    print(f"seg{beat}: {got:.2f}s (target {total:.2f})")
    return out, total

def build_portrait_segment(beat, landscape_seg):
    """Portrait segment: native portrait clip for video, the
    landscape segment for audio (already loudnorm'd there)."""
    mp3, dur = segments(beat)
    pad = TAIL_PAD.get(beat, 0.0)
    total = dur + pad
    clip = os.path.join(HERE, "clips", "portrait", f"beat{beat}.mp4")
    out = os.path.join(HERE, "clips", f"pseg{beat}.mp4")
    if os.path.exists(out) and abs(probe_dur(out) - total) < 0.30:
        print(f"pseg{beat}: cached ({total:.2f}s)")
        return out, total
    hdr = portrait_header_png(beat)
    fc = portrait_header_filter(beat)
    run([FF, "-y", "-stream_loop", "-1", "-i", clip, "-loop", "1", "-i", hdr,
         "-i", landscape_seg, "-filter_complex",
         fc +
         f";[2:a]aresample=48000:async=1,asetpts=N/SR/TB,"
         f"atrim=0:{total:.3f},apad=whole_dur={total:.3f}[a]",
         "-map", "[vv]", "-map", "[a]",
         "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
         "-ar", "48000", out])
    got = probe_dur(out)
    print(f"pseg{beat}: {got:.2f}s (target {total:.2f})")
    return out, total

def main():
    """Build the segments and the two PLAIN cuts (beat segments
    only). The intro card and the outro are added by
    join_umbrella.py, which discovers the plains by their
    *-landscape.mp4 / *-portrait-native.mp4 names."""
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    segs, total = [], 0.0
    for b in range(1, len(TITLE) + 1):
        s, d = build_segment(b)
        segs.append(s)
        total += d
    plain = os.path.join(HERE, "out", "ep18-hdr10-hdr10plus-landscape.mp4")
    assemble_plain(segs, plain, os.path.join(HERE, "clips", "join-tmp"))
    got = probe_dur(plain)
    print(f"plain landscape: {got:.2f}s (segments sum {total:.2f})")
    psegs = []
    for b in range(1, len(TITLE) + 1):
        s, d = build_portrait_segment(b, segs[b - 1])
        psegs.append(s)
    pplain = os.path.join(HERE, "out",
                          "ep18-hdr10-hdr10plus-portrait-native.mp4")
    assemble_plain(psegs, pplain, os.path.join(HERE, "clips", "join-tmp-p"))
    got = probe_dur(pplain)
    print(f"plain portrait: {got:.2f}s")

if __name__ == "__main__":
    main()
