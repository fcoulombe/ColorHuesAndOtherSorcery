#!/usr/bin/env python3
"""Dub intro v4.1 — v4 with the bass tamed (mix revision only).

v4.1 changes vs v4 (user: bass "vibrating way too much"): bass bus pulled
back ~-4.5 dB in the mix, one-pole high-pass at ~38 Hz on the bass bus,
bass notes shortened (root 1.8 -> 1.3 beats) with a faster-decaying
envelope so notes stop ringing into each other, slightly less 2nd
harmonic. Melody, structure, drums, keys and humanization are v4, unchanged.

---

Dub intro v4 — melody first.

Fixes vs v3 (user feedback: "more dubby but lacks melody, still kinda robotic"):
1. A real hook: Augustus Pablo-style melodica tune, 2-bar call + 2-bar answer
   over Am - G / Am - F, repeated once with variation (8 bars, 68 BPM).
   Bass supports the tune instead of leading.
2. Structure, not jitter: every bar differs (fills, entries/exits, voicings).
   Melodica phrasing is musical: legato pairs, delayed-onset vibrato, breath
   noise, pitch that settles into tune, phrase-level rubato offsets written
   into the score (pickups early, phrase ends late) — not random per-note ms.
   Timbres roughened: asymmetric saturation, wow/chorus on the melodica bus,
   generated room reverb.
Output: /tmp/dub-intro-v4.wav (mono 44.1k). Copy to files/episode/ and
build-tools/ after rendering.
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 68.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 8
dur = NBARS * bar + 2.2  # + echo tail room
N = int(sr * dur)
rng = np.random.default_rng(23)

bass = np.zeros(N)
drm = np.zeros(N)
keys = np.zeros(N)
mel = np.zeros(N)
perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr)
    j = min(N, i + len(sig))
    if j > i:
        bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05):
    return rng.uniform(lo, hi)


# ---------------- the hook (score) ----------------
# (bar, beat_offset, midi, length_beats, onset_offset_sec, legato_to_next)
A4, B4, C5, D5, E5, F5, G5, A5 = 69, 71, 72, 74, 76, 77, 79, 81
G4 = 67
MELODY = [
    # CALL — bars 1-2 (Am, G)
    (0, 0.0, A4, 1.5, 0.000, False), (0, 1.5, C5, 0.5, -0.010, True),
    (0, 2.0, E5, 2.0, 0.000, False),
    (1, 0.0, D5, 1.0, 0.020, True), (1, 1.0, B4, 1.0, 0.000, True),
    (1, 2.0, G4, 1.5, 0.010, False), (1, 3.5, A4, 0.5, -0.030, True),
    # ANSWER — bars 3-4 (Am, F): same rise, higher peak, resolves to E
    (2, 0.0, A4, 1.5, 0.000, False), (2, 1.5, C5, 0.5, -0.010, True),
    (2, 2.0, E5, 1.0, 0.000, True), (2, 3.0, A5, 1.0, -0.015, False),
    (3, 0.0, G5, 1.5, 0.025, True), (3, 1.5, F5, 0.5, 0.000, True),
    (3, 2.0, E5, 2.0, 0.030, False),
    # REPEAT WITH VARIATION — bars 5-6 (Am, G)
    (4, 0.0, E5, 1.0, 0.000, True), (4, 1.0, A5, 1.0, -0.010, False),
    (4, 2.0, G5, 0.5, 0.015, True), (4, 2.5, E5, 0.5, 0.000, True),
    (4, 3.0, D5, 1.0, 0.010, False),
    (5, 0.0, B4, 2.0, 0.020, False), (5, 2.0, D5, 1.0, -0.010, True),
    (5, 3.0, G5, 1.0, -0.020, False),
    # bars 7-8 (Am, F -> Am): descent home, long final note
    (6, 0.0, A5, 1.5, 0.000, True), (6, 1.5, G5, 0.5, 0.000, True),
    (6, 2.0, E5, 1.0, 0.010, True), (6, 3.0, C5, 1.0, 0.000, False),
    (7, 0.0, F5, 1.0, 0.020, True), (7, 1.0, E5, 1.0, 0.010, True),
    (7, 2.0, A4, 2.0, 0.035, False),
]


def mel_note(midi, start, length, legato=False):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr)
    tt = np.arange(n) / sr
    # pitch settles into tune: starts ~1.2% off (sign varies), exponential settle
    off0 = rng.uniform(-0.014, 0.010)
    settle = 1 + off0 * np.exp(-tt / 0.09)
    # delayed-onset vibrato: straight first ~0.28 s, then wobbles in
    vdepth = 0.0065 * np.clip((tt - 0.28) / 0.6, 0, 1)
    vib = 1 + vdepth * np.sin(2 * np.pi * (5.1 + 0.3 * np.sin(2 * np.pi * 0.23 * tt)) * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vib) / sr
    sig = (np.sin(ph) + 0.46 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
           + 0.13 * np.sin(4 * ph) + 0.06 * np.sin(5 * ph))
    # breath/reed noise: burst at attack + low breath under the note
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.10 * bp * np.exp(-tt * 9) + 0.022 * bp * np.sin(np.pi * np.clip(tt / length, 0, 1))
    atk = np.minimum(1, tt / (0.028 if legato else 0.05))
    rel_t = 0.30 if not legato else 0.10
    rel = np.exp(-np.maximum(0, tt - (length - rel_t)) / (rel_t * 0.45))
    env = atk * np.minimum(1, rel + 0.08)
    # slight swell in the middle of held notes — a breath, not a rectangle
    env *= 0.92 + 0.08 * np.sin(np.pi * np.clip(tt / length, 0, 1))
    put(mel, start, 0.36 * sig * env)


for (b, off, midi, ln, rub, leg) in MELODY:
    mel_note(midi, b * bar + off * beat + rub, ln * beat * rng.uniform(0.99, 1.01), leg)

# ---------------- bass: supports the tune ----------------
A1, C2, D2, E2, F2, G2 = 55.0, 65.41, 73.42, 82.41, 87.31, 98.0
G1, F1, B1 = 49.0, 43.65, 61.74
CHORDS = ["Am", "G", "Am", "F", "Am", "G", "Am", "F"]
ROOT = {"Am": A1, "G": G1, "F": F1}
FIFTH = {"Am": E2, "G": D2, "F": C2}
PASS = {"Am": [C2, B1], "G": [B1, A1], "F": [E2, D2]}


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr)
    tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.014) * (0.58 + 0.30 * np.exp(-tt * 2.4))
    put(bass, start, vol * sig * e)


for b in range(NBARS):
    ch = CHORDS[b]
    bs = b * bar
    r, f5, ps = ROOT[ch], FIFTH[ch], PASS[ch]
    bass_note(r, bs, 1.3 * beat, 0.95 * vel())
    bass_note(f5, bs + 2.0 * beat, 0.8 * beat, 0.8 * vel())
    bass_note(r * 2, bs + 2.9 * beat, 0.45 * beat, 0.7 * vel())
    # passing note into next bar — choice alternates so no two bars match
    bass_note(ps[b % 2], bs + 3.5 * beat, 0.5 * beat, 0.75 * vel())
    if b in (3, 7):  # answer bars: add a soft root echo on beat 2
        bass_note(r, bs + 1.0 * beat, 0.5 * beat, 0.45 * vel())

# ---------------- drums: one-drop, every bar different ----------------


def kick(start, vol=0.85):
    n = int(0.30 * sr)
    tt = np.arange(n) / sr
    fq = 122 * np.exp(-tt * 19) + 43
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 8.5))


def stick(start, vol=0.5):
    n = int(0.11 * sr)
    tt = np.arange(n) / sr
    put(drm, start, vol * (np.sin(2 * np.pi * 1670 * tt) + 0.7 * np.sin(2 * np.pi * 2380 * tt)
                           + 0.35 * np.sin(2 * np.pi * 845 * tt)) * np.exp(-tt * 58))


def hat(start, vol=0.11, open_=False):
    n = int((0.24 if open_ else 0.055) * sr)
    noise = rng.standard_normal(n)
    hp = np.diff(np.concatenate([[0], noise]))
    put(drm, start, vol * hp * np.exp(-np.arange(n) / sr * (16 if open_ else 75)))


def shaker(start, vol=0.05):
    n = int(0.09 * sr)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise])) - np.concatenate([np.diff(noise), [0]]) * 0.4
    put(perc, start, vol * bp * np.sin(np.pi * np.arange(n) / n) ** 1.5)


def conga(start, f=190, vol=0.18):
    n = int(0.16 * sr)
    tt = np.arange(n) / sr
    fq = f * (1 - 0.35 * np.clip(tt / 0.05, 0, 1))
    put(perc, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 16))


swing = 0.05 * beat
for b in range(NBARS):
    bs = b * bar
    # one-drop centre: kick + stick on beat 3 (drummer sits a hair behind)
    kick(bs + 2 * beat + 0.006, 0.9 * vel())
    stick(bs + 2 * beat - 0.003, 0.5 * vel())
    if b == 0:
        pass  # bar 1: no ghost kick, no shaker — melody walks in first
    elif b == 3:
        stick(bs + 3.5 * beat, 0.34 * vel())  # fill into the repeat
        stick(bs + 3.75 * beat, 0.4 * vel())
        conga(bs + 3.6 * beat, 240, 0.22)
    elif b == 7:
        kick(bs + 3 * beat, 0.7 * vel())  # final bar: extra weight, then space
    else:
        kick(bs + 3.5 * beat, 0.36 * vel(0.7, 1.0))  # ghost pickup
    # hats: 8ths; bar 5 drops beats 1-2 for space; bar 3 ends open
    for k in range(8):
        if b == 4 and k < 4:
            continue
        st = bs + k * beat / 2 + (swing * 0.6 if k % 2 else 0)
        hat(st, (0.12 if k % 2 == 0 else 0.08) * vel(0.75, 1.1), open_=(k == 7 and b == 2))
    # shaker from bar 2 on; accent pattern flips halfway
    if b >= 1:
        for k in range(16):
            st = bs + k * beat / 4 + (swing if k % 2 else 0)
            acc = 1.0 if (k % 4 == (0 if b < 4 else 2)) else 0.55
            shaker(st, 0.05 * acc * vel(0.7, 1.15))
    # conga heartbeat, resting in bar 6
    if b != 5:
        for off, f in [(0.0, 165), (1.5, 205), (3.0, 180)]:
            conga(bs + off * beat, f, 0.15 * vel(0.8, 1.1))

# ---------------- keys: skank + bubble, voicings move ----------------


def piano(start, freqs, vol=0.14):
    n = int(0.26 * sr)
    tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        for h, g in [(1, 1.0), (2, 0.5), (3, 0.24), (4, 0.11)]:
            sig += g * np.sin(2 * np.pi * f * h * (1 + 0.0006 * h) * tt) * np.exp(-tt * (7 + 2 * h))
    put(keys, start, vol * sig * np.minimum(1, tt / 0.004))


def organ(start, f, length=0.15, vol=0.05):
    n = int(length * sr)
    tt = np.arange(n) / sr
    sig = np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) + 0.18 * np.sin(6 * np.pi * f * tt)
    put(keys, start, vol * sig * np.sin(np.pi * np.clip(tt / length, 0, 1)) ** 0.7)


VOIC = {
    "Am": [[220.0, 261.63, 329.63], [261.63, 329.63, 440.0]],
    "G": [[196.0, 246.94, 293.66], [246.94, 293.66, 392.0]],
    "F": [[174.61, 220.0, 261.63], [220.0, 261.63, 349.23]],
}
BUB = {"Am": [440.0, 523.25, 659.25], "G": [392.0, 493.88, 587.33], "F": [349.23, 440.0, 523.25]}
for b in range(NBARS):
    ch = CHORDS[b]
    bs = b * bar
    if b != 2:  # answer's first bar: keys rest under the melody peak
        piano(bs + 1 * beat, VOIC[ch][b % 2], 0.15 * vel(0.8, 1.1))
        piano(bs + 3 * beat, VOIC[ch][(b + 1) % 2], 0.15 * vel(0.8, 1.1))
    if b in (1, 5):
        piano(bs + 3.5 * beat, VOIC[ch][0], 0.07 * vel())  # extra chop, twice only
    pat = [0, 2, 4, 6, 8, 10, 12, 14] if b % 2 == 0 else [2, 4, 6, 8, 10, 12, 14]
    for j, k in enumerate(pat):
        organ(bs + k * beat / 4 + (swing if k % 2 else 0),
              BUB[ch][j % 3], 0.15, 0.048 * vel(0.7, 1.2))

# ---------------- dub mix: echo, room, wow, saturation ----------------


def tape_echo(src, delay_s, fb=0.44, wet=0.5):
    d = int(delay_s * sr)
    outb = np.zeros(N)
    acc = src.copy()
    g, shift = fb, d
    while g > 0.04 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg))
        s = 0.0
        a = 0.40
        for i, x in enumerate(seg):
            s += a * (x - s)
            dark[i] = s
        outb[shift:] += g * dark
        acc = np.zeros(N)
        acc[shift:] += g * dark
        g *= fb
        shift += d
    return outb * wet


# wow/chorus on the melodica bus: slow pitch wobble via variable delay
def wow(x, depth_ms=2.6, rate=0.55):
    n = len(x)
    idx = np.arange(n)
    dly = (depth_ms / 1000 * sr) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * idx / sr))
    pos = np.clip(idx - dly, 0, n - 1)
    lo = pos.astype(int)
    frac = pos - lo
    return x[lo] * (1 - frac) + x[np.minimum(lo + 1, n - 1)] * frac


mel_w = wow(mel)
mel_echo = tape_echo(mel_w, 0.75 * beat, 0.44, 0.55)
stick_echo = tape_echo(drm, 0.75 * beat, 0.28, 0.16)

# generated room: early reflections + short noise-tail reverb (FFT-free, taps+combs)
room = np.zeros(N)
for dl, g in [(0.031, 0.15), (0.052, 0.12), (0.083, 0.10), (0.129, 0.08), (0.197, 0.06), (0.281, 0.045)]:
    d = int(dl * sr)
    room[d:] += g * (mel_w[:-d] + 0.7 * keys[:-d] + 0.4 * drm[:-d])
for dl, fb in [(0.0297, 0.32), (0.0371, 0.28), (0.0443, 0.24)]:  # combs for tail density
    d = int(dl * sr)
    srcb = 0.05 * (mel_w + 0.5 * keys)
    for rep in range(1, 14):
        sh = d * rep
        if sh >= N:
            break
        room[sh:] += (fb ** rep) * srcb[:-sh]

mel_bus = np.tanh((mel_w + 0.35 * wow(mel, 4.5, 0.9)) * 1.25 + 0.04)  # uneven chorus + asym saturation
# v4.1: high-pass the bass bus at ~38 Hz (one-pole) so sub rumble is gone
_hp = np.zeros(N)
_s = 0.0
_a_hp = 0.0054
for _i in range(N):
    _s += _a_hp * (bass[_i] - _s)
    _hp[_i] = bass[_i] - _s
bass = _hp
mix = (0.70 * bass + 0.95 * drm + 0.9 * keys + 0.85 * mel_bus
       + 0.6 * mel_echo + stick_echo + 0.9 * perc + room)

crackle = np.zeros(N)
idx = rng.random(N) < 0.00025
crackle[idx] = rng.standard_normal(idx.sum()) * 0.5
crackle = np.convolve(crackle, np.exp(-np.arange(60) / 12), mode="same")
mix += 0.03 * crackle

alpha = 0.5
lp = np.zeros(N)
s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s)
    lp[i] = s
mix = np.tanh(lp * 1.3)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.04)
mix *= np.minimum(1, np.clip((dur - t) / 1.8, 0, 1) * 1.3)
mix = mix / np.max(np.abs(mix)) * 0.88

w = wave.open("/tmp/dub-intro-v41.wav", "wb")
w.setnchannels(1)
w.setsampwidth(2)
w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16)))
w.close()
print("dub v4.1 written", round(dur, 2), "s", os.path.getsize("/tmp/dub-intro-v41.wav"), "bytes")
