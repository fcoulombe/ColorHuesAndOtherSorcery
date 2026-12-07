"""Build Episode 18 — What is HDR10 and HDR10+? end to end.

Chain: make_clips.py (animated diagrams, landscape) ->
make_portrait_clips.py (native portrait clips) -> build_umbrella.py
(segments, plains, intro/outro) -> make_subtitles.py (8-language
SRTs + Studio SRTs) -> join_umbrella.py (finals with mov_text
streams).

Narration takes live in audio-umbrella/ (record with
build-tools/umbrella_record.py episodes/ep18-hdr10-hdr10plus);
sentence timings in timings.json (make_timings.py, ASR-measured).
"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for step in ("make_clips.py", "make_portrait_clips.py",
             "build_umbrella.py", "make_subtitles.py",
             "join_umbrella.py"):
    print(f"=== {step} ===", flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, step)], check=True)
print("EPISODE 18 BUILD DONE")
