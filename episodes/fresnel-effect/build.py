"""Build the What is the Fresnel Effect? episode (Ep32, 2 beats) end to end.

Chain: make_clips.py (animated diagrams + plates) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs) -> join_umbrella.py (finals with 8 mov_text streams).

Split Dec 26, 2026 from Reflection beats 3-4: narration takes,
timings and translations are inherited verbatim from that episode;
beat 1 carries a new cinematic grazing-angle opening.

Narration takes live in audio-umbrella/ (recorded with
build-tools/umbrella_record.py); sentence timings in timings.json
(make_timings.py, ASR-measured).
"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("make_clips.py", "build_umbrella.py", "make_subtitles.py",
             "join_umbrella.py"):
    print(f"=== {step} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
print("FRESNEL EFFECT EPISODE BUILD DONE")
