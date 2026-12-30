"""Build the What is Refraction? episode (Ep33) end to end.

Chain: make_clips.py (animated diagrams + plates) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs) -> join_umbrella.py (finals with 8 mov_text streams).

Re-cut Dec 26, 2026 (Light and Perception split): former beats 3–4
moved to episodes/dispersion/ (Ep34) and episodes/total-internal-reflection/ (Ep35).
Narration takes live in audio-umbrella/ (recorded with
build-tools/umbrella_record.py); sentence timings in timings.json
(make_timings.py, ASR-measured). Beats: 2 (split re-cut).
"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("make_clips.py", "build_umbrella.py", "make_subtitles.py",
             "join_umbrella.py"):
    print(f"=== {step} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
print("REFRACTION EPISODE BUILD DONE")
