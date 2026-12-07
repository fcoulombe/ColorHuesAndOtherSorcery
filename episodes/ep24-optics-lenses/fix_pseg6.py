import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import panels
OUT=os.path.join(HERE,"out"); SEG=os.path.join(OUT,"seg"); PSEG=os.path.join(OUT,"pseg")
SHARED=os.path.abspath(os.path.join(HERE,"..","..","episode")); HDR_DIR=os.path.join(HERE,"headers")
def run(c): subprocess.run(c,check=True,capture_output=True)
def dur(p):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
beat=6; d=dur(os.path.join(SEG,f"seg{beat}.mp4"))
ass=os.path.join(HERE,"panels",f"beat{beat}.ass")
if not os.path.exists(ass): panels.write_ass(beat-1,d)
ass=ass.replace(":","\\:")
hdr=os.path.join(HDR_DIR,f"header-portrait-beat{beat}.png")
run(["ffmpeg","-y","-stream_loop","-1","-i",os.path.join(HERE,"clips","portrait",f"beat{beat}.mp4"),
 "-i",os.path.join(SEG,f"seg{beat}.mp4"),"-loop","1","-framerate","30","-i",hdr,
 "-filter_complex","[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
 f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
 "-map","[v]","-map","1:a","-t",f"{d:.3f}","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-r","30",
 "-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(PSEG,f"pseg{beat}.mp4")])
print("pseg6 fixed",dur(os.path.join(PSEG,"pseg6.mp4")))
with open(os.path.join(OUT,"pconcat.txt"),"w") as f:
    for b in range(1,8): f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port=os.path.join(OUT,"ep24-optics-lenses-episode-portrait-native.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"pconcat.txt"),"-c","copy",port])
print("portrait done",dur(port))
def ensure48(p):
    p48=p.replace(".mp4","-48k.mp4")
    if not os.path.exists(p48): run(["ffmpeg","-y","-i",p,"-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000",p48])
    return p48
sting48=ensure48(os.path.join(SHARED,"series-intro-sting-portrait.mp4")); outro48=ensure48(os.path.join(SHARED,"series-outro-sting-portrait.mp4"))
title=os.path.join(HERE,"title-portrait.mp4")
lst=os.path.join(OUT,"wi-p.txt")
with open(lst,"w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{port}'\n")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(OUT,"ep24-optics-lenses-episode-portrait-native-with-intro.mp4")])
lst=os.path.join(OUT,"wio-p.txt")
with open(lst,"w") as f: f.write(f"file '{sting48}'\nfile '{title}'\nfile '{port}'\nfile '{outro48}'\n")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(OUT,"ep24-optics-lenses-episode-portrait-native-with-intro-outro.mp4")])
print("portrait joins redone", dur(os.path.join(OUT,"ep24-optics-lenses-episode-portrait-native-with-intro.mp4")), dur(os.path.join(OUT,"ep24-optics-lenses-episode-portrait-native-with-intro-outro.mp4")))
