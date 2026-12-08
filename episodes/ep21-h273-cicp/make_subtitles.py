#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 21 — What is H.273 / CICP?,
in 8 languages.

English sentences come from panels.DISPLAY. Translations are taken
sentence-aligned 1:1 from the episode's script.<lang>.md files
(fr/es/it/pt-br/pt-pt/zh/pa — final, owner-side texts; this script
READS them and never rewrites them). Spanish is neutral tú; pt-BR
and pt-PT are genuinely different tracks. NO Hindi track (Ep16-20
precedent; Hindi is the owner's separate call).

Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py). English
chunks start at their first word's measured onset; other languages
share their sentence's window by word count (character count for
zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations (fitted take + TAIL_PAD,
computed analytically exactly as build_umbrella derives them).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in
panels.py, so both caption forms carry identical cue texts for
English): a cue never crosses a sentence boundary, and a sentence
too long for one cue breaks only at a clause boundary.

Outputs: subtitles/ep21-h273-cicp.<lang>.srt for all 8 languages
(timed against the PLAIN cut) plus subtitles/h273.<lang>.studio.srt
shifted by the intro card's duration for YouTube Studio upload.
Run AFTER make_timings.py; segment files are not required.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
SLUG = "ep21-h273-cicp"
ATEMPO = 0.92

EN = [panels.split_sentences(t) for t in panels.DISPLAY]


def split_i18n(text):
    """Sentence split for the translated scripts: terminators are
    . ! ? (followed by space/end), the Punjabi danda ।, and the CJK
    full-width 。！？ (no following space). Internal periods inside
    tokens like H.273 / BT.709 never split (not followed by space)."""
    parts = re.split(r"(?<=[.!?।])\s+|(?<=[。！？])", text.strip())
    return [p.strip() for p in parts if p.strip()]


def load_lang(lang):
    path = os.path.join(HERE, f"script.{lang}.md")
    txt = open(path, encoding="utf-8").read()
    beats = []
    for m in re.finditer(r"## Beat \d+ — [^\n]*\n\"(.*?)\"\s*(?=\n## |\Z)",
                         txt, re.S):
        body = " ".join(m.group(1).split())
        beats.append(split_i18n(body))
    assert len(beats) == len(EN), f"{lang}: {len(beats)} beats"
    for i, (a, b) in enumerate(zip(EN, beats)):
        assert len(a) == len(b), \
            f"{lang} beat {i + 1}: EN {len(a)} sentences vs {len(b)}"
    return beats


LANGS = {"en": EN}
for _lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
    LANGS[_lang] = load_lang(_lang)


def _probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", p],
                       capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


def seg_durs():
    ds = []
    for beat in range(1, len(panels.DISPLAY) + 1):
        a = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
        ds.append(_probe(a) / ATEMPO + panels.TAIL_PAD.get(beat, 0.0))
    return ds


def srt_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def weight(lang, s):
    return len(s) if lang == "zh" else len(s.split())


def sent_chunks(sentence, lang):
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return panels.cue_chunks(sentence, lang, measure)


def main():
    ds = seg_durs()
    stats = {}
    timed = {}
    for lang, beats in LANGS.items():
        cues, t0, n = [], 0.0, 0
        lang_timed = []
        for bi, sents in enumerate(beats):
            wins = panels.sentence_windows(
                bi, ds[bi] - panels.TAIL_PAD.get(bi + 1, 0.0))
            for si, s in enumerate(sents):
                chunks = sent_chunks(s, lang)
                w0, w1, _ = wins[si]
                if lang == "en":
                    bounds = panels.chunk_bounds(chunks, wins[si])
                else:
                    tot = sum(weight(lang, c) for c in chunks)
                    bounds, t = [], w0
                    for c in chunks:
                        d = (w1 - w0) * weight(lang, c) / tot
                        bounds.append((t, t + d))
                        t += d
                for (b0, b1), c in zip(bounds, chunks):
                    n += 1
                    cues.append(f"{n}\n{srt_time(t0 + b0)} --> "
                                f"{srt_time(t0 + b1)}\n{c}\n")
                    lang_timed.append((t0 + b0, t0 + b1, c))
            t0 += ds[bi]
        with open(os.path.join(SUBS, f"{SLUG}.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        timed[lang] = lang_timed
        print(lang, "cues", n, "last end", srt_time(t0))
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    for lang, lt in timed.items():
        with open(os.path.join(SUBS, f"h273.{lang}.studio.srt"), "w") as f:
            f.write("\n".join(
                f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
                for i, (a, b, c) in enumerate(lt, 1)))
    print("studio srts offset", off)
    print("STATS", stats)


if __name__ == "__main__":
    main()
