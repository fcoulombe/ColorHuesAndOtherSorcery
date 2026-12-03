import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import panels
# --- re-render clips 3,5,7 from patched make_clips.py (defs only) ---
src=open(os.path.join(HERE,"make_clips.py")).read()
lines=[l for l in src.splitlines() if not l.startswith("render(") and not l.startswith('print("all clips')]
g={"__name__":"clipsmod","__file__":os.path.join(HERE,"make_clips.py")}
exec("\n".join(lines), g)
for idx, fn in [(3,g["b3"]),(5,g["b5"]),(7,g["b7"])]:
    g["render"](idx, fn)
    print("clip redone", idx)
# --- portrait clips 3,5,7 ---
for beat in (3,5,7):
    subprocess.run(["ffmpeg","-y","-v","error","-i",os.path.join(HERE,"clips",f"beat{beat}.mp4"),
      "-filter_complex","[0:v]split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=28,eq=brightness=-0.18[bg];[b]scale=720:405[fg];[bg][fg]overlay=0:(1280-405)/2[v]",
      "-map","[v]","-an","-c:v","libx264","-pix_fmt","yuv420p","-r","30",os.path.join(HERE,"clips","portrait",f"beat{beat}.mp4")],check=True)
    print("portrait clip redone", beat)
# --- segs + psegs 3,5,7 (build.py commands) ---
OUT=os.path.join(HERE,"out"); SEG=os.path.join(OUT,"seg"); PSEG=os.path.join(OUT,"pseg")
SHARED=os.path.abspath(os.path.join(HERE,"..","..","episode")); HDR_DIR=os.path.join(HERE,"headers"); ATEMPO=0.92
def run(c): subprocess.run(c,check=True,capture_output=True)
def dur(p):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
SEG_HDR=("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")
seg_durs={}
for beat in (3,5,7):
    clip=os.path.join(HERE,"clips",f"beat{beat}.mp4"); audio=os.path.join(HERE,"audio",f"beat{beat}.mp3")
    hdr=os.path.join(HDR_DIR,f"header-landscape-beat{beat}.png"); d=dur(audio)/ATEMPO; seg_durs[beat]=d
    run(["ffmpeg","-y","-stream_loop","-1","-i",clip,"-i",audio,"-loop","1","-framerate","30","-i",hdr,
      "-filter_complex",f"[1:a]atempo={ATEMPO}[a];"+SEG_HDR,"-map","[v]","-map","[a]","-t",f"{d:.3f}",
      "-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(SEG,f"seg{beat}.mp4")])
    panels.write_ass(beat-1,d)
    print("seg redone",beat,round(d,2))
for beat in range(1,8):
    if beat not in seg_durs: seg_durs[beat]=dur(os.path.join(SEG,f"seg{beat}.mp4"))
with open(os.path.join(OUT,"concat.txt"),"w") as f:
    for b in range(1,8): f.write(f"file '{SEG}/seg{b}.mp4'\n")
land=os.path.join(OUT,"ep21-optics-lenses-episode-landscape.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"concat.txt"),"-c","copy",land])
print("landscape redone",dur(land))
for beat in (3,5,7):
    pclip=os.path.join(HERE,"clips","portrait",f"beat{beat}.mp4")
    ass=os.path.join(HERE,"panels",f"beat{beat}.ass").replace(":","\\:")
    hdr=os.path.join(HDR_DIR,f"header-portrait-beat{beat}.png")
    run(["ffmpeg","-y","-stream_loop","-1","-i",pclip,"-i",os.path.join(SEG,f"seg{beat}.mp4"),"-loop","1","-framerate","30","-i",hdr,
      "-filter_complex","[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];"
      f"[0:v][hdr]overlay=0:0[v1];[v1]subtitles='{ass}'[v]",
      "-map","[v]","-map","1:a","-t",f"{seg_durs[beat]:.3f}","-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-r","30",
      "-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(PSEG,f"pseg{beat}.mp4")])
    print("pseg redone",beat)
with open(os.path.join(OUT,"pconcat.txt"),"w") as f:
    for b in range(1,8): f.write(f"file '{PSEG}/pseg{b}.mp4'\n")
port=os.path.join(OUT,"ep21-optics-lenses-episode-portrait-native.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"pconcat.txt"),"-c","copy",port])
print("portrait redone",dur(port))
def ensure48(p):
    p48=p.replace(".mp4","-48k.mp4")
    if not os.path.exists(p48): run(["ffmpeg","-y","-i",p,"-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000",p48])
    return p48
for src,sting,outro,dst,wi in [
  (land,"series-intro-sting.mp4",None,"ep21-optics-lenses-episode-landscape-with-intro.mp4","wi-l.txt"),
  (port,"series-intro-sting-portrait.mp4",None,"ep21-optics-lenses-episode-portrait-native-with-intro.mp4","wi-p.txt"),
  (land,"series-intro-sting.mp4","series-outro-sting.mp4","ep21-optics-lenses-episode-landscape-with-intro-outro.mp4","wio-l.txt"),
  (port,"series-intro-sting-portrait.mp4","series-outro-sting-portrait.mp4","ep21-optics-lenses-episode-portrait-native-with-intro-outro.mp4","wio-p.txt")]:
    sting48=ensure48(os.path.join(SHARED,sting))
    title=os.path.join(HERE,"title-portrait.mp4" if "portrait" in sting else "title-landscape.mp4")
    lst=os.path.join(OUT,wi)
    with open(lst,"w") as f:
        f.write(f"file '{sting48}'\nfile '{title}'\nfile '{src}'\n")
        if outro: f.write(f"file '{ensure48(os.path.join(SHARED,outro))}'\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",os.path.join(OUT,dst)])
    print("join redone",dst,dur(os.path.join(OUT,dst)))
print("REBUILD 357 DONE")
