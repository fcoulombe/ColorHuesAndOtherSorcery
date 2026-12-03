#!/usr/bin/env python3
"""Dub candidate C — King Tubby spaciousness.

One 3-note motif (A - C - E) on melodica through a long dotted-eighth
tape echo, answered by its mirror. Drama comes from drop-outs: full band,
then bass+echo only, then near-silence with the echo tail talking.
68 BPM, 6 bars, mostly Am with an F bar for the one harmonic lift.
Bass at the tamed v4.1 level. Output: /tmp/dub-candidate-c.wav
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 68.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 6
dur = NBARS * bar + 2.6
N = int(sr * dur)
rng = np.random.default_rng(59)
bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); mel = np.zeros(N); perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

# --- the motif ---
A4, C5, E5, A5 = 69, 72, 76, 81
MOTIF = [
    # bar 1: motif up, full band
    (0, 0.0, A4, 0.75), (0, 0.75, C5, 0.75), (0, 1.5, E5, 1.5),
    # bar 2: mirror down; band drops for the last 2 beats (echo talks)
    (1, 0.0, E5, 0.75), (1, 0.75, C5, 0.75), (1, 1.5, A4, 1.0),
    # bar 4 (F): motif up, an octave shimmer on the last note
    (3, 0.0, A4, 0.75), (3, 0.75, C5, 0.75), (3, 1.5, E5, 1.5),
    # bar 5: motif up high, sparse
    (4, 0.0, A5, 1.0), (4, 2.0, E5, 1.5),
    # bar 6: final motif, everything else drops, echo tail ends the track
    (5, 0.0, A4, 0.75), (5, 0.75, C5, 0.75), (5, 1.5, E5, 2.0),
]


def mel_note(midi, start, length):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    settle = 1 + rng.uniform(-0.012, 0.009) * np.exp(-tt / 0.10)
    vdepth = 0.007 * np.clip((tt - 0.3) / 0.6, 0, 1)
    vib = 1 + vdepth * np.sin(2 * np.pi * 5.05 * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vib) / sr
    sig = (np.sin(ph) + 0.44 * np.sin(2 * ph) + 0.24 * np.sin(3 * ph)
           + 0.12 * np.sin(4 * ph) + 0.05 * np.sin(5 * ph))
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.09 * bp * np.exp(-tt * 9)
    atk = np.minimum(1, tt / 0.05)
    rel = np.exp(-np.maximum(0, tt - (length - 0.3)) / 0.13)
    put(mel, start, 0.40 * sig * atk * np.minimum(1, rel + 0.08))


for (b, off, m, ln) in MOTIF:
    mel_note(m, b * bar + off * beat, ln * beat)

# --- bass (tamed recipe); rests in bars 3 and 6 ---
A1, E2, F1, C2 = 55.0, 82.41, 43.65, 65.41
CH = [("Am", A1, E2), ("Am", A1, E2), ("Am", A1, E2), ("F", F1, C2), ("Am", A1, E2), ("Am", A1, E2)]


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr); tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.014) * (0.58 + 0.30 * np.exp(-tt * 2.4))
    put(bass, start, vol * sig * e)


for b, (name, r, f5) in enumerate(CH):
    if b == 5:
        continue  # final bar: no bass, echo only
    bs = b * bar
    bass_note(r, bs, 1.3 * beat, 0.95 * vel())
    if b != 2:  # bar 3: root only, deep space
        bass_note(f5, bs + 2.0 * beat, 0.8 * beat, 0.8 * vel())
        bass_note(r * 2, bs + 3.0 * beat, 0.45 * beat, 0.6 * vel())

# --- drums: full in 1, dropped in 2 (2nd half), 3 (all), back in 4-5 ---


def kick(start, vol=0.85):
    n = int(0.3 * sr); tt = np.arange(n) / sr
    fq = 120 * np.exp(-tt * 19) + 43
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 8.5))


def stick(start, vol=0.5):
    n = int(0.11 * sr); tt = np.arange(n) / sr
    put(drm, start, vol * (np.sin(2 * np.pi * 1670 * tt) + 0.7 * np.sin(2 * np.pi * 2380 * tt)) * np.exp(-tt * 58))


def hat(start, vol=0.1):
    n = int(0.05 * sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    put(drm, start, vol * hp * np.exp(-np.arange(n) / sr * 75))


def shaker(start, vol=0.045):
    n = int(0.09 * sr)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise])) - np.concatenate([np.diff(noise), [0]]) * 0.4
    put(perc, start, vol * bp * np.sin(np.pi * np.arange(n) / n) ** 1.5)


FULL = [0, 3, 4]
for b in FULL:
    bs = b * bar
    kick(bs + 2 * beat + 0.006, 0.9 * vel()); stick(bs + 2 * beat - 0.003, 0.5 * vel())
    kick(bs + 3.5 * beat, 0.36 * vel(0.7, 1.0))
    for k in range(8):
        hat(bs + k * beat / 2, (0.11 if k % 2 == 0 else 0.08) * vel(0.75, 1.1))
    for k in range(16):
        shaker(bs + k * beat / 4, 0.045 * (1.0 if k % 4 == 0 else 0.55) * vel(0.7, 1.15))
# bar 2: drums only for the first half, then the drop
bs = 1 * bar
kick(bs + 2 * beat + 0.006, 0.0)  # (drop is total: nothing)
for k in range(4):
    hat(bs + k * beat / 2, 0.10 * vel(0.75, 1.1))
# bar 4 entry fill: three sticks climbing into the F bar
for j, off in enumerate([3.5, 3.75, 3.9]):
    stick(2 * bar + off * beat + bar, 0.3 + 0.08 * j)

# --- a single skank chop per full bar, nothing more ---
VOIC = {"Am": [220.0, 261.63, 329.63], "F": [174.61, 220.0, 261.63]}


def piano(start, freqs, vol=0.14):
    n = int(0.26 * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        for h, g in [(1, 1.0), (2, 0.5), (3, 0.24), (4, 0.11)]:
            sig += g * np.sin(2 * np.pi * f * h * (1 + 0.0006 * h) * tt) * np.exp(-tt * (7 + 2 * h))
    put(keys, start, vol * sig * np.minimum(1, tt / 0.004))


for b in FULL:
    piano(b * bar + 1 * beat, VOIC[CH[b][0]], 0.15 * vel(0.8, 1.1))
    piano(b * bar + 3 * beat, VOIC[CH[b][0]], 0.15 * vel(0.8, 1.1))

# --- mix: the echo is the star ---


def tape_echo(src, delay_s, fb=0.52, wet=0.62):
    d = int(delay_s * sr); outb = np.zeros(N); acc = src.copy(); g, shift = fb, d
    while g > 0.03 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg)); s = 0.0; a = 0.36
        for i, x in enumerate(seg):
            s += a * (x - s); dark[i] = s
        outb[shift:] += g * dark
        acc = np.zeros(N); acc[shift:] += g * dark
        g *= fb; shift += d
    return outb * wet


mel_echo = tape_echo(mel, 0.75 * beat, 0.52, 0.62)
stick_echo = tape_echo(drm, 0.75 * beat, 0.3, 0.2)
room = np.zeros(N)
for dl, g in [(0.043, 0.14), (0.079, 0.10), (0.137, 0.07), (0.21, 0.05)]:
    d = int(dl * sr); room[d:] += g * (mel[:-d] + 0.5 * keys[:-d])
_hp = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (bass[_i] - _s); _hp[_i] = bass[_i] - _s
bass = _hp
mix = (0.64 * bass + 0.9 * drm + 0.85 * keys + 0.95 * mel + 0.7 * mel_echo
       + stick_echo + 0.9 * perc + room)
alpha = 0.5; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s); lp[i] = s
mix = np.tanh(lp * 1.3)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.04)
mix *= np.minimum(1, np.clip((dur - t) / 2.2, 0, 1) * 1.35)
mix = mix / np.max(np.abs(mix)) * 0.88
w = wave.open("/tmp/dub-candidate-c.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
print("candidate C written", round(dur, 2), "s", os.path.getsize("/tmp/dub-candidate-c.wav"), "bytes")
