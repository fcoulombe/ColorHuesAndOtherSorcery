#!/usr/bin/env python3
"""Dec 20, 2026 post-publish ending fix for Episode 21 (Episode A).

Replaces beat 4's final sentence — the recorded OpenEXR handoff
("It opens the next part of this series, and its name is Open E X R.",
ASR 66.36-71.26 s in the published take) — with one new Rueful
Umbrella take of the HDR section close ("The H D R story ends with
the number itself: light, stored as light.", splice-work/
a-beat4-hdr-close.mp3, ASR-verified word-for-word).

Established single-sentence splice method: work in PCM (48 kHz
mono float), speech-RMS gain match of the new take against the
sentence it replaces, 5 ms crossfade at the join. The join sits in
the inter-sentence pause: the head keeps 0.45 s of the original
0.72 s pause after "...film studio." (speech end 65.64 s, ASR) and
the new take is trimmed to start 0.27 s before its speech onset,
so the rebuilt pause measures the same 0.72 s. The new take's
trailing tail is trimmed to speech end + 0.20 s (the published
take kept 0.18 s after its last word).
"""
import subprocess
import numpy as np

SR = 48000
HERE = "."
OLD = f"{HERE}/audio-umbrella/beat4.mp3"
NEW = f"{HERE}/splice-work/a-beat4-hdr-close.mp3"
OUT_MP3 = f"{HERE}/splice-work/beat4-new2.mp3"

# ASR anchors (faster-whisper small, word timestamps)
S10_END = 65.64        # "...film studio." speech end, old take
S11_START, S11_END = 66.36, 71.26   # replaced sentence, old take
NEW_SPEECH_END = 5.56  # new take's last word end (ASR)
HEAD_PAUSE = 0.45      # pause kept in the head
TAIL_LEAD = 0.27       # pause kept ahead of the new take's onset
TAIL_KEEP = 0.20       # tail kept after the new take's last word
XFADE = int(0.005 * SR)  # 5 ms


def decode(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le",
         "-ac", "1", "-ar", str(SR), "-"],
        capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def energy_onset(x, thresh_db=-42.0, frame=480):
    """First frame (10 ms) whose RMS exceeds thresh_db, sustained
    for 3 frames; returns seconds."""
    thr = 10 ** (thresh_db / 20.0)
    n = len(x) // frame
    rms = np.sqrt(np.mean(x[:n * frame].reshape(n, frame) ** 2, axis=1))
    for i in range(n - 2):
        if rms[i] > thr and rms[i + 1] > thr and rms[i + 2] > thr:
            return i * frame / SR
    return 0.0


def speech_rms(x, a, b):
    seg = x[int(a * SR):int(b * SR)]
    return float(np.sqrt(np.mean(seg ** 2)))


old = decode(OLD)
new = decode(NEW)
print(f"old take {len(old)/SR:.3f}s   new take {len(new)/SR:.3f}s")

on = energy_onset(new)
print(f"new take energy onset: {on:.3f}s")

rms_old = speech_rms(old, S11_START, S11_END)
rms_new = speech_rms(new, on, NEW_SPEECH_END)
gain = rms_old / rms_new
print(f"speech RMS old s11 {rms_old:.5f}  new {rms_new:.5f}  "
      f"gain {gain:.3f} ({20*np.log10(gain):+.2f} dB)")
assert 0.4 < gain < 2.5, "gain out of sane range"

head = old[:int((S10_END + HEAD_PAUSE) * SR)]
t0 = max(0.0, on - TAIL_LEAD)
t1 = min(len(new) / SR, NEW_SPEECH_END + TAIL_KEEP)
tail = new[int(t0 * SR):int(t1 * SR)] * gain

out = np.concatenate([head[:-XFADE],
                      head[-XFADE:] * np.linspace(1, 0, XFADE)
                      + tail[:XFADE] * np.linspace(0, 1, XFADE),
                      tail[XFADE:]])
print(f"spliced duration {len(out)/SR:.3f}s "
      f"(was {len(old)/SR:.3f}s)")

# join sanity: RMS in 100 ms windows straddling the join, and the
# largest sample-to-sample step within +-50 ms of it vs the take's
# speech-typical step.
j = len(head)
for a in range(j - int(0.3 * SR), j + int(0.3 * SR), int(0.1 * SR)):
    seg = out[a:a + int(0.1 * SR)]
    print(f"  window {a/SR:7.3f}s  RMS {np.sqrt(np.mean(seg**2)):.5f}")
win = out[j - int(0.05 * SR):j + int(0.05 * SR)]
print(f"  max |step| near join {np.max(np.abs(np.diff(win))):.4f} "
      f"(peak {np.max(np.abs(out)):.4f})")

raw = out.astype(np.float32).tobytes()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le",
                "-ar", str(SR), "-ac", "1", "-i", "-",
                "-c:a", "libmp3lame", "-b:a", "160k", OUT_MP3],
               input=raw, check=True)
print("wrote", OUT_MP3)
