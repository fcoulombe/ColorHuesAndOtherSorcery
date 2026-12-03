#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level SRT subtitles for Episode 4 in 7 languages.

Method: each beat's narration is split into sentences; every sentence is
then chunked by panels.cue_chunks (shared with the burned portrait .ass
in panels.py): a cue never crosses a sentence boundary, and a sentence
too long for one cue (84 chars / 2 lines; 36 chars for zh) breaks only at
a clause boundary. Cues get a share of the beat's final segment duration
(out/seg_durs.json, from build.py) proportional to their word count
(character count for zh). Beat offsets accumulate across the plain
episode (no sting/title). English comes from panels.DISPLAY; other
languages from script.<lang>.md, whose beats are sentence-aligned 1:1
with the English.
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
STEM = "ep4-lms-pantone-xyz"
LANGS = ["en", "fr", "es", "it", "pt", "zh", "pa"]


def split_sentences(text):
    parts = re.split(r"(?<=[.!?\u0964])\s+|(?<=[\u3002\uff1f])", text.strip())
    return [p.strip() for p in parts if p.strip()]


def words(sentence, lang):
    if lang == "zh":
        return max(1, len(re.sub(r"\s+", "", sentence)))
    return max(1, len(sentence.split()))


def beats_from_md(lang):
    t = open(os.path.join(HERE, f"script.{lang}.md"), encoding="utf-8").read()
    return re.findall(r'^"(.*?)"', t, re.S | re.M)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


seg = json.load(open(os.path.join(HERE, "out", "seg_durs.json")))
seg_durs = [seg[str(i)] for i in range(1, 7)]

texts = {"en": panels.DISPLAY}
for lang in LANGS[1:]:
    texts[lang] = beats_from_md(lang)

def beat_sents(beat_text, lang):
    """Sentences of one beat. English uses the shared
    panels.split_sentences (the same splitter as the burned .ass);
    other languages keep the local splitter — it also handles the
    Punjabi danda and CJK full stops — and then pass through
    panels.split_sentences for quote rejoining."""
    if lang == "en":
        return panels.split_sentences(beat_text)
    return [s2 for s in split_sentences(beat_text)
            for s2 in panels.split_sentences(s)]


def beat_chunks(beat_text, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat_sents(beat_text, lang)
            for c in panels.cue_chunks(s, lang, measure)]


counts = {}
all_cues = {}
for lang in LANGS:
    beats = texts[lang]
    assert len(beats) == 6, (lang, len(beats))
    cues = []
    offset = 0.0
    for bi, beat_text in enumerate(beats):
        chunks = beat_chunks(beat_text, lang)
        total = sum(words(c, lang) for c in chunks)
        t = offset
        for c in chunks:
            d = seg_durs[bi] * words(c, lang) / total
            cues.append((t, t + d, c))
            t += d
        offset += seg_durs[bi]
    counts[lang] = [len(beat_sents(b, lang)) for b in beats]
    all_cues[lang] = cues
    lines = []
    for i, (a, b, s) in enumerate(cues, 1):
        lines.append(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n")
    path = os.path.join(SUBS, f"{STEM}.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(lang, "cues:", len(cues), "per-beat:", counts[lang],
          "last end:", srt_time(cues[-1][1]))

ref = counts["en"]
for lang in LANGS:
    assert counts[lang] == ref, (lang, counts[lang], ref)
print("cue counts identical across languages:", sum(ref), "cues total")
print("sum seg_durs:", sum(seg_durs))
