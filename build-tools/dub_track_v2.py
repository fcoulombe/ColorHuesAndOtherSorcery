import numpy as np, wave, struct
sr = 44100; dur = 14.0; N = int(sr*dur)
t = np.arange(N)/sr
bpm = 68.0; beat = 60.0/bpm; bar = 4*beat
rng = np.random.default_rng(7)

bass_bus = np.zeros(N); drum_bus = np.zeros(N); mel_bus = np.zeros(N); sk_bus = np.zeros(N)
def put(bus, start, sig):
    i = int(start*sr); j = min(N, i+len(sig)); bus[i:j] += sig[:j-i]

def bass_note(f, start, length, vol=1.0):
    n = int(length*sr); tt = np.arange(n)/sr
    sig = np.sin(2*np.pi*f*tt) + 0.22*np.sin(4*np.pi*f*tt) + 0.05*np.sin(6*np.pi*f*tt)
    e = np.minimum(1, tt/0.015) * np.exp(-tt*0.9)
    put(bass_bus, start, vol*sig*e)

def kick(start, vol=0.9):
    n = int(0.30*sr); tt = np.arange(n)/sr
    f = 130*np.exp(-tt*20)+42
    put(drum_bus, start, vol*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*9))

def rim(start, vol=0.5):
    n = int(0.10*sr); tt = np.arange(n)/sr
    put(drum_bus, start, vol*(np.sin(2*np.pi*1710*tt)+0.7*np.sin(2*np.pi*2430*tt)+0.3*np.sin(2*np.pi*860*tt))*np.exp(-tt*65))

def hat(start, vol=0.14, open_=False):
    n = int((0.22 if open_ else 0.05)*sr)
    noise = rng.standard_normal(n); hp = np.diff(np.concatenate([[0], noise]))
    put(drum_bus, start, vol*hp*np.exp(-np.arange(n)/sr*(18 if open_ else 80)))

def skank(start, freqs, vol=0.16):
    n = int(0.20*sr); tt = np.arange(n)/sr
    sig = np.zeros(n)
    for f in freqs: sig += np.sin(2*np.pi*f*tt) + 0.35*np.sin(4*np.pi*f*tt)
    put(sk_bus, start, vol*sig*np.exp(-tt*16))

def melodica(f, start, length, vol=0.5):
    n = int(length*sr); tt = np.arange(n)/sr
    wow = 1 + 0.004*np.sin(2*np.pi*0.7*tt) + 0.005*np.sin(2*np.pi*5.4*tt)*np.minimum(1, tt/0.15)
    ph = 2*np.pi*f*np.cumsum(wow)/sr
    sig = np.sin(ph) + 0.5*np.sin(2*ph) + 0.28*np.sin(3*ph) + 0.13*np.sin(4*ph) + 0.05*np.sin(5*ph)
    sig += 0.06*rng.standard_normal(n)*np.exp(-tt*7)
    a = np.minimum(1, tt/0.04); rel = np.exp(-np.maximum(0, tt-(length-0.18))*6) if length>0.2 else 1
    put(mel_bus, start, vol*sig*a*np.minimum(1, rel+0.15))

A1, C2, D2, E2, F2, G2 = 55.0, 65.41, 73.42, 82.41, 87.31, 98.0
Am = [220.0, 261.63, 329.63]; Dm = [293.66, 349.23, 440.0]; Fm_ = [349.23, 440.0, 523.25]
# 4 bars: Am, Am, Dm, F->E feel via roots
roots_seq = [A1, A1, D2, F2]
ch_seq = [Am, Am, Dm, Fm_]
bass_lines = [
    [(0,1.6),(2,0.8),(2.75,0.5),(3.5,0.9)],            # A ... 
    [(0,1.6),(2,0.8),(3,0.5),(3.5,0.9)],
    [(0,1.6),(2,0.8),(2.75,0.5),(3.5,0.9)],
    [(0,1.6),(2,0.8),(3,0.5),(3.5,0.9)],
]
for b in range(4):
    bs = b*bar
    if bs >= dur: break
    kick(bs+2*beat); rim(bs+2*beat)          # one drop
    for k in range(8):
        if k % 2 == 1: hat(bs+k*beat/2, 0.13, open_=(k==7))
    for off, ln in bass_lines[b]:
        bass_note(roots_seq[b], bs+off*beat, ln*beat, 1.0)
    bass_note(roots_seq[b]*2, bs+3.5*beat, 0.4*beat, 0.35)  # octave pop echo of pattern
    skank(bs+1*beat, ch_seq[b]); skank(bs+3*beat, ch_seq[b])

# Sparse melodica phrases with air between them
melodica(440.00, 0.0*beat, 1.7*beat)                       # A4 long
melodica(523.25, 2.0*beat, 0.8*beat)                       # C5
melodica(659.25, 3.0*beat, 1.6*beat)                       # E5 held -> echo throw
melodica(587.33, 6.0*beat, 0.8*beat)                       # D5
melodica(523.25, 7.0*beat, 0.8*beat)                       # C5
melodica(440.00, 8.0*beat, 2.6*beat)                       # A4 long held
melodica(392.00, 12.0*beat, 0.8*beat)                      # G4
melodica(440.00, 13.0*beat, 1.8*beat)                      # A4 resolve

# Feedback delay (dotted-eighth) on melodica + skank: THE dub echo
def feedback_echo(bus, delay_s, fb=0.52, taps_gain=1.0):
    d = int(delay_s*sr); outb = bus.copy()
    acc = np.zeros(N)
    src = bus.copy()
    g = fb
    shift = d
    while g > 0.03 and shift < N:
        acc[shift:] += g*src[:-shift]
        g *= fb; shift += d
    return outb + acc*taps_gain
mel_bus = feedback_echo(mel_bus, 0.75*beat, 0.52)
sk_bus = feedback_echo(sk_bus, 0.75*beat, 0.38)
# rim echo too
drum_bus = drum_bus + 0.0  # keep drums dry/punchy except:
# simple reverb: cluster of short delays on melodica
rev = np.zeros(N)
for dl, g in [(0.043,0.20),(0.071,0.16),(0.113,0.12),(0.167,0.09),(0.229,0.06)]:
    d = int(dl*sr); rev[d:] += g*mel_bus[:-d]
mel_bus = mel_bus + rev

mix = 1.25*bass_bus + 0.85*drum_bus + 0.62*mel_bus + 0.8*sk_bus
# vinyl crackle, very light
crackle = np.zeros(N)
idx = rng.random(N) < 0.00035
crackle[idx] = rng.standard_normal(idx.sum())*0.5
crackle = np.convolve(crackle, np.exp(-np.arange(60)/12), mode="same")
mix += 0.05*crackle
# vintage lowpass (one-pole, ~5.5kHz) + tape saturation
alpha = 0.55
lp = np.zeros(N); acc = 0.0
for i in range(N):
    acc += alpha*(mix[i]-acc); lp[i] = acc
mix = np.tanh(lp*1.5)
mix *= np.minimum(1, t/0.03)
mix *= np.minimum(1, np.clip((dur-t)/1.4, 0, 1)*1.2)
mix = mix/np.max(np.abs(mix))*0.88
w = wave.open("/tmp/dub-intro-v2.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh"%N, *(mix*32767).astype(np.int16))); w.close()
print("dub v2 written")
