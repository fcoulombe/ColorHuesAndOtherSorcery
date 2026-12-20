#!/usr/bin/env python3
"""ASR QC for dub-pt-pt (European Portuguese, pt-PT) raw takes: faster-whisper small, pt.
Writes asr-raw.log in the dub-fr format (per-beat transcript + mean p)."""
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
BEATS = ["beat1", "beat2a", "beat2b", "beat3", "beat4", "beat5", "beat6", "beat7"]


def load_audio(path):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le",
         "-ac", "1", "-ar", "16000", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


model = WhisperModel("small", device="cpu", compute_type="int8")
lines = []
for b in BEATS:
    path = os.path.join(HERE, "raw", b + ".mp3")
    segs, info = model.transcribe(load_audio(path), language="pt", beam_size=5)
    segs = list(segs)
    text = " ".join(s.text.strip() for s in segs)
    probs = [s.avg_logprob for s in segs]
    # silencedetect: longest internal silence
    r = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "silencedetect=noise=-40dB:d=0.5", "-f", "null", "-"],
        capture_output=True, text=True)
    sil = []
    cur = None
    for ln in r.stderr.splitlines():
        if "silence_start" in ln:
            cur = float(ln.split("silence_start:")[1].strip())
        elif "silence_end" in ln and cur is not None:
            end = float(ln.split("silence_end:")[1].split("|")[0].strip())
            sil.append((cur, end - cur))
            cur = None
    longest = max((d for _, d in sil), default=0.0)
    lines.append(f"== {b} (avg_logprob={sum(probs)/max(len(probs),1):.3f}, "
                 f"longest_silence={longest:.2f}s)")
    lines.append(text)
    lines.append("")
    print(lines[-3], flush=True)
    print(text, flush=True)
lines.append("ASR_DONE")
with open(os.path.join(HERE, "asr-raw.log"), "w") as f:
    f.write("\n".join(lines))
print("WROTE asr-raw.log")
