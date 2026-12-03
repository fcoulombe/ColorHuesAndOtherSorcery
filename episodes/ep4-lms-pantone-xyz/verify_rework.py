#!/usr/bin/env python3
"""Post-build verification for Ep4 rework: durations, channels, volume
windows, frame grabs. Run after finish_build.py completes."""
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
STEM = "ep4-lms-pantone-xyz-episode"
FILES = [f"{STEM}-landscape.mp4", f"{STEM}-landscape-with-intro.mp4",
         f"{STEM}-landscape-with-intro-outro.mp4",
         f"{STEM}-portrait-native.mp4",
         f"{STEM}-portrait-native-with-intro.mp4",
         f"{STEM}-portrait-native-with-intro-outro.mp4"]


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-show_entries",
                        "stream=codec_type,channels", "-of", "json", p],
                       capture_output=True, text=True)
    d = json.loads(r.stdout)
    dur_v = dur_a = None
    chans = []
    for s in d["streams"]:
        if s["codec_type"] == "audio":
            chans.append(s.get("channels"))
    return float(d["format"]["duration"]), chans


def stream_dur(p, kind):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams",
                        "v:0" if kind == "v" else "a:0", "-show_entries",
                        "stream=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


for f in FILES:
    p = os.path.join(OUT, f)
    fd, chans = probe(p)
    print(f"{f}: format={fd:.3f} video={stream_dur(p, 'v'):.3f} "
          f"audio={stream_dur(p, 'a'):.3f} channels={chans}")

# volume windows on the with-intro-outro landscape (20 s windows)
p = os.path.join(OUT, f"{STEM}-landscape-with-intro-outro.mp4")
total = probe(p)[0]
print(f"volume windows (total {total:.1f}s):")
t = 0.0
while t < total:
    r = subprocess.run(["ffmpeg", "-v", "info", "-ss", str(t), "-t", "20",
                        "-i", p, "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    mean = [ln for ln in r.stderr.splitlines() if "mean_volume" in ln]
    print(f"  {t:6.1f}-{min(t + 20, total):6.1f}s  {mean[0].split('] ')[-1] if mean else '?'}")
    t += 20

# frame grabs: beats in both orientations + animation pairs in beats 1/4
segs = json.load(open(os.path.join(OUT, "seg_durs.json")))
offs, acc = {}, 0.0
for i in range(1, 7):
    offs[i] = acc
    acc += segs[str(i)]
os.makedirs(os.path.join(HERE, "verify"), exist_ok=True)
land = os.path.join(OUT, f"{STEM}-landscape.mp4")
port = os.path.join(OUT, f"{STEM}-portrait-native.mp4")
grabs = [("land-b1-a", land, offs[1] + 4), ("land-b1-b", land, offs[1] + 9),
         ("land-b2-cvd", land, offs[2] + 20), ("land-b3", land, offs[3] + 8),
         ("land-b4-a", land, offs[4] + 4), ("land-b4-b", land, offs[4] + 9),
         ("land-b4-flaw", land, offs[4] + 16), ("land-b5", land, offs[5] + 6),
         ("land-b6-recap", land, offs[6] + 16),
         ("port-b1", port, offs[1] + 6), ("port-b2-cvd", port, offs[2] + 20),
         ("port-b3", port, offs[3] + 8), ("port-b6-recap", port, offs[6] + 16)]
for name, src, ts in grabs:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", src,
                    "-frames:v", "1", os.path.join(HERE, "verify", name + ".png")],
                   check=True)
    print("grab", name, f"@{ts:.1f}s")
print("VERIFY DONE")
