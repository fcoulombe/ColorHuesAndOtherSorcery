#!/usr/bin/env python3
"""ASR QC for casting samples: faster-whisper small, per-language.
Usage: asr_samples_qc.py <dub-dir> <lang> <samples-dirname>
Writes asr-samples.log in the dub dir: per-sample transcript + lang prob.
Also prints durations and tempo fit vs the English reference (30.24 s
passage baseline used by the fr/es casting rounds; re-measured here)."""
import glob
import json
import os
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

DUB = os.path.abspath(sys.argv[1])
LANG = sys.argv[2]
SDIR = os.path.join(DUB, sys.argv[3])


def load_audio(path):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le",
         "-ac", "1", "-ar", "16000", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


files = sorted(glob.glob(os.path.join(SDIR, "*.mp3")))
ref = [f for f in files if "english_rueful-umbrella" in f][0]
ref_dur = dur(ref)
print(f"English reference: {os.path.basename(ref)} = {ref_dur:.3f}s")

model = WhisperModel("small", device="cpu", compute_type="int8")
lines = [f"ASR QC — {LANG} casting samples (faster-whisper small)",
         f"English reference duration: {ref_dur:.3f}s", ""]
for f in files:
    if f == ref:
        continue
    d = dur(f)
    segs, info = model.transcribe(load_audio(f), language=LANG, beam_size=5)
    segs = list(segs)
    text = " ".join(s.text.strip() for s in segs)
    lp = sum(s.avg_logprob for s in segs) / max(len(segs), 1)
    head = (f"== {os.path.basename(f)} dur={d:.2f}s fit={d / ref_dur:.3f} "
            f"lang={info.language} p={info.language_probability:.2f} "
            f"avg_logprob={lp:.3f}")
    lines += [head, text, ""]
    print(head, flush=True)
    print(text, flush=True)
lines.append("ASR_DONE")
with open(os.path.join(DUB, "asr-samples.log"), "w") as fh:
    fh.write("\n".join(lines))
print("WROTE", os.path.join(DUB, "asr-samples.log"))
