#!/usr/bin/env python3
"""Animated programmatic clips for Episode 17 — Projectors Technology.

Visual standards: the diagram itself animates (no Ken Burns); NO
progressive reveal (standard 12, Nov 27, 2026) — every information page
is COMPLETE from frame 1, and the only motion is the genuine
demonstrations. (A narration highlight ring followed the sentence
windows until it was retired series-wide Nov 28, 2026.)
Frames are PIL-rendered at native 30 fps, FULL segment length per beat
(segment = narration duration / 0.92, the build's own formula, + 0.5 s
headroom), in BOTH orientations: landscape 1280x720 -> clips/beatN.mp4,
portrait 720x1280 -> clips/portrait/beatN.mp4, so the build never loops
these clips. EXCEPTION: beat 1's landscape clip is the generated
atmospheric projector-beam clip (clips_gen/, converted separately) and
is NOT rendered here; beat 1's portrait clip is the programmatic beam
diagram drawn below. All text is rendered by this code (localizable).

Per-beat audit (Nov 27, 2026; full table in manifest.md):
  1 (portrait) screen filling with colour = the picture forming there
    (narration's own words) — demonstration, kept; "Chip? + light
    source?" was gated at t > 7 s -> frame 1, moved onto the beam so it
    no longer strikes through the PROJECTOR label.
  2 rainbow fringe + label were gated at t > 7.5 s (and drawn off-frame
    in portrait) -> frame 1, portrait repositioned to the empty space
    right of the wheel. Mirror flicker / wheel spin / sequential
    flashes are the DLP mechanism itself — demonstrations, kept.
  3 pixel-grid inset was gated at t > 7.5 s -> frame 1.
  4 nothing was withheld (contrast bars already at final values).
  5 ageing curves drew on progressively and the gamut bars grew in a
    stagger, speckle line gated at t > 8.2 s -> all complete frame 1.
  6 lumen bars grew (labels riding the growth) and the closing line
    was gated at t > 7.5 s -> bars/labels at final values frame 1,
    closing line frame 1. RGBW wheel spin is a demonstration, kept.
"""
import json, os, re, subprocess, math, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "clips")
os.makedirs(os.path.join(CLIPS, "portrait"), exist_ok=True)
BG = (16, 16, 20); FG = (240, 240, 235); MUT = (175, 175, 170); ACC = (255, 128, 0); ACC_TXT = (255, 255, 255)
RED = (255, 70, 60); GRN = (80, 255, 120); BLU = (90, 140, 255)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p, s): return ImageFont.truetype(p, s)
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
FPS = 30

# ---- segment lengths ----
ATEMPO = 0.92
def _dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "json", path],
                         capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])
SEG_DUR = {b: _dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO
           for b in range(1, 7)}
# ---------------- beat 1: beam -> screen (portrait render only) ----------------
def b1(dr, W, H, t):
    land = W > H
    if land:
        px, py, pw, ph = 60, H//2-55, 130, 110
        sx, sy, sw, sh = W-330, 90, 270, H-180
    else:
        px, py, pw, ph = W//2-65, H-260, 130, 110
        sx, sy, sw, sh = 60, 120, W-120, 620
    # beam cone
    if land:
        cone = [(px+pw, py+20), (sx, sy), (sx, sy+sh), (px+pw, py+ph-20)]
    else:
        cone = [(px+20, py), (sx, sy+sh), (sx+sw, sy+sh), (px+pw-20, py)]
    a = 40 + int(30*math.sin(t*2))
    dr.polygon(cone, fill=(255, 240, 200, a) if False else (60, 55, 40))
    dr.polygon(cone, outline=(120, 110, 80))
    # screen fills with colour as the picture forms (demonstration:
    # "it throws light ... and the picture forms there")
    u = ease((t-1.5)/5)
    dr.rectangle([sx, sy, sx+sw, sy+sh], fill=(235, 235, 230), outline=FG, width=4)
    if u > 0:
        fh = int(sh*u)
        for i in range(24):
            x0 = sx + i*sw//24
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([x0, sy+sh-fh, x0+sw//24, sy+sh], fill=c)
    dr.rectangle([px, py, px+pw, py+ph], fill=(45, 45, 55), outline=FG, width=3)
    dr.ellipse([px+pw-38, py+ph//2-16, px+pw-6, py+ph//2+16], fill=(255, 240, 190), outline=FG, width=2)
    dr.text((px, py+ph+14), "PROJECTOR", font=F(FB, 24 if land else 26), fill=MUT)
    dr.text((sx, sy-38), "BLANK SCREEN", font=F(FB, 24 if land else 26), fill=MUT)
    # the two questions — readable content, present from frame 1
    # (portrait: on the beam, clear of the PROJECTOR label it used to
    # strike through; landscape: below the build's header band)
    if land:
        qx, qy, qs = 60, 150, 32
    else:
        qx, qy, qs = 44, 972, 34
    dr.text((qx, qy), "Chip?  +  light source?", font=F(FB, qs), fill=ACC_TXT)

# ---------------- beat 2: DLP mirrors + wheel ----------------
_rng = random.Random(11)
_cells = [[_rng.random() for _ in range(32)] for _ in range(32)]
def b2(dr, W, H, t):
    land = W > H
    gx, gy = (70, 118) if land else (60, 170)
    cw = 24 if land else 30
    dr.text((gx, gy-52), "DMD — millions of tiny mirrors", font=F(FB, 30 if land else 30), fill=FG)
    for r in range(18):
        for c in range(32 if land else 20):
            ph = _cells[r][c]
            on = math.sin(t*6 + ph*12) > 0
            col = (235, 235, 240) if on else (45, 45, 55)
            x, y = gx + c*cw, gy + r*cw
            dr.rectangle([x, y, x+cw-3, y+cw-3], fill=col)
    wy = gy + 18*cw + (26 if land else 40)
    if land:
        cx, cy, rad = W-260, 330, 130
    else:
        cx, cy, rad = W//2, wy+150, 120
    # spinning colour wheel
    cols = [RED, GRN, BLU, (240, 240, 240)]
    a0 = t*140
    for i, col in enumerate(cols):
        dr.pieslice([cx-rad, cy-rad, cx+rad, cy+rad], a0+i*90, a0+(i+1)*90, fill=col, outline=(20, 20, 24), width=3)
    dr.ellipse([cx-16, cy-16, cx+16, cy+16], fill=(30, 30, 36), outline=FG, width=2)
    dr.text((cx-rad, cy+rad+12), "Colour wheel", font=F(FB, 26), fill=MUT)
    # sequential flashes on a mini screen
    fx = (70 if land else 60)
    fy = wy if land else cy+rad+70
    seq = [RED, GRN, BLU][int(t*3) % 3]
    dr.rectangle([fx, fy, fx+220, fy+(110 if land else 130)], fill=seq, outline=FG, width=3)
    if land:
        dr.text((fx+240, fy+40), "R → G → B, in sequence", font=F(FB, 24), fill=FG)
    else:
        dr.text((fx, fy+142), "R → G → B, in sequence", font=F(FB, 24), fill=FG)
    # rainbow fringe: white bar splits into RGB — present from frame 1
    # (portrait: in the empty space right of the wheel; the old spot was
    # off-frame, and beside the flash screen it lands in the caption band)
    if land:
        bx, by = fx+560, fy+16
    else:
        bx, by = 492, 850
    for k, col in enumerate([RED, GRN, BLU]):
        dr.rectangle([bx+k*14, by, bx+180+k*14, by+34], outline=col, width=5)
    dr.text((bx, by+50), "Rainbow effect", font=F(FB, 26 if land else 22), fill=ACC_TXT)

# ---------------- beat 3: 3LCD prism ----------------
def b3(dr, W, H, t):
    land = W > H
    if land:
        x0, y0 = 80, 360; prism = (620, 360); scr = (980, 360)
    else:
        x0, y0 = 90, 300; prism = (360, 640); scr = (360, 1010)
    beams = [(RED, -120), (GRN, 0), (BLU, 120)]
    for col, off in beams:
        if land:
            p1 = (x0+120, y0+off); p2 = (prism[0]-70, prism[1]+off//2); p3 = (prism[0], prism[1])
            dr.line([ (x0, y0+off), p1 ], fill=col, width=16)
            dr.rectangle([p1[0], p1[1]-52, p1[0]+26, p1[1]+52], outline=col, width=5)
            dr.line([ (p1[0]+26, p1[1]), p3 ], fill=col, width=12)
        else:
            p1 = (x0+off, y0); 
            dr.line([ (x0+off, y0-140), (x0+off, y0+60) ], fill=col, width=16)
            dr.rectangle([x0+off-52, y0+60, x0+off+52, y0+86], outline=col, width=5)
            dr.line([ (x0+off, y0+86), prism ], fill=col, width=12)
    # prism cube
    s = 74
    dr.rectangle([prism[0]-s, prism[1]-s, prism[0]+s, prism[1]+s], outline=FG, width=4)
    dr.line([prism[0]-s, prism[1]-s, prism[0]+s, prism[1]+s], fill=MUT, width=2)
    dr.line([prism[0]-s, prism[1]+s, prism[0]+s, prism[1]-s], fill=MUT, width=2)
    dr.text((prism[0]-s, prism[1]+s+12), "PRISM", font=F(FB, 24), fill=MUT)
    # combined beam out
    u = 0.6 + 0.4*math.sin(t*2)
    wcol = (int(235*u+20),)*3
    if land:
        dr.polygon([(prism[0]+s, prism[1]-26), (scr[0]-160, 200), (scr[0]-160, 520), (prism[0]+s, prism[1]+26)], fill=(70, 68, 60))
        dr.rectangle([scr[0]-160, 200, scr[0]-160+240, 520], fill=(235, 235, 230), outline=FG, width=4)
        for i in range(12):
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([scr[0]-160+i*20, 200, scr[0]-160+(i+1)*20, 520], fill=c)
        dr.text((80, 90), "White light split → 3 panels → recombined", font=F(FB, 32), fill=FG)
        dr.text((80, 620), "Colour brightness = white brightness", font=F(FB, 30), fill=ACC_TXT)
    else:
        dr.polygon([(prism[0]-26, prism[1]+s), (scr[0]-240, scr[1]-90), (scr[0]+240, scr[1]-90), (prism[0]+26, prism[1]+s)], fill=(70, 68, 60))
        dr.rectangle([scr[0]-240, scr[1]-90, scr[0]+240, scr[1]+150], fill=(235, 235, 230), outline=FG, width=4)
        for i in range(12):
            c = (int(120+120*math.sin(i*0.7+t)), int(90+90*math.sin(i*0.5+2)), int(200-80*math.cos(i*0.6)))
            dr.rectangle([scr[0]-240+i*40, scr[1]-90, scr[0]-240+(i+1)*40, scr[1]+150], fill=c)
        dr.text((50, 90), "3 panels → prism → one picture", font=F(FB, 32), fill=FG)
        dr.text((50, 150), "Colour = white brightness", font=F(FB, 30), fill=ACC_TXT)
    # pixel grid inset — present from frame 1
    gx, gy = (80, 480) if land else (60, 830)
    for r in range(4):
        for c in range(6):
            dr.rectangle([gx+c*30, gy+r*30, gx+c*30+26, gy+r*30+26], outline=(120, 120, 130), width=3)
    dr.text((gx+200, gy+30), "Pixel grid, up close", font=F(FR, 24), fill=MUT)

# ---------------- beat 4: LCoS reflective ----------------
def b4(dr, W, H, t):
    land = W > H
    if land:
        chip = (300, 430); scr = (880, 360)
        dr.line([(90, 180), chip], fill=(255, 240, 190), width=18)
        dr.line([chip, (scr[0]-140, 220)], fill=(200, 210, 255), width=18)
        dr.rectangle([chip[0]-90, chip[1]-14, chip[0]+90, chip[1]+14], fill=(90, 140, 255), outline=FG, width=3)
        dr.text((chip[0]-90, chip[1]+30), "LCoS chip — light bounces off", font=F(FB, 26), fill=FG)
        dr.rectangle([scr[0]-140, 200, scr[0]-140+280, 520], fill=(12, 12, 16), outline=FG, width=4)
        for i in range(14):
            c = (int(110+110*math.sin(i*0.7+t)), int(80+80*math.sin(i*0.5+2)), int(190-70*math.cos(i*0.6)))
            dr.rectangle([scr[0]-140+i*20, 200, scr[0]-140+(i+1)*20, 380], fill=c)
        dr.text((70, 90), "Best native contrast — deepest blacks", font=F(FB, 34), fill=FG)
        # contrast bars (always at final values — nothing withheld here)
        for i, (lab, v, col) in enumerate([("LCoS black", 0.06, ACC), ("3LCD black", 0.30, MUT), ("DLP black", 0.22, MUT)]):
            y = 580 + i*44
            dr.text((70, y), lab, font=F(FR, 24), fill=MUT)
            dr.rectangle([300, y+4, 300+int(500*v)+8, y+28], fill=col)
        dr.text((830, 580), "Lower bar = blacker black", font=F(FR, 23), fill=MUT)
    else:
        chip = (360, 700)
        dr.line([(110, 300), chip], fill=(255, 240, 190), width=18)
        dr.line([chip, (360, 1010)], fill=(200, 210, 255), width=18)
        dr.rectangle([chip[0]-90, chip[1]-14, chip[0]+90, chip[1]+14], fill=(90, 140, 255), outline=FG, width=3)
        dr.text((150, chip[1]+30), "LCoS — light bounces off", font=F(FB, 28), fill=FG)
        dr.rectangle([110, 90, 610, 260], fill=(12, 12, 16), outline=FG, width=4)
        for i in range(10):
            c = (int(110+110*math.sin(i*0.7+t)), int(80+80*math.sin(i*0.5+2)), int(190-70*math.cos(i*0.6)))
            dr.rectangle([110+i*50, 90, 110+(i+1)*50, 170], fill=c)
        dr.text((50, 1080), "Best contrast · deepest blacks", font=F(FB, 32), fill=ACC_TXT)
        dr.text((50, 1140), "Trade: price + brightness", font=F(FR, 28), fill=MUT)

# ---------------- beat 5: light sources ----------------
def b5(dr, W, H, t):
    land = W > H
    x0, y0 = (90, 150) if land else (60, 200)
    cw, chh = (700, 250) if land else (600, 330)
    dr.rectangle([x0, y0, x0+cw, y0+chh], outline=(120, 120, 130), width=3)
    dr.text((x0, y0-56), "UHP lamp — ageing over its life", font=F(FB, 30), fill=FG)
    # ageing curves complete from frame 1 (was a progressive draw-on)
    pts_b, pts_c = [], []
    for i in range(cw+1):
        u = i/cw
        pts_b.append((x0+i, y0+chh-(1.0-0.55*u)*chh*0.92-10))
        pts_c.append((x0+i, y0+chh-(0.5+0.3*u)*chh*0.92-10))
    dr.line(pts_b, fill=(255, 210, 60), width=6, joint="curve")
    dr.line(pts_c, fill=(255, 90, 160), width=5, joint="curve")
    dr.text((x0+cw-205, y0+12), "Brightness ↓", font=F(FB, 25), fill=(255, 210, 60))
    dr.text((x0+16, y0+chh-42), "Colour balance drifts", font=F(FB, 25), fill=(255, 90, 160))
    dr.text((x0, y0+chh+12), "Lamp hours →", font=F(FR, 23), fill=MUT)
    # gamut bars for the four sources — final widths from frame 1
    # (was a staggered grow-in)
    rows = [("UHP lamp", 0.45, MUT), ("LED", 0.62, GRN), ("Laser-phosphor ≈ DCI-P3", 0.78, ACC), ("RGB laser → Rec. 2020", 1.0, (0, 220, 255))]
    by = y0+chh+(56 if land else 70)
    bx = x0 if land else x0
    bw = 620 if land else 430
    barx = bx + (365 if land else 305)
    barw = 235 if land else 175
    for i, (lab, v, col) in enumerate(rows):
        y = by + i*(48 if land else 52)
        dr.text((bx, y), lab, font=F(FB, 24), fill=FG)
        dr.rectangle([barx, y+3, barx+barw, y+27], outline=(90, 90, 100), width=2)
        dr.rectangle([barx, y+3, barx+max(2, int(barw * v)), y+27], fill=col)
    # speckle line — present from frame 1 (was gated at t > 8.2 s)
    sy = by+4*(48 if land else 52)+6
    dr.text((bx, sy), "RGB laser flaw: speckle", font=F(FB, 25), fill=(255, 90, 80))

# ---------------- beat 6: white vs colour lumens ----------------
def b6(dr, W, H, t):
    land = W > H
    dr.text((70 if land else 50, 80), "The spec-sheet trap", font=F(FB, 34), fill=FG)
    base_y = 560 if land else 760
    x1 = 150 if land else 110; x2 = 480 if land else 400
    bw = 190 if land else 170
    # bars at final heights from frame 1, labels at final positions
    # (was a staggered grow-in with the labels riding the growth)
    h1, h2 = 380, 190
    dr.rectangle([x1, base_y-h1, x1+bw, base_y], fill=(245, 245, 245))
    dr.rectangle([x2, base_y-h2, x2+bw, base_y], fill=ACC)
    dr.line([70 if land else 40, base_y, (W-70 if land else W-40), base_y], fill=FG, width=3)
    dr.text((x1-10, base_y-h1-58), "3,000 lm", font=F(FB, 38), fill=FG)
    dr.text((x1, base_y+16), "WHITE", font=F(FB, 28), fill=FG)
    dr.text((x2-10, base_y-h2-58), "1,500 lm", font=F(FB, 38), fill=ACC)
    dr.text((x2, base_y+16), "COLOUR", font=F(FB, 28), fill=ACC)
    # RGBW wheel inset (spinning — demonstration of the white segment)
    cx, cy, rad = (980, 330) if land else (360, 1050), None, 120
    cx, cy = (980, 330) if land else (360, 1050)
    cols = [RED, GRN, BLU, (245, 245, 245)]
    a0 = t*60
    for i, col in enumerate(cols):
        dr.pieslice([cx-rad, cy-rad, cx+rad, cy+rad], a0+i*90, a0+(i+1)*90, fill=col, outline=(20, 20, 24), width=3)
    dr.text((cx-rad-10, cy+rad+12), "RGBW wheel: white segment", font=F(FB, 24), fill=MUT)
    # closing line — present from frame 1 (was gated at t > 7.5 s)
    dr.text((70 if land else 50, 640 if land else 900),
            "White brightness ≠ colour brightness", font=F(FB, 32 if land else 30), fill=(255, 90, 80))

DRAW = {1: b1, 2: b2, 3: b3, 4: b4, 5: b5, 6: b6}

def render(idx, W, H, out):
    D = SEG_DUR[idx] + 0.5  # segment length + headroom; build trims to fit
    nfr = int(D * FPS) + 1
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-framerate", str(FPS), "-i", "-", "-c:v", "libx264",
                             "-pix_fmt", "yuv420p", "-r", "30", "-an", out],
                            stdin=subprocess.PIPE)
    for k in range(nfr):
        t = k / FPS
        im = Image.new("RGB", (W, H), BG)
        dr = ImageDraw.Draw(im)
        DRAW[idx](dr, W, H, t)
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed beat {idx} -> {out}"
    print("clip", out, f"{D:.2f}s")

if __name__ == "__main__":
    _only = os.environ.get("ONLY_BEATS")
    beats = [int(x) for x in _only.split(",")] if _only else [1, 2, 3, 4, 5, 6]
    for i in beats:
        render(i, 720, 1280, os.path.join(CLIPS, "portrait", f"beat{i}.mp4"))
    for i in beats:
        if i == 1:
            continue  # landscape beat 1 is the generated beam clip — untouched
        render(i, 1280, 720, os.path.join(CLIPS, f"beat{i}.mp4"))
    print("all programmatic clips done")
