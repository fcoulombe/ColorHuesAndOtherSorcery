from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import random, os
W,H = 720,1280; FPS, DUR = 30, 6.0; N = int(FPS*DUR)
OUT = os.environ.get("STING_FRAMES_PORTRAIT", "/tmp/sting_frames_p"); os.makedirs(OUT, exist_ok=True)
random.seed(42); BLACK=(8,8,10)
def ease(t): return 1-(1-t)**3
raw = Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cover-art-video.png")).convert("RGB")
# SOCIAL SAFE ZONE layout (Nov 27, 2026): on Reels/TikTok/Shorts the
# bottom ~350 px of the 720x1280 frame sit under the player UI, so the
# whole title block must end by y=920.
# TITLE-FIRST layout (Nov 28, 2026, Ep1 pilot): the EPISODE TITLE is
# now the first/strongest read — make_intro_cards.py draws it in the
# reserved zone y 452..600, ABOVE the acrostic. The acrostic + credit
# baked in here drop below that zone and shrink to secondary branding:
# art 400 at (160, 24) (bottom ~430 with the 3% zoom), acrostic 38 px
# from y=624 at 44 px pitch (glyphs ~630..847), rule 858, credit 24 px
# at y=870 (bottom ~899 <= 920). Cascade timings unchanged.
art = raw.resize((400,400))
_bg = raw.resize((1280,1280)).crop((280,0,1000,1280)).filter(ImageFilter.GaussianBlur(8))
BG = ImageEnhance.Brightness(_bg).enhance(0.38)
FB = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans-Bold.ttf"))
FR = ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
      if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
      else os.path.expanduser("~/Library/Fonts/DejaVuSans.ttf"))
f_acro = ImageFont.truetype(FB, 38)
f_a = ImageFont.truetype(FR, 24)
GX, GY = 8, 8
tiles = [(tx,ty, random.uniform(0.05,0.85)) for ty in range(GY) for tx in range(GX)]
AX, AY = 160, 24
for n in range(N):
    t = n/FPS
    frame = Image.new("RGB",(W,H),BLACK)
    bg_a = ease(min(max(t/0.9,0),1))
    if bg_a > 0: frame.paste(Image.blend(Image.new("RGB",(W,H),BLACK), BG, bg_a), (0,0))
    zoom = 1.0 + 0.03*ease(min(max((t-1.0)/3.2,0),1))
    s2 = int(400*zoom); cov = art.resize((s2,s2))
    ox, oy = AX-(s2-400)//2, AY-(s2-400)//2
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
        fade_word(word, X0, 624+i*44, 1.30+i*0.22)
    dr = ImageDraw.Draw(frame)
    a3 = ease(min(max((t-2.75)/0.6,0),1))
    if a3>0: dr.line([(X0+3, 858),(X0+3+int(180*a3), 858)], fill=(255,150,60), width=4)
    fade_text("by François", f_a, 870, 3.0, (235,235,235))
    if t > DUR-0.6:
        frame = Image.blend(frame, Image.new("RGB",(W,H),BLACK), (t-(DUR-0.6))/0.6)
    frame.save(f"{OUT}/f{n:03d}.png")
print("portrait sting frames (square art) done", N)
