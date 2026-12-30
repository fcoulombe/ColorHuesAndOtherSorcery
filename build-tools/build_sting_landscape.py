from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import random, os
W,H = 1280,720; FPS, DUR = 30, 6.0; N = int(FPS*DUR)
OUT = os.environ.get("STING_FRAMES_LANDSCAPE", "/tmp/sting_frames"); os.makedirs(OUT, exist_ok=True)
random.seed(42); BLACK=(8,8,10)
def ease(t): return 1-(1-t)**3
raw = Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cover-art-video.png")).convert("RGB")
art = raw.resize((660,660))
_bg = raw.resize((1280,1280)).crop((0,280,1280,1000)).filter(ImageFilter.GaussianBlur(8))
BG = ImageEnhance.Brightness(_bg).enhance(0.35)
# TITLE-FIRST layout (Nov 28, 2026, Ep1 pilot): the EPISODE TITLE is
# the first/strongest read — make_intro_cards.py draws it at the TOP
# of the right column (reserved zone y 84..~270, above this acrostic).
# The acrostic + credit baked in here move down and shrink to
# secondary branding: acrostic 42 px from y=308 at 50 px pitch
# (glyphs ~316..560), rule 572, credit 28 px at y=586 (bottom ~618).
# Cascade timings unchanged.
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
f_acro = ImageFont.truetype(FB, 42)
f_a = ImageFont.truetype(FR, 28)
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
    # Acrostic title (owner-approved Nov 26, 2026): the show title is the
    # phrase itself, stacked; each word's first letter is orange so the
    # initials read CHAOS vertically. Lines cascade in one at a time.
    ACRO = ("Color", "Hues", "And", "Other", "Sorcery")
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
        fade_word(word, 745, 308+i*50, 1.30+i*0.22)
    dr = ImageDraw.Draw(frame)
    a3 = ease(min(max((t-2.75)/0.6,0),1))
    if a3>0: dr.line([(748, 572),(748+int(300*a3), 572)], fill=(255,150,60), width=4)
    fade_text("by François", f_a, 745, 586, 3.0, (235,235,235))
    if t > DUR-0.6:
        frame = Image.blend(frame, Image.new("RGB",(W,H),BLACK), (t-(DUR-0.6))/0.6)
    frame.save(f"{OUT}/f{n:03d}.png")
print("landscape sting frames (square art) done", N)
