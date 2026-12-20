#!/usr/bin/env python3
"""Targeted rebuild after layout fixes: clips land2/land5/port5, segs 2/5,
pseg5, both concats, all sting joins (titles already built)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_clips as mc
import panels
OUT = os.path.join(HERE, "out"); SEG = os.path.join(OUT, "seg"); PSEG = os.path.join(OUT, "pseg")
SHARED = os.path.abspath(os.path.join(HERE, "..", "..", "episode"))
ATEMPO = 0.92
def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def dur(path):
    o = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",path],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
mc.render(2, 1280, 720, os.path.join(mc.CLIPS, "beat2.mp4"))
mc.render(5, 1280, 720, os.path.join(mc.CLIPS, "beat5.mp4"))
mc.render(5, 720, 1280, os.path.join(mc.CLIPS, "portrait", "beat5.mp4"))
SEG_HDR_FILTER = ("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,"
                  "fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")
seg_durs = {}
for beat in (2, 5):
    clip = os.path.join(HERE, "clips", f"beat{beat}.mp4")
    audio = os.path.join(HERE, "audio", f"beat{beat}.mp3")
    hdr = os.path.join(HERE, "headers", f"header-landscape-beat{beat}.png")
    d = dur(audio) / ATEMPO
    seg_durs[beat] = d
    run(["ffmpeg","-y","-stream_loop","-1","-i",clip,"-i",audio,
         "-loop","1","-framerate","30","-i",hdr,
         "-filter_complex", f"[1:a]atempo={ATEMPO}[a];" + SEG_HDR_FILTER,
         "-map","[v]","-map","[a]","-t",f"{d:.3f}",
         "-c:v","libx264","-pix_fmt","yuv420p","-r","30",
         "-c:a","aac","-b:a","160k","-ar","48000","-ac","2",
         os.path.join(SEG, f"seg{beat}.mp4")])
    panels.write_ass(beat - 1, d)
    print("seg rebuilt", beat, d)
# pseg5 from new seg5 + new portrait clip5
beat = 5
pclip = os.path.join(HERE, "clips", "portrait", "beat5.mp4")
ass = os.path.join(HERE, "panels", "beat5.ass").replace(":", "\\:")
hdr = os.path.join(HERE, "headers", "header-portrait-beat5.png")
run(["ffmpeg","-y","-stream_loop","-1","-i",pclip,"-i",os.path.join(SEG,"seg5.mp4"),
     "-loop","1","-framerate","30","-i",hdr,
     "-filter_complex","[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
     f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
     "-map","[v]","-map","1:a","-t",f"{seg_durs[5]:.3f}",
     "-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",
     os.path.join(PSEG, "pseg5.mp4")])
print("pseg5 rebuilt")
with open(os.path.join(OUT,"concat.txt"),"w") as f:
    for b in range(1,7): f.write(f"file '{SEG}/seg{b}.mp4'\n")
land = os.path.join(OUT, "ep27-projectors-episode-landscape.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"concat.txt"),"-c","copy",land])
with open(os.path.join(OUT,"pconcat.txt"),"w") as f:
    for b in range(1,7): f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port = os.path.join(OUT, "ep27-projectors-episode-portrait-native.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"pconcat.txt"),"-c","copy",port])
print("concats done", dur(land), dur(port))
def with_sting(src, sting, dst):
    sting48 = sting.replace(".mp4", "-48k.mp4")
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    lst = os.path.join(OUT, "wi.txt")
    with open(lst, "w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",dst])
    print("with-intro done", dst, dur(dst))
def with_sting_outro(src, sting, outro, dst):
    sting48 = sting.replace(".mp4", "-48k.mp4"); outro48 = outro.replace(".mp4", "-48k.mp4")
    title = os.path.join(HERE, "title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    lst = os.path.join(OUT, "wio.txt")
    with open(lst, "w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\nfile '{outro48}'\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",dst])
    print("with-intro-outro done", dst, dur(dst))
with_sting(land, os.path.join(SHARED,"series-intro-sting.mp4"), os.path.join(OUT,"ep27-projectors-episode-landscape-with-intro.mp4"))
with_sting(port, os.path.join(SHARED,"series-intro-sting-portrait.mp4"), os.path.join(OUT,"ep27-projectors-episode-portrait-native-with-intro.mp4"))
with_sting_outro(land, os.path.join(SHARED,"series-intro-sting.mp4"), os.path.join(SHARED,"series-outro-sting.mp4"), os.path.join(OUT,"ep27-projectors-episode-landscape-with-intro-outro.mp4"))
with_sting_outro(port, os.path.join(SHARED,"series-intro-sting-portrait.mp4"), os.path.join(SHARED,"series-outro-sting-portrait.mp4"), os.path.join(OUT,"ep27-projectors-episode-portrait-native-with-intro-outro.mp4"))
print("REBUILD ALL DONE")
