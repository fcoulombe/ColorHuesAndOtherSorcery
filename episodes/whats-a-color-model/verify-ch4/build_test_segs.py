#!/usr/bin/env python3
"""Test-render ch4 through Ep2's REAL build chains (Nov 28, 2026).

Replicates build_umbrella.py's segment encode for chapter 4 only
(generic path: clip passed through at fps=30 since the new clip is
exactly segment length; narration atempo 0.92 + the loudnorm fallback
chain — the full measured loudnorm differs only in gain, not in any
visual), then the real overlays.apply_land / portrait composite /
overlays.apply_port. Outputs stay in verify-ch4/ so the build cache in
out/ is never polluted.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
sys.path.insert(0, EP)
import overlays  # noqa: E402

OUTD = HERE
ATEMPO = 0.92
COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


ch = 4
clip = os.path.join(EP, "clips", f"ch{ch}.mp4")
audio = os.path.join(EP, "audio-umbrella", f"ch{ch}.mp3")
d = dur(audio) / ATEMPO
seg = os.path.join(OUTD, f"test-seg{ch}.mp4")
run(["ffmpeg", "-y", "-i", clip, "-i", audio,
     "-filter_complex",
     f"[0:v]fps=30[v];[1:a]atempo={ATEMPO},{COMP},"
     "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]",
     "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", seg])
segr = os.path.join(OUTD, f"test-seg{ch}r.mp4")
overlays.apply_land(seg, segr, ch - 1)
fontsdir = os.path.abspath(os.path.join(
    EP, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
ass = os.path.join(EP, "panels", f"ch{ch}.ass").replace(":", "\\:")
pseg = os.path.join(OUTD, f"test-pseg{ch}.mp4")
run(["ffmpeg", "-y", "-i", seg,
     "-filter_complex",
     "[0:v]split[a][b];"
     "[a]scale=720:1280:force_original_aspect_ratio=increase,"
     "crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];"
     "[b]scale=720:405[fg];[bg][fg]overlay=0:437[v1];"
     f"[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v]",
     "-map", "[v]", "-map", "0:a", "-t", f"{d:.3f}",
     "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", pseg])
print(f"ch{ch}: seg {dur(seg):.3f}s pseg {dur(pseg):.3f}s (target {d:.3f}s)")
try:
    psegr = os.path.join(OUTD, f"test-pseg{ch}r.mp4")
    overlays.apply_port(pseg, psegr, ch - 1)
    print(f"apply_port OK: {dur(psegr):.3f}s")
except Exception as e:
    print(f"apply_port FAILED (known external overlays.py bug): {e}")
print("test segments done")
