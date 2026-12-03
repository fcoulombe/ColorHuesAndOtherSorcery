#!/usr/bin/env python3
"""Dub candidate B — nyabinghi heart, no melodica.

Hand drums carry it: funde heartbeat (deep drum on 1 and the and-of-3),
repeater-style conga syncopation, steady shaker. The tune is a simple
piano line with long organ chords underneath — warmer, more acoustic.
70 BPM, 6 bars: Am - G - F - G - Am - Am. Bass at the tamed v4.1 level.
Output: /tmp/dub-candidate-b.wav
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 70.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 6
dur = NBARS * bar + 1.8
N = int(sr * dur)
rng = np.random.default_rng(47)
bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

# --- hand drums ---


def funde(start, vol=0.8):
    n = int(0.42 * sr); tt = np.arange(n) / sr
    fq = 105 * np.exp(-tt * 10) + 64
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 7.5))


def conga(start, f=200, vol=0.2, slap=False):
    n = int((0.13 if slap else 0.18) * sr); tt = np.arange(n) / sr
    fq = f * (1 - 0.3 * np.clip(tt / 0.05, 0, 1))
    sig = np.sin(2 * np.pi * np.cumsum(fq) / sr)
    if slap:
        sig += 0.5 * np.sin(2 * np.pi * f * 2.7 * tt) * np.exp(-tt * 60)
    put(perc, start, vol * sig * np.exp(-tt * (26 if slap else 15)))


def shaker(start, vol=0.05):
    n = int(0.09 * sr)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise])) - np.concatenate([np.diff(noise), [0]]) * 0.4
    put(perc, start, vol * bp * np.sin(np.pi * np.arange(n) / n) ** 1.5)


REP = [(0.0, 190, False), (0.75, 235, True), (1.5, 205, False), (2.25, 250, True), (3.0, 195, False), (3.5, 225, False)]
for b in range(NBARS):
    bs = b * bar
    funde(bs, 0.72 * vel())                    # heartbeat: 1
    funde(bs + 2.5 * beat, 0.6 * vel())        # and the and-of-3
    for off, f, sl in REP:
        if b == 5 and off > 2.0:
            continue                           # last bar thins out
        conga(bs + off * beat, f, (0.24 if sl else 0.17) * vel(0.8, 1.1), sl)
    for k in range(16):
        shaker(bs + k * beat / 4, 0.05 * (1.0 if k % 4 == 0 else 0.6) * vel(0.7, 1.15))

# --- bass (tamed recipe) ---
A1, E2, G1, D2, F1, C2 = 55.0, 82.41, 49.0, 73.42, 43.65, 65.41
CH = [("Am", A1, E2), ("G", G1, D2), ("F", F1, C2), ("G", G1, D2), ("Am", A1, E2), ("Am", A1, E2)]


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr); tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.014) * (0.58 + 0.30 * np.exp(-tt * 2.4))
    put(bass, start, vol * sig * e)


for b, (name, r, f5) in enumerate(CH):
    bs = b * bar
    bass_note(r, bs, 0.85 * beat, 0.95 * vel())
    bass_note(f5, bs + 2.5 * beat, 0.7 * beat, 0.8 * vel())

# --- piano tune + organ pads ---
A4, B4, C5, D5, E5, F5, G5, A5 = 69, 71, 72, 74, 76, 77, 79, 81
TUNE = [
    (0, 0.0, E5, 1.0), (0, 1.0, A5, 2.0), (0, 3.0, G5, 1.0),
    (1, 0.0, E5, 1.0), (1, 1.0, D5, 2.0), (1, 3.0, B4, 1.0),
    (2, 0.0, C5, 1.0), (2, 1.0, F5, 2.0), (2, 3.0, E5, 1.0),
    (3, 0.0, D5, 2.0), (3, 2.0, B4, 2.0),
    (4, 0.0, A4, 1.0), (4, 1.0, C5, 1.0), (4, 2.0, E5, 2.0),
    (5, 0.0, E5, 2.0), (5, 2.0, A4, 2.0),
]


def piano_note(midi, start, length, vol=0.30):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(max(length, 0.9) * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for h, g in [(1, 1.0), (2, 0.52), (3, 0.26), (4, 0.13), (5, 0.06)]:
        sig += g * np.sin(2 * np.pi * f * h * (1 + 0.0005 * h) * tt) * np.exp(-tt * (3.2 + 1.1 * h))
    put(keys, start, vol * sig * np.minimum(1, tt / 0.005))


for (b, off, m, ln) in TUNE:
    piano_note(m, b * bar + off * beat, ln * beat, 0.30 * vel(0.85, 1.05))

PADS = {"Am": [110.0, 164.81, 261.63], "G": [98.0, 146.83, 246.94], "F": [87.31, 130.81, 220.0]}


def organ_pad(start, freqs, length, vol=0.05):
    n = int(length * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        sig += np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)
    env = np.sin(np.pi * np.clip(tt / length, 0, 1)) ** 0.5
    put(keys, start, vol * sig * env)


for b, (name, r, f5) in enumerate(CH):
    organ_pad(b * bar, PADS[name], bar * 1.02, 0.045)

# --- mix ---


def tape_echo(src, delay_s, fb=0.36, wet=0.4):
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


keys_echo = tape_echo(keys, 0.75 * beat, 0.36, 0.35)
room = np.zeros(N)
for dl, g in [(0.041, 0.13), (0.073, 0.10), (0.125, 0.07), (0.2, 0.045)]:
    d = int(dl * sr); room[d:] += g * (perc[:-d] + 0.7 * keys[:-d] + 0.5 * drm[:-d])
_hp = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (bass[_i] - _s); _hp[_i] = bass[_i] - _s
bass = _hp
_hp2 = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (drm[_i] - _s); _hp2[_i] = drm[_i] - _s
drm = _hp2
mix = 0.55 * bass + 0.95 * drm + 0.95 * keys + 0.4 * keys_echo + 0.95 * perc + room
alpha = 0.5; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s); lp[i] = s
mix = np.tanh(lp * 1.28)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.04)
mix *= np.minimum(1, np.clip((dur - t) / 1.6, 0, 1) * 1.3)
mix = mix / np.max(np.abs(mix)) * 0.88
w = wave.open("/tmp/dub-candidate-b.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
print("candidate B written", round(dur, 2), "s", os.path.getsize("/tmp/dub-candidate-b.wav"), "bytes")
