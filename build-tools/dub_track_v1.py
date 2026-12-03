import numpy as np
sr = 44100
dur = 14.0
t = np.arange(int(sr*dur))/sr
out = np.zeros_like(t)
bpm = 72.0
beat = 60.0/bpm

def env_adsr(n, a=0.01, d=0.08, s=0.7, r=0.15, sr=sr):
    e = np.ones(n); ai=int(a*sr); di=int(d*sr); ri=int(r*sr)
    if ai>0: e[:ai] = np.linspace(0,1,ai)
    if di>0: e[ai:ai+di] = np.linspace(1,s,di)
    e[ai+di:n-ri] = s
    if ri>0: e[n-ri:] = np.linspace(s,0,ri)
    return e

def add(start, sig):
    i = int(start*sr); j = min(len(out), i+len(sig))
    out[i:j] += sig[:j-i]

def melodica_note(freq, start, length, vol=0.30):
    n = int(length*sr); tt = np.arange(n)/sr
    vib = 1 + 0.006*np.sin(2*np.pi*5.2*tt) * np.minimum(1, tt/0.12)
    ph = 2*np.pi*freq*np.cumsum(vib)/sr
    # reed-like: odd+even harmonics, breathy
    sig = (np.sin(ph) + 0.55*np.sin(2*ph) + 0.30*np.sin(3*ph) + 0.16*np.sin(4*ph) + 0.07*np.sin(5*ph))
    sig += 0.05*np.random.randn(n)*np.exp(-tt*8)  # breath attack
    e = env_adsr(n, a=0.03, d=0.06, s=0.85, r=min(0.25, length*0.4))
    add(start, vol*sig*e)

def bass_note(freq, start, length, vol=0.50):
    n = int(length*sr); tt = np.arange(n)/sr
    sig = np.sin(2*np.pi*freq*tt) + 0.35*np.sin(4*np.pi*freq*tt) + 0.1*np.sin(6*np.pi*freq*tt)
    e = np.exp(-tt*1.4)*0.6 + 0.4*np.exp(-tt*0.4)
    add(start, vol*sig*e[:n] if len(e)>=n else np.pad(e,(0,n-len(e))))

def skank(start, freqs, vol=0.10):
    n = int(0.22*sr); tt = np.arange(n)/sr
    sig = np.zeros(n)
    for f in freqs:
        sig += np.sin(2*np.pi*f*tt) + 0.4*np.sin(4*np.pi*f*tt)
    add(start, vol*sig*np.exp(-tt*14))

def kick(start, vol=0.55):
    n = int(0.28*sr); tt = np.arange(n)/sr
    f = 120*np.exp(-tt*22)+45
    add(start, vol*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*10))

def hat(start, vol=0.06, open_=False):
    n = int((0.16 if open_ else 0.05)*sr)
    noise = np.random.randn(n)
    hp = np.diff(np.concatenate([[0], noise]))
    add(start, vol*hp*np.exp(-np.arange(n)/sr*(30 if open_ else 90)))

def rim(start, vol=0.16):
    n = int(0.09*sr); tt = np.arange(n)/sr
    add(start, vol*(np.sin(2*np.pi*1720*tt)+0.6*np.sin(2*np.pi*2380*tt))*np.exp(-tt*70))

# Chords: Am - Am - Dm - Am  (roots A2, D3)
A2, D3, F3, C3, E3 = 110.0, 146.83, 174.61, 130.81, 164.81
Am = [220.0, 261.63, 329.63]; Dm = [293.66, 349.23, 440.0]
roots = [A2, A2, D3, A2]
chords = [Am, Am, Dm, Am]
bar = 4*beat
for b in range(4):
    bs = b*bar
    if bs >= dur: break
    # one-drop-ish: kick on beat 3, rim on 3, bass pattern syncopated
    kick(bs+2*beat); rim(bs+2*beat)
    kick(bs+0*beat, 0.35)
    for k in range(8): hat(bs+k*beat/2, 0.05 if k%2 else 0.035, open_=(k==7))
    # bass: root on 1, the "and of 2", 3, 4-ish dub pattern
    for off, ln in [(0,0.9),(1.5,0.4),(2,0.9),(3.25,0.5)]:
        bass_note(roots[b], bs+off*beat, ln*beat)
    bass_note(roots[b]*1.5, bs+3.75*beat, 0.25*beat, 0.3)
    # skank on offbeats 2 and 4
    skank(bs+1*beat, chords[b]); skank(bs+3*beat, chords[b])

# Melodica riff (Augustus Pablo style, A minor) - enters at bar 1 beat 1
# notes: A4 C5 E5 A5 G5 E5 D5 E5 | C5 D5 E5 (hold)
riff = [
    (0.0, 440.00, 0.9), (1.0, 523.25, 0.45), (1.5, 659.25, 0.45), (2.0, 880.00, 0.9),
    (3.0, 783.99, 0.45), (3.5, 659.25, 0.45),
    (4.0, 587.33, 0.9), (5.0, 659.25, 0.9), (6.0, 523.25, 0.45), (6.5, 587.33, 0.45),
    (7.0, 659.25, 1.8),
    (8.5, 440.00, 0.45), (9.0, 523.25, 0.45), (9.5, 587.33, 0.45), (10.0, 659.25, 1.4),
    (11.75, 587.33, 0.4), (12.25, 523.25, 0.4), (12.75, 440.00, 1.1),
]
for off, f, ln in riff:
    melodica_note(f, off*beat, ln*beat)

# Dub echo on the whole mix: dotted-eighth feedback delay + a touch of plate-ish repeats
sig = out.copy()
d1 = int(0.75*beat*sr)  # dotted eighth
for gain, dl in [(0.34, d1), (0.20, 2*d1), (0.11, 3*d1)]:
    sig[dl:] += gain*out[:-dl]
# gentle master fade in/out
sig *= np.minimum(1, t/0.05)
fade = np.clip((dur-t)/1.2, 0, 1); sig *= np.minimum(1, fade+0.0)
sig = np.tanh(sig*1.1)
sig = sig/np.max(np.abs(sig))*0.85
import wave, struct
w = wave.open("/tmp/dub-intro-full.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(struct.pack("<%dh"%len(sig), *(sig*32767).astype(np.int16))); w.close()
print("dub track written", dur, "s")
