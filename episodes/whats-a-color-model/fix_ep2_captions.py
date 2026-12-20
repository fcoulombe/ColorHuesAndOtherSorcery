#!/usr/bin/env python3
"""Regenerate panels/ch1..ch6.ass for ep2 with caption timing matched to the
NEW (Rueful Umbrella) narration segments in out/seg/segN.mp4.

panels.py generates the .ass files from a hardcoded DURS list (the old Helio
chapter durations). This script keeps panels.py's timing convention
(span = DURATION-1.0 starting at t=0.3, word-share distribution) but
measures DURATION from the actual new segment files, and — since the
Nov 27, 2026 caption rollout — builds the cues with the shared
sentence-aware system in caption_sys.py (a cue never crosses a sentence
boundary; long sentences break only at clause boundaries; Inter SemiBold
on a rounded backing box; display spellings, e.g. "R G B" -> "RGB").
NARR is parsed out of panels.py with ast so importing panels.py (which
writes panel PNGs to /tmp/pn with old DURS) is avoided.

Original .ass files are preserved as panels/chN.ass.helio-bak.
"""
import ast
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import caption_sys  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PANELS = os.path.join(HERE, "panels")
SEG = os.path.join(HERE, "out", "seg")


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def load_narr():
    src = open(os.path.join(HERE, "panels.py")).read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "NARR" for t in node.targets):
            return ast.literal_eval(node.value)
    raise RuntimeError("NARR not found in panels.py")


def ts(sec):
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s2 = sec % 60
    return f"{h}:{m:02d}:{s2:05.2f}"


def build_ass(narr_text, duration):
    # Sentence-aware cues from the shared caption system (caption_sys.py):
    # display spellings, a cue never crosses a sentence boundary, long
    # sentences break only at clause boundaries. Timing keeps the
    # episode's convention: span = duration-1.0 starting at t=0.3,
    # distributed by word share.
    text = caption_sys.display_text(narr_text)
    cues = []
    for s in caption_sys.split_sentences(text):
        cues.extend(caption_sys.cue_chunks(
            s, "en", measure=lambda t: len(caption_sys.cap_lines(t))))
    total_words = sum(len(c.split()) for c in cues)
    tcur = 0.3
    span = duration - 1.0
    evts = []
    for c in cues:
        cd = span * len(c.split()) / total_words
        evts.extend(caption_sys.cue_events(c, tcur, tcur + cd, ts))
        tcur += cd
    return caption_sys.HDR + "\n".join(evts) + "\n"


def main():
    narr = load_narr()
    assert len(narr) == 6, len(narr)
    for i in range(6):
        seg = os.path.join(SEG, f"seg{i + 1}.mp4")
        d = dur(seg)
        dst = os.path.join(PANELS, f"ch{i + 1}.ass")
        bak = dst + ".helio-bak"
        if not os.path.exists(bak):
            shutil.copy2(dst, bak)
        ass = build_ass(narr[i], d)
        with open(dst, "w") as f:
            f.write(ass)
        last_end = ass.strip().splitlines()[-1].split(",")[2]
        print(f"ch{i + 1}: seg duration {d:.3f}s -> span 0.30..{last_end} "
              f"(backup: {os.path.basename(bak)})")


if __name__ == "__main__":
    main()
