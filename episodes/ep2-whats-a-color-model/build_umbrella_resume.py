#!/usr/bin/env python3
"""Resume for build_umbrella.py after external SIGTERM killed it during
portrait overlays (landscape plain cut + all portrait raw segments were
already complete). Completes ONLY the remaining steps of build_umbrella.py,
using the same functions/logic:
  - overlays.apply_port for ch5 (pseg5r was corrupt: moov atom missing)
    and ch6 (pseg6r was still the old Helio version)
  - concat pseg1r..pseg6r -> whats-a-color-model-portrait-native.mp4
Title-card regeneration from build.py is skipped: title-*.mp4 are
narration-independent and already on disk from the delivered build.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import overlays  # noqa: E402

OUT = os.path.join(HERE, "out")
PSEG = os.path.join(OUT, "pseg")


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


for ch in (5, 6):
    overlays.apply_port(os.path.join(PSEG, f"pseg{ch}.mp4"),
                        os.path.join(PSEG, f"pseg{ch}r.mp4"), ch - 1)
    print(f"portrait overlay ch{ch} done", dur(os.path.join(PSEG, f"pseg{ch}r.mp4")), flush=True)

with open(os.path.join(OUT, "pconcat.txt"), "w") as f:
    for ch in range(1, 7):
        f.write(f"file '{PSEG}/pseg{ch}r.mp4'\n")
port = os.path.join(OUT, "whats-a-color-model-portrait-native.mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
     os.path.join(OUT, "pconcat.txt"), "-c", "copy", port])
print("portrait done", dur(port), flush=True)
print("UMBRELLA PLAIN DONE (resume)")
