#!/usr/bin/env python3
"""Hook 1D — SOFTENED master build (Nov 26, 2026).

User feedback on the official 1D track: "the bass is great but the rest
is too high pitch — can we make it softer?" So this is dub_hook1d.py
with ONLY the non-bass elements changed:

  * Bass: pattern, synthesis, level (0.56) and its dedicated rng stream
    are byte-for-byte the v1 code — untouched, per the user's praise.
  * Melodica lead: every statement dropped ONE OCTAVE (the A->G step-up
    between statements 1 and 2 is preserved), reed harmonics thinned,
    breath noise reduced, attack slowed (less bite).
  * Cross-stick: high partial tamed, faster decay, quieter.
  * Hats: quieter, faster-decaying (darker, less sizzle). Kick untouched.
  * Skank + bubble organ: frequencies UNCHANGED (already the low E2
    register — verified identical to dub_candidate_e2.py); the skank's
    internal low-pass is a touch darker and the keys sit 0.4 dB lower.
  * Mix: lead pulled back, its tape echo made warmer/more present so
    the lead sits IN the track, room slightly bigger, and the whole
    non-bass sum passes a gentle extra one-pole low-pass (~3 kHz)
    before joining the bass. The v1 global LP + tanh chain is kept.
  * Gain: instead of peak-normalising (which would rescale the bass),
    the exact scalar finish() applied in v1 (0.88 / 0.949877 =
    0.926436, measured from the v1 render) is reused, so the bass sits
    at precisely the v1 level.

Structure is identical to v1: the 2-bar / 2-statement segment of the
full render, repeated twice, one 0.1 s linear fade-in, one 1.5 s
linear fade-out at the very end. Outputs:
  /tmp/dub-hook-1d-soft.wav                      (full 6-bar render)
  build-tools/dub-final-1d-stingx2.wav           (the master)
  episode/dub-intro-melodica.wav                 (identical copy)
  /tmp/after_metrics.json                        (measurement dump)
"""
import json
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

# SOFT: v1's peak-normalisation scalar, reused verbatim (see docstring).
ORIG_GAIN = 0.9264357482107795
SEG = 278527  # master segment length in samples (2 bars @ 76 BPM, as cut for v1)


def put(bus, start, sig):
    i = int(max(0, start) * sr); j = min(N, i + len(sig))
    if j > i: bus[i:j] += sig[:j - i]


def vel(lo=0.85, hi=1.05): return rng.uniform(lo, hi)

CH = [("Am", 55.0, 82.41, 110.0), ("G", 49.0, 73.42, 98.0), ("F", 43.65, 65.41, 87.31),
      ("G", 49.0, 73.42, 98.0), ("Am", 55.0, 82.41, 110.0), ("Am", 55.0, 82.41, 110.0)]

# --- the bouncing bassline: syncopated pattern, same rhythm every bar ---
# (beat offset, which note: 0=root 1=fifth 2=octave, len beats, vol)
# UNCHANGED from v1 — the user approved this bass twice.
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
    # SOFT: 2410 Hz partial 0.7 -> 0.38 and decay 60 -> 85 (darker, less click)
    put(drm, start, vol * (np.sin(2 * np.pi * 1690 * tt) + 0.38 * np.sin(2 * np.pi * 2410 * tt)) * np.exp(-tt * 85))


def hat(start, vol=0.1, open_=False):
    n = int((0.14 if open_ else 0.045) * sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    # SOFT: faster decay (open 18 -> 30, closed 80 -> 120) = shorter, darker hats
    put(perc, start, vol * hp * np.exp(-np.arange(n) / sr * (30 if open_ else 120)))


for b in range(NBARS):
    bs = b * bar
    kick(bs + 0.004, 0.8 * vel())
    if not (b == 3):  # bar 4: kick+stick drop for the second half happens below
        kick(bs + 2 * beat + 0.005, 0.9 * vel()); stick(bs + 2 * beat - 0.002, 0.44 * vel())  # SOFT: stick 0.52 -> 0.44
    else:
        kick(bs + 2 * beat + 0.005, 0.9 * vel()); stick(bs + 2 * beat - 0.002, 0.44 * vel())  # SOFT: stick 0.52 -> 0.44
    for k in range(8):
        # SOFT: hat levels 0.105/0.075 -> 0.068/0.050
        hat(bs + k * beat / 2, (0.068 if k % 2 == 0 else 0.050) * vel(0.8, 1.1), open_=(k == 7 and b % 2 == 1))

# --- skank + bubble, locked together on the offbeats ---
# Frequencies UNCHANGED from E2/v1 — already the low register; do not raise.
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
    # SOFT: one-pole coefficient 0.12 -> 0.10 (a touch darker)
    lp = np.zeros(len(sig)); acc = 0.0; a = 0.10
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


# ================= HOOK 1D lead over the locked E2 backing =================


def tape_echo(src, delay_s, fb=0.44, wet=0.5):
    d = int(delay_s * sr); outb = np.zeros(N); acc = src.copy(); g, shift = fb, d
    while g > 0.03 and shift < N:
        seg = acc[:-shift]
        dark = np.zeros(len(seg)); acc2 = 0.0; a = 0.38
        for i, x in enumerate(seg):
            acc2 += a * (x - acc2); dark[i] = acc2
        outb[shift:] += g * dark
        acc = np.zeros(N); acc[shift:] += g * dark
        g *= fb; shift += d
    return outb * wet

def mel_note(bus, midi, start, length, vol=0.34, harmonics=(1.0, 0.38, 0.16, 0.06, 0.02), vib=0.0065):
    # SOFT harmonics: v1 was (1.0, 0.44, 0.24, 0.12, 0.05) — upper reed
    # partials thinned so the lower register doesn't turn buzzy.
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    settle = 1 + rng.uniform(-0.011, 0.008) * np.exp(-tt / 0.10)
    vdepth = vib * np.clip((tt - 0.3) / 0.6, 0, 1)
    vibf = 1 + vdepth * np.sin(2 * np.pi * 5.0 * tt)
    ph = 2 * np.pi * f * np.cumsum(settle * vibf) / sr
    sig = np.zeros(n)
    for i, g in enumerate(harmonics, start=1):
        sig += g * np.sin(i * ph)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise]))
    sig += 0.045 * bp * np.exp(-tt * 9)  # SOFT: breath noise 0.08 -> 0.045
    atk = np.minimum(1, tt / 0.085)      # SOFT: attack 0.045 -> 0.085 (less reed bite)
    rel = np.exp(-np.maximum(0, tt - (length - 0.28)) / 0.12)
    put(bus, start, vol * sig * atk * np.minimum(1, rel + 0.08))


def brass_stab(bus, midis, start, length=0.32, vol=0.20):
    n = int(length * sr); tt = np.arange(n) / sr
    sig = np.zeros(n)
    for m in midis:
        f = 440.0 * 2 ** ((m - 69) / 12)
        for det in (0.0, 0.004):
            for h, g in [(1, 1.0), (2, 0.62), (3, 0.4), (4, 0.22), (5, 0.1)]:
                sig += g * np.sin(2 * np.pi * f * h * (1 + det) * tt) * np.exp(-tt * (5.5 + 1.1 * h))
    env = np.minimum(1, tt / 0.012)
    put(bus, start, vol * sig * env)


def one_pole_lp(x, alpha):
    out = np.zeros(len(x)); acc = 0.0
    for i in range(len(x)):
        acc += alpha * (x[i] - acc); out[i] = acc
    return out


def nonbass_stem(lead):
    """The non-bass signal exactly as it enters the final mix (SOFT version).
    Used both by finish_soft() and by the measurement dump, so the numbers
    describe the real mix, at fixed gain, with no tanh/normalisation."""
    lead_echo = tape_echo(lead, 0.75 * beat, 0.44, 0.48)   # SOFT: fb 0.38->0.44, wet 0.4->0.48 (warmer, sits in)
    throw = np.zeros(N)
    for b in (1, 3):
        s0 = int((b * bar + 2 * beat) * sr); s1 = int((b * bar + 2.6 * beat) * sr)
        throw[s0:s1] = drm[s0:s1]
    throw_echo = tape_echo(throw, 0.75 * beat, 0.46, 0.65)
    sk_echo = tape_echo(keys, 0.75 * beat, 0.3, 0.22)
    room = np.zeros(N)
    # SOFT: room gains up ~20% and keys weight 0.6 -> 0.7 (more warm space)
    for dl, g in [(0.033, 0.13), (0.059, 0.095), (0.097, 0.065)]:
        d = int(dl * sr); room[d:] += g * (lead[:-d] + 0.7 * keys[:-d] + 0.5 * drm[:-d])
    perc_dark = one_pole_lp(perc, 0.35)  # SOFT: hats bus pre-darkened
    raw = (0.92 * drm + 0.84 * keys + 0.80 * lead + 0.50 * lead_echo
           + throw_echo + sk_echo + 0.70 * perc_dark + room)
    # SOFT coefficients vs v1: keys 0.88->0.84, lead 0.9->0.80,
    # lead_echo 0.45->0.50, perc 0.9->0.70 (and pre-filtered).
    return one_pole_lp(raw, 0.30)  # SOFT: gentle extra low-pass (~3 kHz) on all non-bass


def finish_soft(lead, name):
    mix = 0.56 * bass + nonbass_stem(lead)  # bass term identical to v1
    lp = one_pole_lp(mix, 0.5)              # v1's global LP, unchanged
    mix = np.tanh(lp * 1.3)
    t = np.arange(N) / sr
    mix *= np.minimum(1, t / 0.03)
    mix *= np.minimum(1, np.clip((dur - t) / 1.2, 0, 1) * 1.3)
    mix = mix * ORIG_GAIN  # SOFT: fixed v1 scalar instead of peak-normalising
    path = f"/tmp/{name}.wav"
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(struct.pack("<%dh" % N, *(mix * 32767).astype(np.int16))); w.close()
    print(name, "written", round(dur, 2), "s", os.path.getsize(path), "bytes")
    return mix


A4, C5, D5, E5, G5, A5 = 69, 72, 74, 76, 79, 81


def org_note(bus, midi, start, length, vol=0.16):
    f = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(length * sr); tt = np.arange(n) / sr
    sig = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)
           + 0.15 * np.sin(6 * np.pi * f * tt))
    env = np.minimum(1, tt / 0.02) * np.exp(-np.maximum(0, tt - (length - 0.15)) / 0.07)
    put(bus, start, vol * sig * env)


B4, F5, Fs5 = 71, 77, 78
# HOOK 1D — "2 OR 3". Exactly three statements, each a small step, then the
# riddim alone. SOFT: every note dropped one octave (midi - 12); the motif
# and its A->G step-up between S1 and S2 are unchanged, just re-homed in
# the lower register (A3 home instead of A4).
# S1 (bar 1, Am): the motif as-is, an octave down.
# S2 (bar 2, G): sequenced a step up over its chord, same (new) register.
# S3 (bar 3, F): the descending answer, held tonic A. Bars 4-6: pure riddim.
lead = np.zeros(N)
for off, m, ln in [(0.0, A4 - 12, 0.75), (0.75, C5 - 12, 0.5), (1.25, E5 - 12, 0.75), (2.0, D5 - 12, 0.5), (2.5, A4 - 12, 0.5)]:
    mel_note(lead, m, 0 * bar + off * beat, ln * beat)
for off, m, ln in [(0.0, B4 - 12, 0.75), (0.75, D5 - 12, 0.5), (1.25, Fs5 - 12, 0.75), (2.0, E5 - 12, 0.5), (2.5, B4 - 12, 0.5)]:
    mel_note(lead, m, 1 * bar + off * beat, ln * beat)
for off, m, ln in [(0.0, F5 - 12, 0.75), (0.75, E5 - 12, 0.5), (1.25, D5 - 12, 0.75), (2.0, C5 - 12, 0.5), (2.5, A4 - 12, 1.5)]:
    mel_note(lead, m, 2 * bar + off * beat, ln * beat)

mix = finish_soft(lead, "dub-hook-1d-soft")

# ================= master assembly (same recipe as v1) =================
# segment x2, one 0.1 s linear fade-in, one 1.5 s linear fade-out.
seg = mix[:SEG]
master = np.concatenate([seg, seg])
tt = np.arange(len(master)) / sr
master = master * np.minimum(1, tt / 0.1)
master = master * np.minimum(1, (len(master) / sr - tt) / 1.5)
peak = np.max(np.abs(master))
assert peak < 0.99, f"master would clip: peak {peak}"
frames = struct.pack("<%dh" % len(master), *(master * 32767).astype(np.int16))
BASE = os.path.expanduser("~/workspace/goals/color-science-book-for-computer-graphics/files")
for path in [os.path.join(BASE, "build-tools/dub-final-1d-stingx2.wav"),
             os.path.join(BASE, "episode/dub-intro-melodica.wav")]:
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(frames); w.close()
    print("master written:", path, os.path.getsize(path), "bytes, peak", round(float(peak), 4))

# ================= measurement dump (AFTER) =================
def spec_metrics(x):
    X = np.abs(np.fft.rfft(x)); f = np.fft.rfftfreq(len(x), 1 / sr)
    E = X ** 2
    return {"centroid_hz": float((f * X).sum() / X.sum()),
            "hf_share_gt4k": float(E[f > 4000].sum() / E.sum()),
            "hf_share_gt6k": float(E[f > 6000].sum() / E.sum()),
            "sub60_share": float(E[f < 60].sum() / E.sum())}

stem = nonbass_stem(lead)
after = {"nonbass_after": spec_metrics(stem[:SEG]),
         "master_soft": spec_metrics(master)}
print(json.dumps(after, indent=2))
json.dump(after, open("/tmp/after_metrics.json", "w"), indent=2)
