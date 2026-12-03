#!/usr/bin/env python3
"""Dub candidate D — haunted 2 Tone, inspired by the FEEL of
The Specials' "Ghost Town" (original melody, not a copy).

D minor with harmonic-minor touches, 62 BPM, 6 bars, mostly empty:
a tolling bell, a wheezing organ stabbing lonely offbeats, ghostly
choir pads, mournful trombone long-tones answering a wandering
flute/whistle lead. The tune is an original descending funeral
singalong: F-E-D ... D-C ... C#-A ... A-F ... home to D.
Cavernous reverb, echo on the tails, everything distant.
Bass at the tamed v4.1 level. Output: /tmp/dub-candidate-d.wav
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 62.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 6
dur = NBARS * bar + 3.2
N = int(sr * dur)
rng = np.random.default_rng(71)
bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); lead = np.zeros(N); brass = np.zeros(N); choir = np.zeros(N); perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

# --- the tune (flute/whistle lead): (bar, beat, midi, len_beats) ---
D5, F5, E5, C5, Cs5, A4, F4 = 74, 77, 76, 72, 73, 69, 65
TUNE = [
    (0, 0.0, F5, 3.0), (0, 3.0, E5, 1.0),
    (1, 0.0, D5, 4.0),
    (2, 0.0, D5, 2.0), (2, 2.0, C5, 2.0),
    (3, 0.0, Cs5, 2.0), (3, 2.0, A4, 2.0),
    (4, 0.0, A4, 2.0), (4, 2.0, F4, 2.0),
    (5, 0.0, D5, 4.0),
]


def flute(midi, start, length, vol=0.34):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    settle = 1 + rng.uniform(-0.010, 0.008) * np.exp(-tt / 0.12)
    vdepth = 0.006 * np.clip((tt - 0.4) / 0.8, 0, 1)
    vib = 1 + vdepth * np.sin(2 * np.pi * 4.6 * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vib) / sr
    sig = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.11 * bp * np.exp(-tt * 7) + 0.025 * bp
    atk = np.minimum(1, tt / 0.09)
    rel = np.exp(-np.maximum(0, tt - (length - 0.5)) / 0.22)
    put(lead, start, vol * sig * atk * np.minimum(1, rel + 0.06))


for (b, off, m, ln) in TUNE:
    flute(m, b * bar + off * beat + rng.uniform(-0.01, 0.015), ln * beat)

# --- trombone answers: low long tones, slow swell ---
D3, A2, F3 = 146.83, 110.0, 174.61
BONE = [(1, 0.0, D3), (3, 0.0, A2), (4, 0.0, F3), (5, 0.0, D3)]


def bone(f, start, length=3.6):
    n = int(length * beat * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for h, g in [(1, 1.0), (2, 0.62), (3, 0.42), (4, 0.26), (5, 0.15), (6, 0.08)]:
        sig += g * np.sin(2 * np.pi * f * h * tt)
    # brass swell: slow attack, gentle push in the middle
    env = np.minimum(1, tt / 0.7) * np.exp(-np.maximum(0, tt - length * beat * 0.55) / 1.1)
    env *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.9 * tt)
    put(brass, start, 0.16 * sig * env)


for (b, off, f) in BONE:
    bone(f, b * bar + off * beat + 0.03)

# --- ghostly choir pads ("aah"): detuned stack, slow attack ---
CHORDS = [  # per bar: Dm, Dm, Bb, A, Dm, Dm (root-position triads, low)
    [146.83, 174.61, 220.0], [146.83, 174.61, 220.0], [116.54, 146.83, 174.61],
    [110.0, 138.59, 164.81], [146.83, 174.61, 220.0], [146.83, 174.61, 220.0],
]


def pad(start, freqs, length):
    n = int(length * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.0, 0.005):
            ph = 2 * np.pi * f * (1 + det) * tt
            sig += np.sin(ph) + 0.35 * np.sin(2 * ph)
    # breathy formant wobble
    sig *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * tt + 1.0)
    env = np.sin(np.pi * np.clip(tt / length, 0, 1)) ** 1.5
    put(choir, start, 0.035 * sig * env)


for b in range(1, NBARS):
    pad(b * bar, CHORDS[b], bar * 1.05)

# --- wheezing organ stabs: offbeats, lonely, bars 0/2/4 only ---


def organ_stab(start, freqs, vol=0.075):
    n = int(0.34 * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        sig += (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(4 * np.pi * f * tt)
                + 0.22 * np.sin(6 * np.pi * f * tt))
    trem = 0.82 + 0.18 * np.sin(2 * np.pi * 6.3 * tt)
    env = np.minimum(1, tt / 0.012) * np.exp(-tt * 7.5)
    put(keys, start, vol * sig * trem * env)


STAB = {0: [293.66, 349.23, 440.0], 2: [233.08, 293.66, 349.23], 4: [293.66, 349.23, 440.0]}
for b, fr in STAB.items():
    organ_stab(b * bar + 1 * beat, fr)
    organ_stab(b * bar + 3 * beat, fr, 0.065)

# --- tolling bell on bar 0 and bar 4 ---


def bell(start, f=73.42, vol=0.26):
    n = int(2.6 * sr); tt = np.arange(n) / sr
    sig = (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.9)
           + 0.55 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 2.6)
           + 0.3 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 4.5)
           + 0.18 * np.sin(2 * np.pi * f * 8.9 * tt) * np.exp(-tt * 7))
    put(drm, start, vol * sig)


bell(0.0)
bell(4 * bar)

# --- sparse lurching drums: kick on 1 (some bars), stick on 3 ---


def kick(start, vol=0.8):
    n = int(0.3 * sr); tt = np.arange(n) / sr
    fq = 112 * np.exp(-tt * 19) + 43
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 8.5))


def stick(start, vol=0.4):
    n = int(0.11 * sr); tt = np.arange(n) / sr
    put(drm, start, vol * (np.sin(2 * np.pi * 1670 * tt) + 0.7 * np.sin(2 * np.pi * 2380 * tt)) * np.exp(-tt * 58))


for b in [0, 1, 2, 4, 5]:
    kick(b * bar + 0.008, 0.75 * vel())
for b in [1, 2, 3, 4]:
    stick(b * bar + 2 * beat, 0.38 * vel())

# --- bass (tamed recipe, very sparse) ---
D2n, A1, Bb1, E2 = 73.42, 55.0, 58.27, 82.41
BASSL = [(0, D2n), (1, D2n), (2, Bb1), (3, A1), (4, D2n), (5, D2n)]


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr); tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.014) * (0.58 + 0.30 * np.exp(-tt * 2.4))
    put(bass, start, vol * sig * e)


for b, r in BASSL:
    bass_note(r, b * bar, 0.9 * beat, 0.95 * vel())
    if b in (1, 4):
        bass_note(A1 if r != A1 else E2, b * bar + 3.0 * beat, 0.6 * beat, 0.7 * vel())

# --- mix: cavernous ---


def tape_echo(src, delay_s, fb=0.45, wet=0.55):
    d = int(delay_s * sr); outb = np.zeros(N); acc = src.copy(); g, shift = fb, d
    while g > 0.03 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg)); s = 0.0; a = 0.34
        for i, x in enumerate(seg):
            s += a * (x - s); dark[i] = s
        outb[shift:] += g * dark
        acc = np.zeros(N); acc[shift:] += g * dark
        g *= fb; shift += d
    return outb * wet


lead_echo = tape_echo(lead, 0.75 * beat, 0.45, 0.55)
brass_echo = tape_echo(brass, 0.75 * beat, 0.4, 0.45)
# cavernous room: long, dense taps on everything melodic
room = np.zeros(N)
for dl, g in [(0.057, 0.16), (0.103, 0.14), (0.171, 0.12), (0.263, 0.10), (0.389, 0.08), (0.571, 0.06), (0.83, 0.045)]:
    d = int(dl * sr)
    room[d:] += g * (lead[:-d] + 0.8 * brass[:-d] + 1.4 * choir[:-d] + 0.5 * keys[:-d] + 0.35 * drm[:-d])
_hp = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (bass[_i] - _s); _hp[_i] = bass[_i] - _s
bass = _hp
mix = (0.56 * bass + 0.8 * drm + 0.85 * keys + 0.85 * lead + 0.5 * lead_echo
       + 0.9 * brass + 0.4 * brass_echo + 1.15 * choir + room)
alpha = 0.42; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s); lp[i] = s
mix = np.tanh(lp * 1.22)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.05)
mix *= np.minimum(1, np.clip((dur - t) / 2.6, 0, 1) * 1.4)
mix = mix / np.max(np.abs(mix)) * 0.86
w = wave.open("/tmp/dub-candidate-d.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
print("candidate D written", round(dur, 2), "s", os.path.getsize("/tmp/dub-candidate-d.wav"), "bytes")
