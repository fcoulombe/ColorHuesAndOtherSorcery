#!/usr/bin/env python3
"""Verify one episode's 6 output cuts.

Usage: python3 umbrella_verify.py <episode_dir>
For every MP4 in out/ (excluding joinparts): checks video vs audio
stream durations agree (<0.15 s), audio is stereo 48 kHz, and computes
RMS per 5 s window of the audio track, reporting the quietest window
outside the first/last 3 s (sting fade-in / outro fade-out zones).
Prints one line per file: OK or FAIL with details.
"""
import json
import os
import subprocess
import sys

import numpy as np


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,channels,sample_rate,duration",
         "-of", "json", path], capture_output=True, text=True)
    streams = json.loads(out.stdout)["streams"]
    v = next(s for s in streams if s["codec_type"] == "video")
    a = next(s for s in streams if s["codec_type"] == "audio")
    return v, a


def window_rms(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-map", "0:a",
         "-ac", "1", "-ar", "8000", "-f", "f32le", "-"],
        capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    win = 5 * 8000
    rms = []
    for i in range(0, len(x) - win + 1, win):
        seg = x[i:i + win]
        rms.append(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9))
    return rms


def main():
    ep = os.path.abspath(sys.argv[1])
    out = os.path.join(ep, "out")
    files = sorted(f for f in os.listdir(out)
                   if f.endswith(".mp4") and "with-intro" in f or
                   (f.endswith(".mp4") and "with-intro" not in f))
    files = sorted(f for f in os.listdir(out) if f.endswith(".mp4"))
    assert len(files) == 6, f"expected 6 cuts, found {len(files)}: {files}"
    all_ok = True
    for f in files:
        p = os.path.join(out, f)
        v, a = probe(p)
        dv, da = float(v["duration"]), float(a["duration"])
        problems = []
        if abs(dv - da) > 0.15:
            problems.append(f"v/a duration mismatch {dv:.2f} vs {da:.2f}")
        if int(a["channels"]) != 2 or int(a["sample_rate"]) != 48000:
            problems.append(f"audio {a['channels']}ch {a['sample_rate']}Hz")
        rms = window_rms(p)
        core = rms[1:-1] if len(rms) > 4 else rms
        quiet = min(core) if core else -99.0
        if quiet < -48:
            problems.append(f"quiet window {quiet:.1f} dBFS")
        status = "OK  " if not problems else "FAIL"
        if problems:
            all_ok = False
        print(f"{status} {f}: dur {dv:.2f}s, quietest core window "
              f"{quiet:.1f} dBFS" + ("; " + "; ".join(problems) if problems else ""))
    print("VERIFY", "ALL OK" if all_ok else "FAILURES PRESENT", ep)


if __name__ == "__main__":
    main()
