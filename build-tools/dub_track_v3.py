import numpy as np, wave, struct
sr = 44100
bpm = 64.0; beat = 60.0/bpm; bar = 4*beat
dur = 4*bar  # exactly 4 bars = 15.0 s
N = int(sr*dur); t = np.arange(N)/sr
rng = np.random.default_rng(11)

def jit(ms=11): return rng.uniform(-ms, ms)/1000.0
def vel(lo=0.82, hi=1.05): return rng.uniform(lo, hi)

bass = np.zeros(N); drm = np.zeros(N); keys = np.zeros(N); mel = np.zeros(N); perc = np.zeros(N)
def put(bus, start, sig):
    i = int(max(0, start)*sr); j = min(N, i+len(sig))
    if j > i: bus[i:j] += sig[:j-i]

# ---------- bass: the singing lead ----------
def bass_note(f, start, length, vol=1.0, slide_from=None):
    n = int(length*sr); tt = np.arange(n)/sr
    if slide_from:
        glide = np.clip(tt/0.09, 0, 1)
        freq = slide_from + (f-slide_from)*glide
        ph = 2*np.pi*np.cumsum(freq)/sr
    else:
        ph = 2*np.pi*f*tt
    sig = np.sin(ph) + 0.38*np.sin(2*ph) + 0.13*np.sin(3*ph) + 0.05*np.sin(4*ph)
    # fingers: soft attack, body decays gently, slight growl from AM
    e = np.minimum(1, tt/0.012) * (0.72 + 0.28*np.exp(-tt*1.1))
    sig *= 1 + 0.05*np.sin(2*np.pi*7*tt)*np.exp(-tt*2)
    put(bass, start, vol*sig*e)

A1,B1,C2,D2,E2,F2,G2,A2 = 55.0,61.74,65.41,73.42,82.41,87.31,98.0,110.0
line = [
  # bar 1
  [(0.0, A1, 1.7, None), (2.0, E2, 0.7, None), (2.78, G2, 0.5, None), (3.3, E2, 0.62, None)],
  # bar 2
  [(0.0, A1, 1.7, None), (2.0, C2, 0.7, A1), (2.78, D2, 0.5, None), (3.3, E2, 0.62, None)],
  # bar 3 (space — the drop-out bar)
  [(0.0, A1, 2.3, None), (2.6, E2, 1.25, None)],
  # bar 4 (walk back home)
  [(0.0, A1, 1.15, None), (1.5, A2, 0.48, None), (2.2, G2, 0.5, None), (2.78, E2, 0.5, None), (3.3, D2, 0.38, None), (3.68, C2, 0.3, D2)],
]
for b, notes in enumerate(line):
    for off, f, ln, sl in notes:
        bass_note(f, b*bar + off*beat + jit(9), ln*beat*rng.uniform(0.94, 1.04), 1.0*vel(0.9, 1.0), slide_from=sl)

# ---------- drums: loose one-drop ----------
def kick(start, vol=0.85):
    n = int(0.30*sr); tt = np.arange(n)/sr
    f = 125*np.exp(-tt*19)+43
    put(drm, start, vol*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*8.5))
def stick(start, vol=0.5):
    n = int(0.11*sr); tt = np.arange(n)/sr
    put(drm, start, vol*(np.sin(2*np.pi*1680*tt)+0.7*np.sin(2*np.pi*2390*tt)+0.35*np.sin(2*np.pi*840*tt))*np.exp(-tt*60))
def hat(start, vol=0.12, open_=False):
    n = int((0.24 if open_ else 0.055)*sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    put(drm, start, vol*hp*np.exp(-np.arange(n)/sr*(16 if open_ else 75)))
def shaker(start, vol=0.05):
    n = int(0.09*sr)
    noise = rng.standard_normal(n)
    bp = np.diff(np.concatenate([[0], noise])) - np.concatenate([np.diff(noise), [0]])*0.4
    put(perc, start, vol*bp*np.sin(np.pi*np.arange(n)/n)**1.5)
def conga(start, f=190, vol=0.20):
    n = int(0.16*sr); tt = np.arange(n)/sr
    fq = f*(1-0.35*np.clip(tt/0.05,0,1))
    put(perc, start, vol*np.sin(2*np.pi*np.cumsum(fq)/sr)*np.exp(-tt*16))

swing = 0.055*beat  # off-16ths pushed late
for b in range(4):
    bs = b*bar
    dropout = (b == 2)
    # one drop: kick + stick together on beat 3, drummer slightly behind
    kick(bs + 2*beat + jit(7) + 0.006, 0.92*vel())
    stick(bs + 2*beat + jit(7) - 0.003, 0.52*vel())
    if not dropout:
        kick(bs + 3.5*beat + jit(9), 0.38*vel(0.7, 1.0))  # ghost pickup
    # hats: 8ths, human pattern
    for k in range(8):
        st = bs + k*beat/2 + (swing*0.6 if k % 2 else 0) + jit(8)
        hat(st, (0.13 if k % 2 == 0 else 0.085)*vel(0.75, 1.1), open_=(k == 7 and b % 2 == 1))
    # shaker: 16ths with shaped accents
    for k in range(16):
        st = bs + k*beat/4 + (swing if k % 2 else 0) + jit(6)
        shaker(st, 0.055*(1.0 if k % 4 == 0 else 0.55)*vel(0.7, 1.15))
    # conga heartbeat (nyabinghi-adjacent): 1, and-of-2, 4
    for off, f in [(0.0, 165), (1.5, 205), (3.0, 180)]:
        conga(bs + off*beat + jit(9), f, 0.16*vel(0.8, 1.1))

# ---------- keys: piano skank + bubble organ ----------
def piano(start, freqs, vol=0.14):
    n = int(0.26*sr); tt = np.arange(n)/sr
    sig = np.zeros(n)
    for f in freqs:
        for h, g in [(1, 1.0), (2, 0.5), (3, 0.24), (4, 0.11)]:
            sig += g*np.sin(2*np.pi*f*h*(1+0.0006*h)*tt)*np.exp(-tt*(7+2*h))
    put(keys, start, vol*sig*np.minimum(1, tt/0.004))
def organ(start, f, length=0.16, vol=0.055):
    n = int(length*sr); tt = np.arange(n)/sr
    sig = np.sin(2*np.pi*f*tt) + 0.45*np.sin(4*np.pi*f*tt) + 0.18*np.sin(6*np.pi*f*tt)
    put(keys, start, vol*sig*np.sin(np.pi*np.clip(tt/length, 0, 1))**0.7)
Am = [220.0, 261.63, 329.63]; Am2 = [261.63, 329.63, 440.0]
Dm = [293.66, 349.23, 440.0]; F_ = [349.23, 440.0, 523.25]
chords = [Am, Am2, Dm, F_]
bubble_notes = [440.0, 523.25, 659.25, 523.25]
for b in range(4):
    bs = b*bar
    if b != 2:  # drop-out bar: keys rest, space speaks
        for off in (1.0, 3.0):
            piano(bs + off*beat + jit(10), chords[b], 0.15*vel(0.8, 1.1))
        piano(bs + 3.5*beat + jit(10), chords[b], 0.07*vel())  # occasional extra chop
    # bubble organ 16ths pattern, loose
    pat = [0, 2, 4, 6, 8, 10, 12, 14]
    for k in pat:
        organ(bs + k*beat/4 + (swing if k % 2 else 0) + jit(7), bubble_notes[(k//2 + b) % 4], 0.15, 0.05*vel(0.7, 1.2))

# ---------- melodica: breath, not grid ----------
def mel_note(f, start, length, vol=0.34):
    n = int(length*sr); tt = np.arange(n)/sr
    drift = 1 + 0.0035*np.sin(2*np.pi*0.9*tt + rng.uniform(0, 6)) 
    vib_depth = 0.007*np.clip((tt-0.18)/0.5, 0, 1)
    vib = 1 + vib_depth*np.sin(2*np.pi*5.1*tt)
    ph = 2*np.pi*f*np.cumsum(drift*vib)/sr
    sig = np.sin(ph) + 0.48*np.sin(2*ph) + 0.26*np.sin(3*ph) + 0.12*np.sin(4*ph) + 0.05*np.sin(5*ph)
    sig += 0.07*rng.standard_normal(n)*np.exp(-tt*6)  # breath at attack
    atk = np.minimum(1, tt/rng.uniform(0.03, 0.07))
    rel = np.exp(-np.maximum(0, tt-(length-0.22))*5.5)
    put(mel, start, vol*sig*atk*np.minimum(1, rel+0.1))
# phrase A (bar 1, after the drop): E5 - A5 - G5 held
mel_note(659.25, 1*bar + 2.05*beat + jit(12), 0.85*beat)
mel_note(880.00, 1*bar + 3.0*beat + jit(12), 0.5*beat)
mel_note(783.99, 1*bar + 3.55*beat + jit(12), 1.3*beat)
# phrase B (bar 3, in the space): A4 long, C5 answer
mel_note(440.00, 2*bar + 0.1*beat + jit(12), 2.1*beat)
mel_note(523.25, 2*bar + 2.6*beat + jit(12), 1.1*beat)
# phrase C (bar 4): quick C5 D5 E5, then gone
mel_note(523.25, 3*bar + 2.05*beat + jit(12), 0.42*beat)
mel_note(587.33, 3*bar + 2.52*beat + jit(12), 0.42*beat)
mel_note(659.25, 3*bar + 3.0*beat + jit(12), 0.9*beat)

# ---------- dub as a mix instrument ----------
# tape echo (3/4-beat) fed mainly by melodica + sticks, feedback with darkening repeats
def tape_echo(src, delay_s, fb=0.46, wet=0.5):
    d = int(delay_s*sr); outb = np.zeros(N); acc = src.copy()
    g = fb
    shift = d
    while g > 0.04 and shift < N:
        # darken each repeat with a one-pole
        rep = np.zeros(N); a = 0.42; s = 0.0
        seg = acc[:-shift] if shift > 0 else acc
        dark = np.zeros(len(seg))
        for i, x in enumerate(seg):
            s += a*(x-s); dark[i] = s
        outb[shift:] += g*dark
        acc = np.zeros(N); acc[shift:] += g*dark
        g *= fb; shift += d
    return outb*wet
mel_echo = tape_echo(mel, 0.75*beat, 0.46, 0.55)
stick_echo = tape_echo(drm, 0.75*beat, 0.3, 0.18)
# room: short cluster
room = np.zeros(N)
for dl, g in [(0.037, 0.16), (0.063, 0.12), (0.107, 0.09), (0.173, 0.06)]:
    d = int(dl*sr); room[d:] += g*(mel[:-d] + 0.6*keys[:-d])

mix = 1.3*bass + 0.95*drm + 0.9*keys + 0.62*mel + 0.62*mel_echo + stick_echo + 0.9*perc + room
# vinyl crackle, very light
crackle = np.zeros(N); idx = rng.random(N) < 0.0003
crackle[idx] = rng.standard_normal(idx.sum())*0.5
crackle = np.convolve(crackle, np.exp(-np.arange(60)/12), mode="same")
mix += 0.035*crackle
# warm tape: lowpass ~4.8kHz + saturation
alpha = 0.5; lp = np.zeros(N); s = 0.0
for i in range(N):
    s += alpha*(mix[i]-s); lp[i] = s
mix = np.tanh(lp*1.35)
mix *= np.minimum(1, t/0.04)
mix *= np.minimum(1, np.clip((dur-t)/1.6, 0, 1)*1.25)
mix = mix/np.max(np.abs(mix))*0.88
w = wave.open("/tmp/dub-intro-v3.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh"%N, *(mix*32767).astype(np.int16))); w.close()
import os
print("dub v3 written", dur, "s", os.path.getsize("/tmp/dub-intro-v3.wav"), "bytes")
