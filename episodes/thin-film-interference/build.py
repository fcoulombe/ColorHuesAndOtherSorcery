"""Build the What is Thin-Film Interference? episode (Ep38) end to end.

Split Dec 26, 2026 from What is Interference? (Ep37): beat 2 is
the former Interference beat 4, inherited verbatim; beat 1 is the
former beat 3, re-recorded with one seam fix ("Episode Seventy-Two
left a problem on the table" -> "The Fresnel effect left a problem
on the table").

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
print("THIN-FILM INTERFERENCE EPISODE BUILD DONE")
