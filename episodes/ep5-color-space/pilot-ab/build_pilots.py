#!/usr/bin/env python3
"""Build the A/B pilot segments (PILOT ONLY — writes only in pilot-ab/).

Mirrors episodes/ep5-color-space/build_umbrella.py's segment chain:
landscape seg = pilot clip + narration (atempo 0.92, measured loudnorm
chain copied verbatim below) cut to dur(audio)/0.92; portrait pseg =
the production panels.py frame for the beat with the pilot seg
composited as the 672x378 card at (24,158) and the beat's burned
captions (panels/beatN.ass, read-only) via the subtitles filter with
the bundled fonts dir. Production files are only READ (panels frame,
ass, audio), never written.
"""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(HERE)
ATEMPO = 0.92

def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])

COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"

def _loudnorm_stats(path):
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])

def loudnorm_fc(audio):
    """Copied verbatim from build_umbrella.py (measured loudnorm chain)."""
    base = COMP + ",loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
    try:
        probe = subprocess.run(
            ["ffmpeg", "-i", audio, "-af",
             f"atempo={ATEMPO},{COMP},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
             "-f", "null", "-"], capture_output=True, text=True)
        err = probe.stderr
        i = err.rfind('"input_i"')
        m = json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])
        ln = ("loudnorm=I=-16:TP=-1.5:LRA=11"
              f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
              f":measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}"
              f":offset={m['target_offset']}:linear=true")
        frag = COMP + "," + ln + ",aresample=48000"
        tmp = os.path.join(HERE, f".lnprobe-{os.getpid()}.m4a")
        try:
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-i", audio, "-af",
                 f"atempo={ATEMPO},{COMP},{ln},aresample=48000",
                 "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                 tmp], check=True, capture_output=True)
            o = _loudnorm_stats(tmp)
            resid = -16.0 - float(o["input_i"])
            cap = -1.6 - float(o["input_tp"])
            corr = max(0.0, min(resid, cap))
            if corr >= 0.15:
                frag += f",volume={corr:+.2f}dB"
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        return frag
    except Exception:
        return base

XFADE = 0.8
def loop_fc(clip, target, slowed=1.0, out="v"):
    """Copied verbatim from build_umbrella.py (loop + xfade joins)."""
    L = dur(clip) * slowed
    pre = f"setpts={slowed}*PTS," if slowed != 1.0 else ""
    if target <= L + 0.05:
        return f"[0:v]{pre}fps=30[{out}]"
    n = 2
    while n * L - (n - 1) * XFADE < target:
        n += 1
    parts = [f"[0:v]{pre}fps=30,split={n}"
             + "".join(f"[s{i}]" for i in range(n))]
    cur, curlen = "[s0]", L
    for i in range(1, n):
        lbl = f"[x{i}]"
        parts.append(f"{cur}[s{i}]xfade=transition=fade:"
                     f"duration={XFADE}:offset={curlen - XFADE:.3f}{lbl}")
        cur, curlen = lbl, curlen + L - XFADE
    parts.append(f"{cur}setpts=PTS-STARTPTS[{out}]")
    return ";".join(parts)

JOBS = [("A", 2, "pilotA-beat2-clip.mp4", "pilotA-beat2-landscape.mp4", "pilotA-beat2-portrait.mp4"),
        ("B", 3, "pilotB-beat3-clip.mp4", "pilotB-beat3-landscape.mp4", "pilotB-beat3-portrait.mp4")]

for tag, beat, clipf, landf, portf in JOBS:
    clip = os.path.join(HERE, clipf)
    audio = os.path.join(EP, "audio-umbrella", f"beat{beat}.mp3")
    d = dur(audio) / ATEMPO
    seg = os.path.join(HERE, f".seg{tag}.mp4")
    run(["ffmpeg", "-y", "-i", clip, "-i", audio,
         "-filter_complex", loop_fc(clip, d) + f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", seg])
    os.replace(seg, os.path.join(HERE, landf))
    print("landscape pilot", landf, f"{dur(os.path.join(HERE, landf)):.3f}s")
    frame = os.path.join(EP, "panels", f"beat{beat}.png")
    fontsdir = os.path.abspath(os.path.join(EP, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    ass = os.path.join(EP, "panels", f"beat{beat}.ass").replace(":", "\\:")
    run(["ffmpeg", "-y", "-loop", "1", "-i", frame, "-i", os.path.join(HERE, landf),
         "-filter_complex",
         f"[1:v]scale=672:378[card];[0:v][card]overlay=24:158[v1];"
         f"[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v]",
         "-map", "[v]", "-map", "1:a", "-t", f"{d:.3f}",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
         os.path.join(HERE, portf)])
    print("portrait pilot", portf, f"{dur(os.path.join(HERE, portf)):.3f}s")
print("PILOT SEGMENTS DONE")
