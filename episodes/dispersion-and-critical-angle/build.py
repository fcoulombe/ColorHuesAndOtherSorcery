"""Build the What is Refraction: Dispersion and Critical Angle? episode (Ep34) end to end.

Chain: make_clips.py (animated diagrams + plates) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs) -> join_umbrella.py (finals with 8 mov_text streams).

MERGED Dec 27, 2026 (Refraction merge pass) from What is Dispersion?
(beat 1) and What is the Critical Angle? (beat 2) — themselves split off
What is Refraction? on Dec 26, 2026. Narration inherited verbatim.
Narration takes live in audio-umbrella/ (recorded with
build-tools/umbrella_record.py); sentence timings in timings.json
(make_timings.py, ASR-measured). Beats: 2 (merged build).
"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("make_clips.py", "build_umbrella.py", "make_subtitles.py",
             "join_umbrella.py"):
    print(f"=== {step} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
print("DISPERSION AND CRITICAL ANGLE EPISODE BUILD DONE")
