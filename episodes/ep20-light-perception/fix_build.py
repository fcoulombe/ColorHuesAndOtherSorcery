#!/usr/bin/env python3
"""Fix pass: seg6r was truncated when the service restart killed build.py;
resume_build.py then died at pseg6 (48-byte stub). This script regenerates
seg6r, pseg6, pseg7, re-concats both orientations, builds titles and joins.
Same parameters as build.py. Skips nothing else."""
import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import panels
OUT=os.path.join(HERE,"out"); SEG=os.path.join(OUT,"seg"); PSEG=os.path.join(OUT,"pseg")
SHARED=os.path.abspath(os.path.join(HERE,"..","..","episode"))
def run(cmd): subprocess.run(cmd,check=True,capture_output=True)
def dur(p):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
def ok(p):
    try: return dur(p)>1
    except Exception: return False
seg_durs={b: dur(os.path.join(SEG,f"seg{b}.mp4")) for b in range(1,8)}
print("seg durs",seg_durs,flush=True)
HF=("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")
# 1. seg6r
if not ok(os.path.join(SEG,"seg6r.mp4")):
    hdr=os.path.join(HERE,"headers","header-landscape-beat6.png"); d=seg_durs[6]
    run(["ffmpeg","-y","-i",os.path.join(SEG,"seg6.mp4"),"-i",os.path.join(SEG,"seg6.mp4"),"-loop","1","-framerate","30","-i",hdr,"-filter_complex",HF,"-map","[v]","-map","0:a","-t",f"{d:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(SEG,"seg6r.mp4")])
print("seg6r ok",dur(os.path.join(SEG,"seg6r.mp4")),flush=True)
for beat in range(1,8): panels.write_ass(beat-1,seg_durs[beat])
# 2. landscape concat
with open(os.path.join(OUT,"concat.txt"),"w") as f:
    for beat in range(1,8): f.write(f"file '{SEG}/seg{beat}r.mp4'\n")
land=os.path.join(OUT,"ep20-light-perception-episode-landscape.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"concat.txt"),"-c","copy",land])
print("landscape done",dur(land),flush=True)
# 3. pseg6, pseg7
for beat in (6,7):
    outp=os.path.join(PSEG,f"pseg{beat}.mp4")
    if ok(outp): print("pseg exists",beat,flush=True); continue
    if os.path.exists(outp): os.remove(outp)
    ass=os.path.join(HERE,"panels",f"beat{beat}.ass").replace(":","\\:")
    hdr=os.path.join(HERE,"headers",f"header-portrait-beat{beat}.png")
    run(["ffmpeg","-y","-i",os.path.join(SEG,f"seg{beat}.mp4"),"-loop","1","-framerate","30","-i",hdr,
         "-filter_complex",
         "[0:v]split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];[b]scale=720:405[fg];[bg][fg]overlay=0:437[vv];"
         "[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[vv][hdr]overlay=0:0[v1];"
         f"[v1]subtitles='{ass}'[v]",
         "-map","[v]","-map","0:a","-t",f"{seg_durs[beat]:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",outp])
    print("pseg done",beat,flush=True)
with open(os.path.join(OUT,"pconcat.txt"),"w") as f:
    for beat in range(1,8): f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port=os.path.join(OUT,"ep20-light-perception-episode-portrait-native.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"pconcat.txt"),"-c","copy",port])
print("portrait done",dur(port),flush=True)
# 4. titles + joins (same as build.py)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
EP_LABEL="EPISODE 7"; EP_TITLE="Light and Perception"
COVER=os.path.join(HERE,"..","..","cover-page-image.png")
FB_T="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR_T="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def _fit(draw,text,size,maxw):
    while size>30:
        f=ImageFont.truetype(FB_T,size)
        if draw.textlength(text,font=f)<=maxw: return f
        size-=4
    return ImageFont.truetype(FB_T,size)
def _title_base(W,H):
    cov=Image.open(COVER).convert("RGB"); sc=max(W/cov.width,H/cov.height)
    cov=cov.resize((round(cov.width*sc),round(cov.height*sc)))
    x=(cov.width-W)//2; y=(cov.height-H)//2
    return ImageEnhance.Brightness(cov.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(7))).enhance(0.38)
def _title_frame(W,H,k,n):
    im=_title_base(W,H); dr=ImageDraw.Draw(im); cx=W//2
    f_series=ImageFont.truetype(FB_T,25 if W>800 else 19); f_ep=ImageFont.truetype(FR_T,23 if W>800 else 18)
    series="CHAOS"
    tw=dr.textlength(series,font=f_series); dr.text((cx-tw/2,H*0.36),series,font=f_series,fill=(255,128,0))
    tw=dr.textlength(EP_LABEL,font=f_ep); dr.text((cx-tw/2,H*0.36+44),EP_LABEL,font=f_ep,fill=(190,190,200))
    maxw=W-110; f_title=_fit(dr,EP_TITLE,84 if W>800 else 58,maxw)
    y=H*0.36+96; ln=EP_TITLE
    tw=dr.textlength(ln,font=f_title); dr.text((cx-tw/2,y),ln,font=f_title,fill=(245,245,245)); y+=f_title.size+12
    dr.rectangle([cx-60,y+8,cx+60,y+12],fill=(255,128,0))
    fade=min(1.0,k/15,(n-1-k)/15)
    return ImageEnhance.Brightness(im).enhance(max(0.0,fade))
def make_title(W,H,out):
    if ok(out): return
    n=75; fd=os.path.join(HERE,"title_frames_"+("landscape" if W>H else "portrait")); os.makedirs(fd,exist_ok=True)
    for k in range(n): _title_frame(W,H,k,n).save(os.path.join(fd,f"{k:03d}.png"))
    run(["ffmpeg","-y","-v","error","-framerate","30","-i",os.path.join(fd,"%03d.png"),"-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","2.5","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-shortest",out])
    print("title done",out,flush=True)
make_title(1280,720,os.path.join(HERE,"title-landscape.mp4"))
make_title(720,1280,os.path.join(HERE,"title-portrait.mp4"))
def ensure48(p):
    p48=p.replace(".mp4","-48k.mp4")
    if not os.path.exists(p48): run(["ffmpeg","-y","-i",p,"-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000",p48])
    return p48
def join(parts,out,name):
    lst=os.path.join(OUT,name)
    with open(lst,"w") as f:
        for p in parts: f.write(f"file '{p}'\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",out]); print("joined",out,dur(out),flush=True)
sl=ensure48(os.path.join(SHARED,"series-intro-sting.mp4")); sp=ensure48(os.path.join(SHARED,"series-intro-sting-portrait.mp4"))
ol=ensure48(os.path.join(SHARED,"series-outro-sting.mp4")); op=ensure48(os.path.join(SHARED,"series-outro-sting-portrait.mp4"))
tl=os.path.join(HERE,"title-landscape.mp4"); tp=os.path.join(HERE,"title-portrait.mp4")
join([sl,tl,land],os.path.join(OUT,"ep20-light-perception-episode-landscape-with-intro.mp4"),"wi.txt")
join([sp,tp,port],os.path.join(OUT,"ep20-light-perception-episode-portrait-native-with-intro.mp4"),"wip.txt")
join([sl,tl,land,ol],os.path.join(OUT,"ep20-light-perception-episode-landscape-with-intro-outro.mp4"),"wio.txt")
join([sp,tp,port,op],os.path.join(OUT,"ep20-light-perception-episode-portrait-native-with-intro-outro.mp4"),"wiop.txt")
print("ALL DONE",flush=True)
