#!/usr/bin/env python3
"""Dub candidate E2 — based on the Real Rock riddim PATTERN
(Sound Dimension, Studio One, 1967 — the most-versioned riddim in
reggae). Pattern homage, fully synthesised: no samples, no copied
recording, and the lead line on top is original.

The antidote to Candidate D: this is a GROOVE, not a mood piece.
76 BPM, rolling and forward. DNA: syncopated bouncing bassline,
tight three-chord loop (Am - G - F - G), crisp one-drop drums,
skank + bubble organ locked on the offbeats. The dub comes from
the MIX moving — echo throws on the stick, a drum drop, a bass
drop — not from cavernous reverb. Bass at the tamed v4.1 level.
Output: /tmp/dub-candidate-e2.wav
"""
import numpy as np
import wave
import struct
import os

sr = 44100
bpm = 76.0
beat = 60.0 / bpm
bar = 4 * beat
NBARS = 6
dur = NBARS * bar + 1.6
N = int(sr * dur)
rng = np.random.default_rng(83)
bass_rng = np.random.default_rng(7)
bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); mel = np.zeros(N); perc = np.zeros(N)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

CH = [("Am", 55.0, 82.41, 110.0), ("G", 49.0, 73.42, 98.0), ("F", 43.65, 65.41, 87.31),
      ("G", 49.0, 73.42, 98.0), ("Am", 55.0, 82.41, 110.0), ("Am", 55.0, 82.41, 110.0)]

# --- the bouncing bassline: syncopated pattern, same rhythm every bar ---
# (beat offset, which note: 0=root 1=fifth 2=octave, len beats, vol)
PAT = [(0.0, 0, 0.42, 1.0), (0.75, 0, 0.24, 0.8), (1.5, 2, 0.24, 0.85),
       (2.0, 1, 0.36, 0.9), (2.75, 0, 0.24, 0.8), (3.5, 2, 0.28, 0.75)]


def bass_note(f, start, length, vol=1.0):
    n = int(length * sr); tt = np.arange(n) / sr
    ph = 2 * np.pi * f * tt
    sig = np.sin(ph) + 0.30 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    e = np.minimum(1, tt / 0.012) * (0.60 + 0.28 * np.exp(-tt * 3.0))
    put(bass, start, vol * sig * e)


for b, (name, r, f5, oct_) in enumerate(CH):
    if b == 5:
        # final bar: bass drops out after beat 2 — echo space
        notes = [p for p in PAT if p[0] < 2.0]
    else:
        notes = PAT
    for off, which, ln, v in notes:
        f = [r, f5, oct_][which]
        bass_note(f, b * bar + off * beat + bass_rng.uniform(-0.004, 0.004), ln * beat, v * bass_rng.uniform(0.9, 1.05))

# --- crisp one-drop drums; bar 4 beat 3-4 drums drop (mix move) ---


def kick(start, vol=0.85):
    n = int(0.28 * sr); tt = np.arange(n) / sr
    fq = 122 * np.exp(-tt * 20) + 44
    put(drm, start, vol * np.sin(2 * np.pi * np.cumsum(fq) / sr) * np.exp(-tt * 9.5))


def stick(start, vol=0.5):
    n = int(0.11 * sr); tt = np.arange(n) / sr
    put(drm, start, vol * (np.sin(2 * np.pi * 1690 * tt) + 0.7 * np.sin(2 * np.pi * 2410 * tt)) * np.exp(-tt * 60))


def hat(start, vol=0.1, open_=False):
    n = int((0.14 if open_ else 0.045) * sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    put(perc, start, vol * hp * np.exp(-np.arange(n) / sr * (18 if open_ else 80)))


for b in range(NBARS):
    bs = b * bar
    kick(bs + 0.004, 0.8 * vel())
    if not (b == 3):  # bar 4: kick+stick drop for the second half happens below
        kick(bs + 2 * beat + 0.005, 0.9 * vel()); stick(bs + 2 * beat - 0.002, 0.52 * vel())
    else:
        kick(bs + 2 * beat + 0.005, 0.9 * vel()); stick(bs + 2 * beat - 0.002, 0.52 * vel())
    for k in range(8):
        hat(bs + k * beat / 2, (0.105 if k % 2 == 0 else 0.075) * vel(0.8, 1.1), open_=(k == 7 and b % 2 == 1))

# --- skank + bubble, locked together on the offbeats ---
VOIC = {"Am": [110.0, 130.81, 164.81], "G": [98.0, 123.47, 146.83], "F": [87.31, 110.0, 130.81]}
VOIC2 = {"Am": [130.81, 164.81, 220.0], "G": [123.47, 146.83, 196.0], "F": [110.0, 130.81, 174.61]}
BUB = {"Am": [220.0, 261.63], "G": [196.0, 246.94], "F": [174.61, 220.0]}


def ks_pluck(f, damp=0.996):
    """Karplus-Strong plucked string: genuinely guitar-like, not synthy."""
    per = max(2, int(sr / f))
    raw = rng.standard_normal(per)
    buf = np.zeros(per); acc = 0.0
    for i, x in enumerate(raw):  # soft excitation: a muted string is not a noise blast
        acc += 0.25 * (x - acc); buf[i] = acc
    n = int(0.30 * sr)
    out = np.zeros(n)
    idx = 0
    for i in range(n):
        cur = buf[idx]
        nxt = buf[(idx + 1) % per]
        buf[idx] = damp * 0.5 * (cur + nxt)
        out[i] = cur
        idx = (idx + 1) % per
    return out


def piano(start, freqs, vol=0.14):
    # muted guitar chop (KS strings) + a dark piano body underneath
    sig = np.zeros(int(0.30 * sr))
    for f in freqs:
        pl = ks_pluck(f * rng.uniform(0.999, 1.001), damp=rng.uniform(0.985, 0.992))
        sig += pl / (np.max(np.abs(pl)) + 1e-9) * 0.55
    tt = np.arange(len(sig)) / sr
    body = np.zeros(len(sig))
    for f in freqs:
        for h, g in [(1, 0.8), (2, 0.3), (3, 0.1)]:
            body += g * np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (11 + 3 * h))
    sig = 0.55 * sig + 0.65 * body
    # roll off the highs that give away the synth
    lp = np.zeros(len(sig)); acc = 0.0; a = 0.12
    for i, x in enumerate(sig):
        acc += a * (x - acc); lp[i] = acc
    env = np.minimum(1, tt / 0.004) * np.exp(-tt * 3.4)
    put(keys, start, vol * lp * env)


def bubble(start, freqs, vol=0.055):
    n = int(0.17 * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for f in freqs:
        sig += np.sin(2 * np.pi * f * tt) + 0.20 * np.sin(4 * np.pi * f * tt)
    env = np.sin(np.pi * np.clip(tt / 0.17, 0, 1))
    put(keys, start, vol * sig * env)


for b, (name, r, f5, oct_) in enumerate(CH):
    for off in (1.0, 3.0):
        piano(b * bar + off * beat, (VOIC if (b + int(off)) % 2 == 0 else VOIC2)[name], 0.27 * vel(0.72, 1.1))
    for off in (0.5, 1.5, 2.5, 3.5):
        if b == 5 and off > 1.5:
            continue  # final bar thins with the bass drop
        bubble(b * bar + off * beat, BUB[name], 0.040 * vel(0.8, 1.1))

# --- original melodica lead: rides the riddim, phrases in bars 2-3, 5 ---
A4, C5, D5, E5, G5, A5, B4 = 69, 72, 74, 76, 79, 81, 71
LEAD = [
    (1, 0.0, E5, 1.0), (1, 1.0, A5, 1.5), (1, 2.5, G5, 0.5), (1, 3.0, E5, 1.0),
    (2, 0.0, D5, 1.5), (2, 1.5, C5, 0.5), (2, 2.0, A4, 2.0),
    (4, 0.0, C5, 0.75), (4, 0.75, E5, 0.75), (4, 1.5, A5, 1.5), (4, 3.0, G5, 1.0),
    (5, 0.0, E5, 2.0),
]


def mel_note(midi, start, length):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    settle = 1 + rng.uniform(-0.011, 0.008) * np.exp(-tt / 0.10)
    vdepth = 0.0065 * np.clip((tt - 0.3) / 0.6, 0, 1)
    vib = 1 + vdepth * np.sin(2 * np.pi * 5.0 * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vib) / sr
    sig = (np.sin(ph) + 0.44 * np.sin(2 * ph) + 0.24 * np.sin(3 * ph)
           + 0.12 * np.sin(4 * ph) + 0.05 * np.sin(5 * ph))
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.08 * bp * np.exp(-tt * 9)
    atk = np.minimum(1, tt / 0.045)
    rel = np.exp(-np.maximum(0, tt - (length - 0.28)) / 0.12)
    put(mel, start, 0.34 * sig * atk * np.minimum(1, rel + 0.08))


for (b, off, m, ln) in LEAD:
    mel_note(m, b * bar + off * beat + rng.uniform(-0.008, 0.008), ln * beat)

# --- mix: the dub is in the moves ---
# echo throw: a copy of the stick hits from bars 2 and 4, thrown into echo


def tape_echo(src, delay_s, fb=0.44, wet=0.5):
    d = int(delay_s * sr); outb = np.zeros(N); acc = src.copy(); g, shift = fb, d
    while g > 0.03 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg)); s = 0.0; a = 0.38
        for i, x in enumerate(seg):
            s += a * (x - s); dark[i] = s
        outb[shift:] += g * dark
        acc = np.zeros(N); acc[shift:] += g * dark
        g *= fb; shift += d
    return outb * wet


throw = np.zeros(N)
for b in (1, 3):
    s0 = int((b * bar + 2 * beat) * sr); s1 = int((b * bar + 2.6 * beat) * sr)
    throw[s0:s1] = drm[s0:s1]
throw_echo = tape_echo(throw, 0.75 * beat, 0.46, 0.65)
mel_echo = tape_echo(mel, 0.75 * beat, 0.38, 0.4)
skank_echo = tape_echo(keys, 0.75 * beat, 0.3, 0.22)
room = np.zeros(N)
for dl, g in [(0.033, 0.11), (0.059, 0.08), (0.097, 0.055)]:
    d = int(dl * sr); room[d:] += g * (mel[:-d] + 0.6 * keys[:-d] + 0.5 * drm[:-d])
_hp = np.zeros(N); _s = 0.0
for _i in range(N):
    _s += 0.0054 * (bass[_i] - _s); _hp[_i] = bass[_i] - _s
bass = _hp
mix = (0.56 * bass + 0.92 * drm + 0.88 * keys + 0.9 * mel + 0.45 * mel_echo
       + throw_echo + skank_echo + 0.9 * perc + room)
alpha = 0.5; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha * (mix[i] - s); lp[i] = s
mix = np.tanh(lp * 1.3)
t = np.arange(N) / sr
mix *= np.minimum(1, t / 0.03)
mix *= np.minimum(1, np.clip((dur - t) / 1.2, 0, 1) * 1.3)
mix = mix / np.max(np.abs(mix)) * 0.88
w = wave.open("/tmp/dub-candidate-e2.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
print("candidate E2 written", round(dur, 2), "s", os.path.getsize("/tmp/dub-candidate-e2.wav"), "bytes")
