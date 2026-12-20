# OUTRO == INTRO (owner decision Nov 26, 2026): the end sequence is the same
# as the intro sting — same acrostic cascade, same credit, same short 0.6 s
# end fade. The old outro (no credit, 2 s fade to blank) is retired.
# AUDIO (owner decision Nov 27, 2026): the outro is SILENT — no sting music
# at the end. When assembling, mux a silent audio track (same layout/duration
# as the intro's: stereo 48 kHz for the -48k variant, mono 44.1 kHz for the
# plain one); the video is identical to the intro sting.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import random, os
W,H = 720,1280; FPS, DUR = 30, 6.0; N = int(FPS*DUR)
OUT = "/tmp/outro_frames_p"; os.makedirs(OUT, exist_ok=True)
random.seed(42); BLACK=(8,8,10)
def ease(t): return 1-(1-t)**3
raw = Image.open("/home/hatch/workspace/goals/color-science-book-for-computer-graphics/files/cover-page-image.png").convert("RGB")
art = raw.resize((672,672))
_bg = raw.resize((1280,1280)).crop((280,0,1000,1280)).filter(ImageFilter.GaussianBlur(8))
BG = ImageEnhance.Brightness(_bg).enhance(0.38)
f_acro = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 47)
f_a = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
GX, GY = 8, 8
tiles = [(tx,ty, random.uniform(0.05,0.85)) for ty in range(GY) for tx in range(GX)]
AX, AY = 24, 110
for n in range(N):
    t = n/FPS
    frame = Image.new("RGB",(W,H),BLACK)
    bg_a = ease(min(max(t/0.9,0),1))
    if bg_a > 0: frame.paste(Image.blend(Image.new("RGB",(W,H),BLACK), BG, bg_a), (0,0))
    zoom = 1.0 + 0.03*ease(min(max((t-1.0)/3.2,0),1))
    s2 = int(672*zoom); cov = art.resize((s2,s2))
    ox, oy = AX-(s2-672)//2, AY-(s2-672)//2
    if t < 1.25:
        tw, th = s2//GX+1, s2//GY+1
        for tx,ty,start in tiles:
            a = ease(min(max((t-start)/0.35,0),1))
            if a<=0: continue
            tile = cov.crop((tx*tw,ty*th,(tx+1)*tw,(ty+1)*th))
            if a<1: tile = Image.blend(Image.new("RGB", tile.size, BLACK), tile, a)
            frame.paste(tile, (ox+tx*tw, oy+ty*th))
    else:
        frame.paste(cov, (ox,oy))
    def fade_text(txt, font, y, start, color=(255,255,255)):
        a = ease(min(max((t-start)/0.6,0),1))
        if a<=0: return
        overlay = Image.new("RGBA",(W,H),(0,0,0,0))
        od = ImageDraw.Draw(overlay)
        tw_ = od.textlength(txt, font=font)
        od.text(((W-tw_)/2, y), txt, font=font, fill=color+(int(255*a),))
        frame.paste(Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB"), (0,0))
    # Acrostic title (owner-approved Nov 26, 2026): the show title is the
    # phrase itself, stacked; each word's first letter is orange so the
    # initials read CHAOS vertically. Lines cascade in one at a time.
    ACRO = ("Color", "Hues", "And", "Other", "Sorcery")
    _meas = ImageDraw.Draw(Image.new("RGBA",(W,H),(0,0,0,0)))
    X0 = int((W - max(_meas.textlength(wd, font=f_acro) for wd in ACRO))/2)
    def fade_word(word, x, y, start):
        a = ease(min(max((t-start)/0.5,0),1))
        if a<=0: return
        overlay = Image.new("RGBA",(W,H),(0,0,0,0))
        od = ImageDraw.Draw(overlay)
        od.text((x,y), word[0], font=f_acro, fill=(255,150,60)+(int(255*a),))
        lw = od.textlength(word[0], font=f_acro)
        od.text((x+lw,y), word[1:], font=f_acro, fill=(245,245,245)+(int(255*a),))
        frame.paste(Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB"), (0,0))
    for i, word in enumerate(ACRO):
        fade_word(word, X0, 776+i*57, 1.30+i*0.22)
    dr = ImageDraw.Draw(frame)
    a3 = ease(min(max((t-2.75)/0.6,0),1))
    if a3>0: dr.line([(X0+3, 1065),(X0+3+int(200*a3), 1065)], fill=(255,150,60), width=4)
    fade_text("by François", f_a, 1079, 3.0, (235,235,235))
    if t > DUR-0.6:
        frame = Image.blend(frame, Image.new("RGB",(W,H),BLACK), (t-(DUR-0.6))/0.6)
    frame.save(f"{OUT}/f{n:03d}.png")
print("portrait sting frames (square art) done", N)
