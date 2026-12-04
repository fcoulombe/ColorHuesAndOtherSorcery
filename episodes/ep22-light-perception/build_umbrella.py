#!/usr/bin/env python3
"""Rebuild Episode 20 — Light and Perception.
Outputs (out/): ep22-light-perception-episode-landscape.mp4 / -with-intro.mp4 /
-with-intro-outro.mp4 (1280x720) and portrait-native equivalents (720x1280).
Method: per beat, loop clip to narration length (atempo 0.92, stereo 48k).
Topic header overlays ~2.9s inside each beat, both orientations. Portrait:
NO persistent panel — blurred-pad full frame (ep5 pattern), brief headers,
burned-in .ass captions (word share, panels.py)."""
import json, os, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import panels
OUT=os.path.join(HERE,"out"); SEG=os.path.join(OUT,"seg"); PSEG=os.path.join(OUT,"pseg")
for d in (OUT,SEG,PSEG): os.makedirs(d,exist_ok=True)
SHARED=os.path.abspath(os.path.join(HERE,"..","..","episode"))
ATEMPO=0.92; NBEATS=7


def _loudnorm_stats(path):
    """Integrated loudness / true peak of a file, via loudnorm analysis."""
    out = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = out.stderr
    i = err.rfind('"input_i"')
    return json.loads(err[err.rfind("{", 0, i):err.index("}", i) + 1])


COMP = "acompressor=threshold=-18dB:ratio=2:attack=20:release=250"
# Gentle delivery compression ahead of loudnorm (owner note, Nov 27,
# 2026): integrated loudness was already matched at -16 LUFS, yet the
# level still wandered between beats -- the takes' delivery dynamics
# differ. A soft 2:1 squeeze above -18 dB evens them out; loudnorm
# after it sets the final level (no makeup gain here). The compressor
# is part of the measured chain too: we measure what we apply.


def loudnorm_fc(audio):
    """Loudness-normalizing filter fragment for one narration file
    (owner note, Nov 26, 2026: voices went up and down in loudness
    between beats). Target: -16 LUFS integrated, true peak <= -1.5 dBTP,
    so every beat of every episode sits at the same level. Three steps:
    (1) measure the narration (atempo applied) and run loudnorm with the
    measured values -- single-pass loudnorm undershoots ~1.5 LU here
    because the narration needs ~+10 LU of gain and its peaks hit the
    true-peak ceiling; (2) loudnorm's dynamic mode still lands ~1 LU
    low, so render that stage to a scratch AAC with the segment encode
    settings, measure the residual in the delivered domain (delivered
    true peaks sit ~3 dB under the ceiling, leaving room) and trim it
    with a fixed gain; (3) fall back to plainer forms if any probe
    cannot be parsed."""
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

def run(cmd): subprocess.run(cmd,check=True,capture_output=True)
def dur(path):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",path],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


XFADE = 0.8  # seconds of crossfade covering every loop join


def loop_fc(clip, target, slowed=1.0, out="v"):
    """filter_complex fragment producing [out]: input 0 (the clip) extended
    to at least `target` seconds with a crossfade at every loop join
    instead of a hard cut (owner note, Nov 26, 2026: a loop restart reads
    as a cut, especially when the segment ends soon after it). `slowed`
    pre-slows the clip (setpts factor) before looping."""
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
from PIL import Image as _I, ImageDraw as _D, ImageFont as _F
HEADERS=["The Human Visual System","Rods \u2014 night vision","Cones \u2014 daylight detail","LMS \u2014 your input color space","Light","Color Temperature","Contrast"]
HDR_DIR=os.path.join(HERE,"headers"); os.makedirs(HDR_DIR,exist_ok=True)
_FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def make_header(W,H,text,out):
    im=_I.new("RGBA",(W,H),(0,0,0,0)); dr=_D.Draw(im)
    fs=40 if W>H else 32; f=_F.truetype(_FB,fs)
    while dr.textlength(text,font=f)>W-170 and f.size>20: f=_F.truetype(_FB,f.size-2)
    tw=dr.textlength(text,font=f); bw=min(tw+110,W-70); bh=104 if W>H else 100
    x0=(W-bw)/2; y0=26 if W>H else 64
    dr.rounded_rectangle([x0,y0,x0+bw,y0+bh],16,fill=(10,10,14,195))
    dr.text(((W-tw)/2,y0+16),text,font=f,fill=(245,245,245,255))
    dr.rectangle([W/2-46,y0+bh-22,W/2+46,y0+bh-17],fill=(255,128,0,255))
    im.save(out)
for i,htxt in enumerate(HEADERS,1):
    make_header(1280,720,htxt,os.path.join(HDR_DIR,f"header-landscape-beat{i}.png"))
    make_header(720,1280,htxt,os.path.join(HDR_DIR,f"header-portrait-beat{i}.png"))
print("headers done")
HF=("[2:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=2.6:d=0.3:alpha=1[hdr];[0:v][hdr]overlay=0:0[v]")
seg_durs={}
for beat in range(1,NBEATS+1):
    clip=os.path.join(HERE,"clips",f"beat{beat}.mp4"); audio=os.path.join(HERE,"audio-umbrella",f"beat{beat}.mp3")
    d=dur(audio)/ATEMPO; seg_durs[beat]=d
    run(["ffmpeg","-y","-i",clip,"-i",audio,"-filter_complex",loop_fc(clip,d)+f";[1:a]atempo={ATEMPO},{loudnorm_fc(audio)}[a]","-map","[v]","-map","[a]","-t",f"{d:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(SEG,f"seg{beat}.mp4")])
    hdr=os.path.join(HDR_DIR,f"header-landscape-beat{beat}.png")
    run(["ffmpeg","-y","-i",os.path.join(SEG,f"seg{beat}.mp4"),"-i",os.path.join(SEG,f"seg{beat}.mp4"),"-loop","1","-framerate","30","-i",hdr,"-filter_complex",HF.replace("[0:v]","[0:v]"),"-map","[v]","-map","0:a","-t",f"{d:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(SEG,f"seg{beat}r.mp4")])
    panels.write_ass(beat-1,d)
print("landscape segments done")
with open(os.path.join(OUT,"concat.txt"),"w") as f:
    for beat in range(1,NBEATS+1): f.write(f"file '{SEG}/seg{beat}r.mp4'\n")
land=os.path.join(OUT,"ep22-light-perception-episode-landscape.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"concat.txt"),"-c","copy",land])
print("landscape done",dur(land))
for beat in range(1,NBEATS+1):
    fontsdir = os.path.abspath(os.path.join(
        HERE, "..", "..", "build-tools", "fonts")).replace(":", "\\:")
    ass=os.path.join(HERE,"panels",f"beat{beat}.ass").replace(":","\\:")
    hdr=os.path.join(HDR_DIR,f"header-portrait-beat{beat}.png")
    run(["ffmpeg","-y","-i",os.path.join(SEG,f"seg{beat}.mp4"),"-loop","1","-framerate","30","-i",hdr,
         "-filter_complex",
         "[0:v]split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,gblur=sigma=20,eq=brightness=-0.14[bg];[b]scale=720:405[fg];[bg][fg]overlay=0:437[vv];"
         "[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1[hdr];[vv][hdr]overlay=0:0[v1];"  # persistent portrait title (owner, Nov 28, 2026): fade-in only, no fade-out — stays all beat
         f"[v1]subtitles='{ass}':fontsdir='{fontsdir}'[v]",
         "-map","[v]","-map","0:a","-t",f"{seg_durs[beat]:.3f}","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",os.path.join(PSEG,f"pseg{beat}.mp4")])
print("portrait segments done")
with open(os.path.join(OUT,"pconcat.txt"),"w") as f:
    for beat in range(1,NBEATS+1): f.write(f"file '{PSEG}/pseg{beat}.mp4'\n")
port=os.path.join(OUT,"ep22-light-perception-episode-portrait-native.mp4")
run(["ffmpeg","-y","-f","concat","-safe","0","-i",os.path.join(OUT,"pconcat.txt"),"-c","copy",port])
print("portrait done",dur(port))
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
EP_LABEL = ""  # no episode numbering in the episode itself (owner, Nov 26, 2026); EP_TITLE="What is Light and Perception?"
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
    tw=dr.textlength(EP_LABEL,font=f_ep); dr.text((cx-tw/2,H*0.36+60),EP_LABEL,font=f_ep,fill=(190,190,200))
    maxw=W-110; f_title=_fit(dr,EP_TITLE,84 if W>800 else 58,maxw); lines=[EP_TITLE]
    if dr.textlength(EP_TITLE,font=f_title)>maxw:
        lines,cur=[],""
        for w_ in EP_TITLE.split():
            t=(cur+" "+w_).strip()
            if dr.textlength(t,font=f_title)<=maxw: cur=t
            else: lines.append(cur); cur=w_
        lines.append(cur)
    y=H*0.36+116
    for ln in lines:
        tw=dr.textlength(ln,font=f_title); dr.text((cx-tw/2,y),ln,font=f_title,fill=(245,245,245)); y+=f_title.size+12
    dr.rectangle([cx-60,y+8,cx+60,y+12],fill=(255,128,0))
    fade=min(1.0,k/15,(n-1-k)/15)
    return ImageEnhance.Brightness(im).enhance(max(0.0,fade))
def make_title(W,H,out):
    n=120; fd=os.path.join(HERE,"title_frames_"+("landscape" if W>H else "portrait")); os.makedirs(fd,exist_ok=True)
    for k in range(n): _title_frame(W,H,k,n).save(os.path.join(fd,f"{k:03d}.png"))
    run(["ffmpeg","-y","-v","error","-framerate","30","-i",os.path.join(fd,"%03d.png"),"-ss","6","-i",os.path.abspath(os.path.join(HERE,"..","..","episode","dub-intro-melodica.wav")),"-t","4","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000","-ac","2","-af","afade=t=out:st=3.2:d=0.8","-shortest",out])
    print("title done",out)
# retired (merged intro card): make_title(1280,720,os.path.join(HERE,"title-landscape.mp4"))
# retired (merged intro card): make_title(720,1280,os.path.join(HERE,"title-portrait.mp4"))
def ensure48(p):
    p48=p.replace(".mp4","-48k.mp4")
    if not os.path.exists(p48): run(["ffmpeg","-y","-i",p,"-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000",p48])
    return p48
def join(parts,out,name):
    lst=os.path.join(OUT,name)
    with open(lst,"w") as f:
        for p in parts: f.write(f"file '{p}'\n")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",out]); print("joined",out,dur(out))
sl=ensure48(os.path.join(SHARED,"series-intro-sting.mp4")); sp=ensure48(os.path.join(SHARED,"series-intro-sting-portrait.mp4"))
ol=ensure48(os.path.join(SHARED,"series-outro-sting.mp4")); op=ensure48(os.path.join(SHARED,"series-outro-sting-portrait.mp4"))
tl=os.path.join(HERE,"title-landscape.mp4"); tp=os.path.join(HERE,"title-portrait.mp4")
print("UMBRELLA BUILD DONE")
