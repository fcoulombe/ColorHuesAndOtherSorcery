from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import random, os
W,H = 1280,720; FPS, DUR = 24, 6.0; N = int(FPS*DUR)
OUT = "/tmp/sting_frames"; os.makedirs(OUT, exist_ok=True)
random.seed(42); BLACK=(8,8,10)
def ease(t): return 1-(1-t)**3
raw = Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cover-art-video.png")).convert("RGB")
art = raw.resize((660,660))
_bg = raw.resize((1280,1280)).crop((0,280,1280,1000)).filter(ImageFilter.GaussianBlur(8))
BG = ImageEnhance.Brightness(_bg).enhance(0.35)
f_t = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 74)
f_s = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
f_a = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 34)
GX, GY = 8, 8
tiles = [(tx,ty, random.uniform(0.05,0.85)) for ty in range(GY) for tx in range(GX)]
AX, AY = 30, 30
for n in range(N):
    t = n/FPS
    frame = BG.copy() if t>0 else Image.new("RGB",(W,H),BLACK)
    if t <= 0.02: frame = Image.new("RGB",(W,H),BLACK)
    zoom = 1.0 + 0.035*ease(min(max((t-1.0)/3.2,0),1))
    s2 = int(660*zoom); cov = art.resize((s2,s2))
    ox, oy = AX-(s2-660)//2, AY-(s2-660)//2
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
    def fade_text(txt, font, x, y, start, color=(255,255,255)):
        a = ease(min(max((t-start)/0.6,0),1))
        if a<=0: return
        overlay = Image.new("RGBA",(W,H),(0,0,0,0))
        ImageDraw.Draw(overlay).text((x,y), txt, font=font, fill=color+(int(255*a),))
        frame.paste(Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB"), (0,0))
    fade_text("COLORS ARE", f_t, 745, 150, 1.4)
    fade_text("HARD", f_t, 745, 248, 1.55)
    dr = ImageDraw.Draw(frame)
    a3 = ease(min(max((t-1.7)/0.6,0),1))
    if a3>0: dr.line([(748, 360),(748+int(300*a3), 360)], fill=(255,150,60), width=4)
    fade_text("Color Science for Computer Graphics", f_s, 745, 385, 1.85, (255,200,140))
    fade_text("by François", f_a, 745, 448, 2.25, (235,235,235))
    if t > DUR-0.6:
        frame = Image.blend(frame, Image.new("RGB",(W,H),BLACK), (t-(DUR-0.6))/0.6)
    frame.save(f"{OUT}/f{n:03d}.png")
print("landscape sting frames (square art) done", N)
