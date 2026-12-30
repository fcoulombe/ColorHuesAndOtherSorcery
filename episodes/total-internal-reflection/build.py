"""Build the What is Total Internal Reflection? episode (Ep35) end to end.

Chain: make_clips.py (animated diagrams + plates) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs) -> join_umbrella.py (finals with 8 mov_text streams).

Split off Dec 26, 2026 from What is Refraction? (Light and Perception
split). The beat is inherited verbatim from the former Refraction beat 4;
make_clips.py adds a new cinematic opening over clips/plate-trapped.mp4.
Narration takes live in audio-umbrella/ (recorded with
build-tools/umbrella_record.py); sentence timings in timings.json
(make_timings.py, ASR-measured). Beats: 1 (split build).
"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("make_clips.py", "build_umbrella.py", "make_subtitles.py",
             "join_umbrella.py"):
    print(f"=== {step} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
print("TOTAL INTERNAL REFLECTION EPISODE BUILD DONE")
