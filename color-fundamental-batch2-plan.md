# Color Fundamental — Batch 2 plan (prepared 2026-11-25)

Goal (user, 2026-11-25): clearly explain the complicated concepts of colors.
Test format: one concept per ~10-second video, plain language, visual first,
with a matching accurate infographic per concept. User said: make many videos
if needed. Batch 1 (delivered 2026-11-25 03:46 UTC) covered: what color is,
additive vs subtractive, model vs space vs gamut, L/M/S cones, describing one
exact color (hue/saturation/lightness), and white point (D50 vs D65).

Batch 2 covers the second half Batch 1 explicitly left out: gamma / transfer,
Y'CbCr, dynamic range / tone mapping, and the Rec. standards / CICP.

## Fix first: Batch 1 infographic 2 (additive vs subtractive)

Do NOT regenerate this with an image model — the Batch 1 version got the
color math wrong. Draw it programmatically (SVG / code) so the overlaps are
forced correct:

Additive (lights, black background):
- R + G = Yellow, G + B = Cyan, B + R = Magenta
- R + G + B (centre) = White
- No light = Black

Subtractive (inks/paints, white background):
- C + M = Blue, M + Y = Red, Y + C = Green
- C + M + Y (centre) = Black (in theory; real inks give a muddy dark brown,
  which is why printers add a separate K / black ink — CMYK)
- No ink = White (the paper)

Checklist before publishing: centre of additive diagram is white, centre of
subtractive diagram is labelled black, each pairwise overlap matches the
table above.

## Batch 2 — six concepts, one video each

1. **Gamma — why your image is not linear**
   Script line: "Cameras capture light linearly, but screens and eyes don't
   work that way — so we bend the numbers on purpose, and that bend is gamma."
   Visual: a straight diagonal line vs the same line curved; a photo that
   looks washed out when the bend is removed.

2. **Transfer functions — the bend has a name**
   Script line: "sRGB, PQ and HLG are just different agreed bends — pick the
   wrong one and a correct file looks too dark or too flat."
   Visual: same image shown three ways, labelled with the transfer used.

3. **Y'CbCr — brightness separate from color**
   Script line: "Your eyes care far more about brightness than color detail,
   so video stores brightness at full resolution and color at less."
   Visual: split a frame into Y' (sharp greyscale) + Cb/Cr (blurry color);
   recombine. Note: prime on Y' = gamma-encoded, not linear light.

4. **Dynamic range — how much brightest-to-darkest**
   Script line: "Dynamic range is the distance between the darkest shadow
   and the brightest highlight a system can hold at the same time."
   Visual: a scene with crushed blacks / blown highlights vs the same scene
   with both ends kept.

5. **Tone mapping — fitting a big range into a small one**
   Script line: "When the scene has more range than the screen, tone mapping
   decides what to squeeze — and what to give up."
   Visual: an HDR scene compressed to SDR two ways: clipping (hard cutoff)
   vs a smooth roll-off in the highlights.

6. **Rec.601 / 709 / 2020 / 2100 + CICP — the agreed boxes**
   Script line: "A Rec. standard is an agreement: these primaries, this
   white, this transfer. CICP is just the label that travels with the file
   saying which agreement it used."
   Visual: nested gamut triangles on the CIE horseshoe — 601 smallest,
   709 next, 2020 widest; BT.2100 = BT.2020 primaries + PQ/HLG transfer.
   Naming note (from 2026-11-24): Rec.709 = ITU-R BT.709, Rec.2020 = BT.2020;
   the number is not a year.

## Accuracy checks before any Batch 2 video is generated

- Verify each script line against the Color Fundamental / More Color
  Fundamental tabs of "Color Science for Computer Graphics"
  (Doc ID 14c_pg_VjXG2m1f9EDaAUTxIvJsKMNd8dPUQZLdh2FUM, anyone-with-link
  read confirmed 2026-11-25) — do not script from this plan alone.
- Any diagram with overlaps, gamut triangles or transfer curves must be
  drawn programmatically, not image-generated (lesson from Batch 1
  infographic 2).
- Muse cannot watch video playback, so the user still needs to eyeball
  the diagram frames inside each generated clip before calling it
  publishable.

## Still open after Batch 2

- User has not yet reacted to Batch 1 (delivered overnight 2026-11-25);
  his verdict on style/length decides whether Batch 2 uses the same look.
- Format decision remains open: book vs short-form series vs something
  else. Batch 1 assistant take: series first, text becomes the script.
