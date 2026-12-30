"""Build the What is Interference? episode (Ep37) end to end.

Two beats since the Dec 26, 2026 Light and Perception split:
the former beats 3–4 now form What is Thin-Film Interference?
(Ep38, episodes/thin-film-interference/). Beat 1 was re-recorded
with the corrected close (one device here; two more next episode).

Chain: make_clips.py (animated diagrams + plates) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs) -> join_umbrella.py (finals with 8 mov_text streams).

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
print("INTERFERENCE EPISODE BUILD DONE")
