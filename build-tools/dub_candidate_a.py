#!/usr/bin/env python3
"""Dub candidate A — melodica-led roots, NEW simpler folk-like tune.

Fewer notes, longer holds, more space than v4. 72 BPM, 6 bars:
Am - F - G - Am - Am - Am. Melody walks in alone with the bass in bar 1;
one-drop and skank join from bar 2/3. Bass at the tamed v4.1 level
(high-pass ~38 Hz, short notes, -4.5 dB vs v4).
Output: /tmp/dub-candidate-a.wav
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 72.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 6
dur = NBARS * bar + 1.8
N = int(sr * dur)
rng = np.random.default_rng(31)
bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); mel = np.zeros(N); perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

# --- melody: (bar, beat, midi, len_beats, rubato_sec) ---
A4, B4, C5, D5, E5, F5 = 69, 71, 72, 74, 76, 77
MEL = [
    (0, 0.0, A4, 2.0, 0.00), (0, 2.0, C5, 1.0, -0.01), (0, 3.0, E5, 1.0, 0.00),
    (1, 0.0, F5, 2.0, 0.02), (1, 2.0, E5, 1.0, 0.00), (1, 3.0, D5, 1.0, 0.01),
    (2, 0.0, D5, 2.0, 0.01), (2, 2.0, B4, 2.0, 0.02),
    (3, 0.0, A4, 4.0, 0.03),
    (4, 0.0, A4, 2.0, 0.00), (4, 2.0, C5, 1.0, -0.01), (4, 3.0, E5, 1.0, 0.00),
    (5, 0.0, D5, 1.0, 0.01), (5, 1.0, C5, 1.0, 0.00), (5, 2.0, A4, 2.0, 0.03),
]


def mel_note(midi, start, length):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    off0 = rng.uniform(-0.012, 0.009)
    settle = 1 + off0 * np.exp(-tt / 0.10)
    vdepth = 0.007 * np.clip((tt - 0.35) / 0.7, 0, 1)
    vib = 1 + vdepth * np.sin(2 * np.pi * 5.0 * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vib) / sr
    sig = (np.sin(ph) + 0.44 * np.sin(2 * ph) + 0.24 * np.sin(3 * ph)
           + 0.12 * np.sin(4 * ph) + 0.05 * np.sin(5 * ph))
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.09 * bp * np.exp(-tt * 9) + 0.02 * bp
    atk = np.minimum(1, tt / 0.055)
    rel = np.exp(-np.maximum(0, tt - (length - 0.32)) / 0.14)
    env = atk * np.minimum(1, rel + 0.08) * (0.92 + 0.08 * np.sin(np.pi * np.clip(tt / length, 0, 1)))
    put(mel, start, 0.38 * sig * env)


for (b, off, m, ln, rub) in MEL:
    mel_note(m, b * bar + off * beat + rub, ln * beat)

# --- bass (tamed recipe) ---
A1, E2, F1, C2, G1, D2 = 55.0, 82.41, 43.65, 65.41, 49.0, 73.42
CH = [("Am", A1, E2), ("F", F1, C2), ("G", G1, D2), ("Am", A1, E2), ("Am", A1, E2), ("Am", A1, E2)]


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr); tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.014) * (0.58 + 0.30 * np.exp(-tt * 2.4))
    put(bass, start, vol * sig * e)


for b, (name, r, f5) in enumerate(CH):
    bs = b * bar
    bass_note(r, bs, 1.3 * beat, 0.95 * vel())
    bass_note(f5, bs + 2.0 * beat, 0.8 * beat, 0.8 * vel())
    if b not in (3, 5):
        bass_note(r * 2, bs + 3.0 * beat, 0.5 * beat, 0.65 * vel())

# --- drums: soft one-drop from bar 2 ---


def kick(start, vol=0.8):
    n = int(0.3 * sr); tt = np.arange(n) / sr
    fq = 118 * np.exp(-tt * 19) + 43
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 8.5))


def stick(start, vol=0.45):
    n = int(0.11 * sr); tt = np.arange(n) / sr
    put(drm, start, vol * (np.sin(2 * np.pi * 1670 * tt) + 0.7 * np.sin(2 * np.pi * 2380 * tt)) * np.exp(-tt * 58))


def hat(start, vol=0.09):
    n = int(0.05 * sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    put(drm, start, vol * hp * np.exp(-np.arange(n) / sr * 75))


def shaker(start, vol=0.045):
    n = int(0.09 * sr)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise])) - np.concatenate([np.diff(noise), [0]]) * 0.4
    put(perc, start, vol * bp * np.sin(np.pi * np.arange(n) / n) ** 1.5)


for b in range(1, NBARS):
    bs = b * bar
    kick(bs + 2 * beat + 0.006, 0.85 * vel()); stick(bs + 2 * beat - 0.003, 0.48 * vel())
    for k in range(8):
        hat(bs + k * beat / 2, (0.10 if k % 2 == 0 else 0.07) * vel(0.75, 1.1))
    for k in range(16):
        shaker(bs + k * beat / 4, 0.045 * (1.0 if k % 4 == 0 else 0.55) * vel(0.7, 1.15))

# --- piano skank from bar 3 ---
VOIC = {"Am": [220.0, 261.63, 329.63], "F": [174.61, 220.0, 261.63], "G": [196.0, 246.94, 293.66]}


def piano(start, freqs, vol=0.13):
    n = int(0.26 * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        for h, g in [(1, 1.0), (2, 0.5), (3, 0.24), (4, 0.11)]:
            sig += g * np.sin(2 * np.pi * f * h * (1 + 0.0006 * h) * tt) * np.exp(-tt * (7 + 2 * h))
    put(keys, start, vol * sig * np.minimum(1, tt / 0.004))


for b in range(2, NBARS):
    piano(b * bar + 1 * beat, VOIC[CH[b][0]], 0.14 * vel(0.8, 1.1))
    piano(b * bar + 3 * beat, VOIC[CH[b][0]], 0.14 * vel(0.8, 1.1))

# --- mix ---


def tape_echo(src, delay_s, fb=0.42, wet=0.5):
    d = int(delay_s * sr); outb = np.zeros(N); acc = src.copy(); g, shift = fb, d
    while g > 0.04 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg)); s = 0.0; a = 0.40
        for i, x in enumerate(seg):
            s += a * (x - s); dark[i] = s
        outb[shift:] += g * dark
        acc = np.zeros(N); acc[shift:] += g * dark
        g *= fb; shift += d
    return outb * wet


mel_echo = tape_echo(mel, 0.75 * beat, 0.42, 0.5)
room = np.zeros(N)
for dl, g in [(0.037, 0.14), (0.068, 0.10), (0.118, 0.07), (0.19, 0.05)]:
    d = int(dl * sr); room[d:] += g * (mel[:-d] + 0.6 * keys[:-d])
_hp = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (bass[_i] - _s); _hp[_i] = bass[_i] - _s
bass = _hp
mix = 0.64 * bass + 0.9 * drm + 0.85 * keys + 0.9 * mel + 0.55 * mel_echo + 0.9 * perc + room
alpha = 0.5; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s); lp[i] = s
mix = np.tanh(lp * 1.3)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.04)
mix *= np.minimum(1, np.clip((dur - t) / 1.6, 0, 1) * 1.3)
mix = mix / np.max(np.abs(mix)) * 0.88
w = wave.open("/tmp/dub-candidate-a.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
print("candidate A written", round(dur, 2), "s", os.path.getsize("/tmp/dub-candidate-a.wav"), "bytes")
