# Fallback driver: identical to make_timings.main() but the ASR
# model is faster-whisper "tiny" instead of "small" — the small
# model was OOM-killed 6x on the contended VM (Dec 21, 2026).
# Alignment logic, cache format and timings.json are make_timings'
# own; only the model size differs. Flagged in manifest.md.
import sys, os, json, subprocess
EP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EP)
os.chdir(EP)
import make_timings as mt

mt.CACHE = "/tmp/gaussian-blur-asr-cache-tiny"
os.makedirs(mt.CACHE, exist_ok=True)

def asr_words_tiny(beat):
    src = os.path.join(EP, "audio-umbrella", f"beat{beat}.mp3")
    st = os.stat(src)
    cache = os.path.join(mt.CACHE, f"beat{beat}-{st.st_size}-{int(st.st_mtime)}.json")
    if os.path.exists(cache):
        return json.load(open(cache))
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)}
             for s in segs for w in (s.words or [])]
    json.dump(words, open(cache, "w"))
    return words

mt.asr_words = asr_words_tiny
mt.main()
print("TINY TIMINGS DONE")
