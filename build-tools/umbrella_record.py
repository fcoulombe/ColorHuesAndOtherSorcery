#!/usr/bin/env python3
"""Record an episode's narration with the Rueful Umbrella voice.

Usage: python3 umbrella_record.py <episode_dir>
Reads panels.NARR from the episode folder (the exact TTS texts used for
the delivered Helio version), maps them 1:1 onto the segment filenames
found in audio/ (beatN.mp3 / chN.mp3, natural order), and records each
into audio-umbrella/ with voice avocado_v2:vd2_somber_umbrella.
Idempotent: segments already recorded (>10 KB) are skipped.
"""
import os
import re
import subprocess
import sys

VOICE = "avocado_v2:vd2_somber_umbrella"
TTS = os.environ.get("CHAOS_TTS_BIN", "tts")  # external TTS CLI; voice synthesis is not part of this repo


def natural_key(name):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", name)]


def main():
    ep = os.path.abspath(sys.argv[1])
    sys.path.insert(0, ep)
    import panels  # noqa: E402  (draws portrait frames on import; harmless)

    narr = list(panels.NARR)
    aud_dir = os.path.join(ep, "audio")
    out_dir = os.path.join(ep, "audio-umbrella")
    os.makedirs(out_dir, exist_ok=True)
    files = sorted((f for f in os.listdir(aud_dir) if f.endswith(".mp3")),
                   key=natural_key)
    assert len(files) == len(narr), \
        f"segment count mismatch: audio/ has {len(files)}, NARR has {len(narr)}"
    for name, text in zip(files, narr):
        dst = os.path.join(out_dir, name)
        if os.path.exists(dst) and os.path.getsize(dst) > 10000:
            print("skip (exists)", name)
            continue
        subprocess.run([TTS, "--text", text, "--voice", VOICE,
                        "--output", dst], check=True, capture_output=True)
        print("recorded", name, os.path.getsize(dst), "bytes")
    print("RECORD DONE", ep)


if __name__ == "__main__":
    main()
