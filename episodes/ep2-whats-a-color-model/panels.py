from PIL import Image, ImageDraw, ImageFont, ImageChops
import numpy as np, os
OUT = "/tmp/pn"; W, H = 720, 1280
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
INK = (240,240,245); MUT = (190,190,200); ACC = (255,178,110); ACC_TXT = (255,255,255)  # in-episode text is white (owner, Nov 29, 2026: orange text removed); ACC was this episode's pale-orange text accent
CARD = (18,18,25); LINE = (70,70,85)
cover = Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "cover-page-image.png")).convert("RGB")

DURS = [27.339, 28.904, 44.478, 32.566, 25.200, 32.504]
TITLES = ["A color model is math", "RGB Color Model", "Many kinds of models",
          "Color Depth", "Quantization: the staircase", "Banding: when steps show"]
NARR = [
 "A color model is a mathematical way to write a color down. Instead of pointing at a color, you describe it with a short list of numbers, called a tuple: three numbers, or sometimes four. That is all a model is. A recipe for turning a color into numbers, and numbers back into a color. And the model alone is not absolute. Those numbers do not name one exact real color until a color space maps them to one.",
 "The model behind every screen is R G B: red, green, and blue, the three additive primaries of light. Every color is just a mix: how much red, how much green, how much blue. All zero is black. All maximum is white. Red is the long wavelength primary, green sits in the middle of the spectrum, and blue is the short wavelength end. Three numbers, millions of colors.",
 "There are lots of different color models. H S V: hue, saturation, and value. Y C B C R splits brightness from color, for video. L M S copies your eyes: one number per cone type. Some are additive: start from black, add light. R G B is one. Others are subtractive: start from white, and each layer of ink, dye, or paint takes light away. That is C M Y K: cyan, magenta, yellow, and black, the printer's inks. Real paint is messier than the model, which is why blue and yellow paint make green, not grey.",
 "But which numbers are allowed? In a computer, each component is an integer with a limited set of values. That limit is the color depth. One bit per component gives two values: zero or one. Eight bits give two hundred fifty six values, zero to two hundred fifty five. Sixteen bits give over sixty five thousand. Add all three components, and eight bits each is the famous twenty four bit color: about sixteen point seven million possible colors.",
 "Limiting the values like this is called quantization. The real world is continuous: a sunset changes smoothly, with no steps. Quantization forces that smooth change onto a staircase. Every in-between color is rounded to the nearest allowed step. Bit depth is the size of that staircase. More bits, finer steps. Fewer bits, coarser steps.",
 "And you can see it. At eight bits per channel, a sky gradient has two hundred fifty six steps, and it looks smooth. Drop to seven bits, then six, then five, then four — just sixteen steps — and the smooth sky slowly breaks into visible bands. That is banding, or posterization. So remember: a color model writes color as numbers. Bit depth quantizes those numbers. And that quantization is what decides how smooth your colors can be."]

def base_frame(idx):
    im = Image.new("RGB", (W, H), (9, 9, 13))
    d = ImageDraw.Draw(im)
    strip = cover.resize((W, 14))
    im.paste(strip, (0, 0)); im.paste(strip, (0, H-14))
    d.text((24, 34), "COLOR SCIENCE · FOR COMPUTER GRAPHICS", font=F(FB, 23), fill=ACC_TXT)
    _tf = F(FB, 39)
    while d.textlength(TITLES[idx], font=_tf) > W-48 and _tf.size > 24:
        _tf = F(FB, _tf.size-2)
    d.text((24, 70), TITLES[idx], font=_tf, fill=INK)
    d.line([(24, 128), (W-24, 128)], fill=LINE, width=2)
    d.rounded_rectangle([14, 146, W-14, 550], radius=14, fill=CARD, outline=LINE, width=2)
    return im, d

def circles_add(size, cols, r_frac=0.62):
    s = size; layer = Image.new("RGB", (s, s), (0,0,0))
    cx, cy = s/2, s/2; off = s*0.21; R = s*r_frac/2
    pos = [(cx, cy-off), (cx-off*0.9, cy+off*0.75), (cx+off*0.9, cy+off*0.75)]
    for c, (x, y) in zip(cols, pos):
        one = Image.new("RGB", (s, s), (0,0,0)); dd = ImageDraw.Draw(one)
        dd.ellipse([x-R, y-R, x+R, y+R], fill=c)
        layer = ImageChops.screen(layer, one)
    return layer

def circles_sub(size):
    s = size; layer = Image.new("RGB", (s, s), (255,255,255))
    cx, cy = s/2, s/2; off = s*0.21; R = s*0.62/2
    pos = [(cx, cy-off), (cx-off*0.9, cy+off*0.75), (cx+off*0.9, cy+off*0.75)]
    for c, (x, y) in zip([(0,255,255),(255,0,255),(255,255,0)], pos):
        one = Image.new("RGB", (s, s), (255,255,255)); dd = ImageDraw.Draw(one)
        dd.ellipse([x-R, y-R, x+R, y+R], fill=c)
        layer = ImageChops.multiply(layer, one)
    return layer

def lines_block(d, y, lines):
    for txt, col in lines:
        d.text((36, y), txt, font=F(FR, 28), fill=col); y += 42
    return y

for i in range(6):
    im, d = base_frame(i)
    py = 585  # panel top
    if i == 0:
        # sliders + swatch
        for j, (lab, val, col) in enumerate([("R", 255, (235,60,50)), ("G", 0, (60,200,90)), ("B", 0, (70,110,240))]):
            y = py + j*74
            d.text((36, y+8), lab, font=F(FB, 34), fill=col)
            d.rounded_rectangle([90, y, 470, y+46], radius=8, outline=LINE, width=2)
            if val: d.rounded_rectangle([90, y, 90+int(380*val/255), y+46], radius=8, fill=col)
            d.text((486, y+8), str(val), font=F(FB, 30), fill=INK)
        d.rounded_rectangle([560, py, 684, py+124], radius=10, fill=(235,60,50))
        d.text((528, py+140), "(255, 0, 0)", font=F(FB, 30), fill=INK)
        lines_block(d, py+250, [("A color = a short list of numbers — a tuple.", INK),
                                ("Numbers name an exact color only once", MUT),
                                ("a color space maps them to one.", MUT)])
    elif i == 1:
        im.paste(circles_add(300, [(255,0,0),(0,255,0),(0,0,255)]), (36, py))
        d.text((370, py+30), "R + G = yellow", font=F(FR, 28), fill=(255,235,120))
        d.text((370, py+78), "G + B = cyan", font=F(FR, 28), fill=(140,240,255))
        d.text((370, py+126), "B + R = magenta", font=F(FR, 28), fill=(255,150,255))
        d.text((370, py+174), "R + G + B = white", font=F(FB, 28), fill=INK)
        lines_block(d, py+330, [("All zero = black · All maximum = white", INK),
                                ("Red: long λ · Green: middle · Blue: short λ", MUT)])
    elif i == 2:
        im.paste(circles_add(215, [(255,0,0),(0,255,0),(0,0,255)]), (60, py))
        d.text((330, py+60), "ADDITIVE", font=F(FB, 32), fill=INK)
        d.text((330, py+104), "Start from black, add light.", font=F(FR, 27), fill=MUT)
        d.text((330, py+140), "Screens, projectors, LEDs.", font=F(FR, 27), fill=MUT)
        im.paste(circles_sub(215), (60, py+235))
        d.text((330, py+295), "SUBTRACTIVE", font=F(FB, 32), fill=INK)
        d.text((330, py+339), "Start from white, inks take", font=F(FR, 27), fill=MUT)
        d.text((330, py+375), "light away. Print: CMY + K.", font=F(FR, 27), fill=MUT)
    elif i == 3:
        rows = [("1 bit", "2 values", "0 – 1"), ("8 bits", "256 values", "0 – 255"), ("16 bits", "65,536 values", "0 – 65,535")]
        for j, (a, b, c) in enumerate(rows):
            y = py + j*78
            d.rounded_rectangle([36, y, 200, y+56], radius=8, fill=(30,30,42), outline=LINE)
            d.text((52, y+12), a, font=F(FB, 30), fill=ACC_TXT)
            d.text((224, y+12), b, font=F(FB, 30), fill=INK)
            d.text((480, y+12), c, font=F(FR, 28), fill=MUT)
        lines_block(d, py+270, [("8 bits × 3 channels = 24-bit color", INK),
                                ("≈ 16.7 million possible colors", ACC_TXT)])
    elif i == 4:
        # gradient ramp with smooth line vs staircase
        gx, gy, gw, gh = 36, py+10, 648, 300
        arr = np.zeros((gh, gw, 3), dtype=np.uint8)
        for x in range(gw):
            tt = x/gw
            arr[:, x] = (int(30+200*tt), int(40+120*(1-abs(tt-0.5)*2)), int(90+140*(1-tt)))
        im.paste(Image.fromarray(arr), (gx, gy))
        steps = 8
        pts = []
        for sIdx in range(steps+1):
            x0 = gx + int(gw*sIdx/steps); yv = gy + gh - int(gh*(sIdx+0.5)/steps) if sIdx < steps else gy
            pts.append((x0, yv))
        stair = []
        for sIdx in range(steps):
            x0 = gx + int(gw*sIdx/steps); x1 = gx + int(gw*(sIdx+1)/steps)
            yv = gy + gh - int(gh*(sIdx+0.5)/steps)
            stair += [(x0, yv), (x1, yv)]
        d.line(stair, fill=(255,255,255), width=5)
        d.line([(gx, gy+gh), (gx+gw, gy)], fill=(255,220,90), width=3)
        d.text((gx, gy+gh+16), "Smooth world (yellow) → staircase (white)", font=F(FR, 26), fill=MUT)
        lines_block(d, py+370, [("Every in-between color rounds to the nearest step.", INK),
                                ("More bits = finer steps.", ACC_TXT)])
    else:
        def strip(levels, y, label, note):
            arr = np.zeros((86, 648, 3), dtype=np.uint8)
            for x in range(648):
                tt = x/647
                col = np.array([int(40+90*tt), int(90+110*tt), int(170+85*tt)], dtype=float)
                if levels < 256:
                    col = np.round(col/255*(levels-1))/(levels-1)*255
                arr[:, x] = col.astype(np.uint8)
            im.paste(Image.fromarray(arr), (36, y))
            d.text((36, y+94), label, font=F(FB, 27), fill=INK)
            d.text((430, y+94), note, font=F(FR, 27), fill=MUT)
        strip(256, py, "8 bits · 256 steps", "smooth")
        strip(16, py+150, "4 bits · 16 steps", "banding")
        strip(2, py+300, "1 bit · 2 steps", "posterized")
        lines_block(d, py+452, [("Bit depth decides how smooth colors can be.", ACC_TXT)])
    im.save(f"{OUT}/ch{i+1}.png")

    # ASS captions: sentence-aware cues from the shared system in
    # caption_sys.py (a cue never crosses a sentence boundary; long
    # sentences break only at clause boundaries; Inter SemiBold on a
    # rounded box; display spellings). NOTE: build_umbrella.py uses the
    # archived panels/chN.ass, which fix_ep2_captions.py regenerates
    # with the real segment durations — the DURS-timed files written
    # here are legacy.
    import caption_sys
    text = caption_sys.display_text(NARR[i])
    cues = []
    for s in caption_sys.split_sentences(text):
        cues.extend(caption_sys.cue_chunks(
            s, "en", measure=lambda t: len(caption_sys.cap_lines(t))))
    total_words = sum(len(c.split()) for c in cues)
    def ts(sec):
        h = int(sec//3600); m = int(sec%3600//60); s2 = sec%60
        return f"{h}:{m:02d}:{s2:05.2f}"
    tcur = 0.3; span = DURS[i]-1.0
    evts = []
    for c in cues:
        cd = span*len(c.split())/total_words
        evts.extend(caption_sys.cue_events(c, tcur, tcur + cd, ts))
        tcur += cd
    ass = caption_sys.HDR + "\n".join(evts) + "\n"
    open(f"{OUT}/ch{i+1}.ass", "w").write(ass)
print("frames + captions done")
