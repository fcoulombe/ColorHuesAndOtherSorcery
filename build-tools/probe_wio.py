#!/usr/bin/env python3
"""Probe finished with-intro-outro files for the Ep4 join defect
(Nov 28, 2026): in the broken file the audio re-encode's timestamps
collapsed mid-file -- 1,853 consecutive AAC packets carried ~zero
duration, so a timestamp-honouring player (QuickTime) hits a wall of
clicks/pops ~39.5 s in and the narration jumps ahead of the picture,
while sequential decoders (YouTube/VLC) play it fine and hide it.

A file is flagged when either:
  - |video stream duration - audio stream duration| > 1.0 s, or
  - a run of > 50 consecutive audio packets has duration < 1 ms.

Usage: python3 probe_wio.py <folder> [<folder> ...]
Scans every *-with-intro-outro.mp4 under each folder (recursive).
Exit code 0 when all files pass, 1 when any file is flagged.
"""
import glob
import json
import os
import subprocess
import sys


def probe(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,duration", "-of", "json", path],
        stderr=subprocess.DEVNULL)
    streams = json.loads(out)["streams"]
    dv = float([s for s in streams if s["codec_type"] == "video"][0]["duration"])
    da = float([s for s in streams if s["codec_type"] == "audio"][0]["duration"])
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "packet=duration_time", "-of", "json", path],
        stderr=subprocess.DEVNULL)
    run = maxrun = 0
    for p in json.loads(out)["packets"]:
        if float(p["duration_time"]) < 0.001:
            run += 1
            maxrun = max(maxrun, run)
        else:
            run = 0
    return dv, da, maxrun


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    files = []
    for root in sys.argv[1:]:
        files += glob.glob(os.path.join(root, "**", "*with-intro-outro.mp4"),
                           recursive=True)
    bad = 0
    for f in sorted(files):
        try:
            dv, da, maxrun = probe(f)
        except Exception as e:
            print(f"PROBE-FAIL {f}: {e}")
            bad += 1
            continue
        flag = abs(dv - da) > 1.0 or maxrun > 50
        bad += flag
        print(f"{'BROKEN ' if flag else 'ok     '}{f}: "
              f"video={dv:.2f}s audio={da:.2f}s diff={dv - da:+.2f}s "
              f"max zero-dur run={maxrun}")
    print(f"\n{len(files)} files, {bad} broken")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
