#!/usr/bin/env python3
"""ASR-anchored caption timings for the What is White Balance? episode

Why this exists (Nov 30, 2026): the burned portrait captions and the
SRTs were timed by word share — every cue got a slice of its beat
proportional to its word count, assuming the narrator speaks at a
perfectly uniform rate, and the slice was taken over the full segment
duration INCLUDING the beat's TAIL_PAD silence. The narrator's pace is
not uniform (measured sentence-level errors up to +4.0 s late in beat
5 and -2.1 s early in beat 6 against faster-whisper ground truth on
the shipped finals), and the pad stretch added up to +0.7 s more.
The owner reported the baked subtitles "seem a little late".

This script measures the real sentence/word onsets: it ASRs each
narration take (audio-umbrella/beatN.mp3, faster-whisper, word
timestamps), aligns the DISPLAY script to the ASR word stream at
character level (both sides expanded to spoken form — digit tokens
like "709" / "12.92" become "seven oh nine" / "twelve point nine
two" — so tokenisation differences and ASR number formats wash out),
and writes timings.json: per beat, per sentence, the fitted-timeline
(take time / ATEMPO) start/end plus the start of every DISPLAY word.
panels.write_ass() and make_subtitles.py consume it; without it they
fall back to word share over the speech duration (pad excluded).

Run with the ASR venv python (faster-whisper is VM tooling; the Mac
build only consumes timings.json):
  ~/workspace/.whisper-venv/bin/python make_timings.py
ASR word streams are cached under /tmp/openexr-asr-cache/ keyed by take
file size+mtime, so re-runs after a script edit are fast; a re-recorded
take invalidates its cache entry automatically.
"""
import difflib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
try:
    import PIL  # noqa: F401
except ImportError:
    # The ASR venv has no PIL; panels.py imports it at module level but
    # this script only needs panels.DISPLAY / split_sentences (pure
    # data / regex), so stub the PIL modules out.
    import types
    for name in ("PIL", "PIL.Image", "PIL.ImageDraw", "PIL.ImageFont"):
        m = types.ModuleType(name)
        m.__path__ = []
        sys.modules[name] = m
    sys.modules["PIL"].Image = sys.modules["PIL.Image"]
    sys.modules["PIL"].ImageDraw = sys.modules["PIL.ImageDraw"]
    sys.modules["PIL"].ImageFont = sys.modules["PIL.ImageFont"]
import panels  # noqa: E402

ATEMPO = 0.92  # build_umbrella.py applies atempo=0.92 to every take
CACHE = "/tmp/iso-invariance-asr-cache"
os.makedirs(CACHE, exist_ok=True)

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven",
        "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
        "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
        "eighty", "ninety"]


def _two_digit(n):
    if n < 20:
        return [ONES[n]]
    t, o = divmod(n, 10)
    return [TENS[t]] + ([ONES[o]] if o else [])


def _int_words(n):
    if n < 100:
        return _two_digit(n)
    h, r = divmod(n, 100)
    w = [ONES[h], "hundred"]
    return w + (_two_digit(r) if r else [])


def _expand_number(p):
    if p.endswith("."):  # ASR token "2084." — the dot is punctuation
        p = p[:-1]
    if p == "2084":  # ST 2084 is spoken "twenty eighty-four" in the take
        return ["twenty", "eighty", "four"]
    if p == "2020":  # the narrator says "twenty twenty", not a year reading
        return ["twenty", "twenty"]
    # ISO episode (Dec 20, 2026): the ASR writes these as digits while
    # the take speaks them as words; expand to the spoken forms or the
    # aligner crashes in _int_words (ONES[58] for 5800).
    if p == "5800":  # "I S O fifty-eight hundred"
        return ["fifty", "eight", "hundred"]
    if p == "6400":  # "sixty-four hundred"
        return ["sixty", "four", "hundred"]
    if p == "5000":  # "five thousand"
        return ["five", "thousand"]
    if p == "10000":  # "ten thousand"
        return ["ten", "thousand"]
    if p == "800":  # "eight hundred" (not the digit-by-digit code read)
        return ["eight", "hundred"]
    if p == "100":  # "a hundred"
        return ["a", "hundred"]
    if "." in p:
        ip, fp = p.split(".", 1)
        w = _int_words(int(ip)) if ip else ["zero"]
        return w + ["point"] + [ONES[int(d)] for d in fp]
    n = int(p)
    if len(p) == 3:  # codes are read digit by digit: 709 -> seven oh nine
        return ["oh" if d == "0" else ONES[int(d)] for d in p]
    if len(p) == 4 and 1000 <= n <= 1999:  # years: 1996 -> nineteen ninety six
        hi, lo = divmod(n, 100)
        w = _two_digit(hi)
        if lo == 0:
            w += ["hundred"]
        elif lo < 10:
            w += ["oh", ONES[lo]]
        else:
            w += _two_digit(lo)
        return w
    if len(p) == 4 and 2000 <= n <= 2099:  # years: 2003 -> two thousand and three
        # (added for this episode, Dec 20, 2026: the inherited table
        # fell through to _int_words here and crashed on ONES[20];
        # the take speaks 2003 exactly this way)
        lo = n - 2000
        w = ["two", "thousand"]
        if lo:
            w += ["and"] + _two_digit(lo)
        return w
    return _int_words(n)


def expand_token(tok):
    """One raw token -> its spoken-form words (lowercase letters only)."""
    out = []
    for part in re.findall(r"[a-z]+|[0-9]+(?:\.[0-9]*)?|\.[0-9]+", tok.lower()):
        out.extend([part] if part[0].isalpha() else _expand_number(part))
    return out


def asr_words(beat):
    src = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
    st = os.stat(src)
    cache = os.path.join(CACHE, f"beat{beat}-{st.st_size}-{int(st.st_mtime)}.json")
    if os.path.exists(cache):
        return json.load(open(cache))
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)}
             for s in segs for w in (s.words or [])]
    json.dump(words, open(cache, "w"))
    return words


def align_beat(beat):
    """-> (speech_end_fitted, [ {start, end, word_starts} per sentence ])"""
    words = asr_words(beat)
    # ASR char stream: char -> asr word index
    a_chars, a_owner = [], []
    for wi, w in enumerate(words):
        exp = "".join(expand_token(w["w"]))
        a_chars.append(exp)
        a_owner.extend([wi] * len(exp))
    a_str = "".join(a_chars)
    # script char stream: char -> (sentence idx, word idx within sentence)
    sentences = panels.split_sentences(panels.DISPLAY[beat - 1])
    s_chars, s_owner = [], []
    for si, sent in enumerate(sentences):
        for di, dw in enumerate(sent.split()):
            exp = "".join(expand_token(dw))
            s_chars.append(exp)
            s_owner.extend([(si, di)] * len(exp))
    s_str = "".join(s_chars)
    blocks = difflib.SequenceMatcher(None, s_str, a_str,
                                     autojunk=False).get_matching_blocks()
    # anchor char position in script -> asr char position
    def map_char(a0):
        prev = None
        for (i, j, n) in blocks:
            if n and i <= a0 < i + n:
                return j + (a0 - i)
            if i + n <= a0:
                prev = (i, j, n)
        if prev is not None:  # first unmatched asr char after prev block
            return prev[1] + prev[2]
        return blocks[0][1] if blocks else 0
    # char offset of each script word
    sent_words = []  # per sentence: [(char_start, n_chars)]
    pos = 0
    for si, sent in enumerate(sentences):
        lst = []
        for dw in sent.split():
            n = len("".join(expand_token(dw)))
            lst.append((pos, n))
            pos += n
        sent_words.append(lst)
    speech_end = words[-1]["e"] / ATEMPO
    out, last = [], 0.0
    for si, lst in enumerate(sent_words):
        starts = []
        for (c0, _n) in lst:
            b = map_char(c0)
            wi = a_owner[min(b, len(a_owner) - 1)] if a_owner else 0
            t = words[wi]["s"] / ATEMPO
            starts.append(max(t, last))  # monotone
            last = starts[-1]
        out.append({"start": starts[0], "word_starts": starts})
    for si, s in enumerate(out):
        s["end"] = out[si + 1]["start"] if si + 1 < len(out) else speech_end
    return speech_end, out


def main():
    beats = []
    for beat in range(1, len(panels.DISPLAY) + 1):
        speech_end, sents = align_beat(beat)
        beats.append({"speech_end": round(speech_end, 3),
                      "sentences": [{"start": round(s["start"], 3),
                                     "end": round(s["end"], 3),
                                     "word_starts": [round(t, 3) for t in s["word_starts"]]}
                                    for s in sents]})
        print(f"beat{beat}: speech_end {speech_end:.3f}  sentences "
              f"{len(sents)}  first starts "
              f"{[round(s['start'], 2) for s in sents[:3]]} ...")
    with open(os.path.join(HERE, "timings.json"), "w") as f:
        json.dump({"atempo": ATEMPO, "source": "make_timings.py (faster-whisper small, word timestamps)",
                   "beats": beats}, f, indent=1)
    print("wrote timings.json")


if __name__ == "__main__":
    main()
