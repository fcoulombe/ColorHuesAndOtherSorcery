# B-clip plan — killing the looped-sequence repetition (Nov 26, 2026)

User note: "we're repeating very often the same video sequences… this is
probably valid for all episodes." Audit result (measured Nov 26, 2026):

- **Ep1 — DONE.** Every beat has two scenes (`clips/beatNb.mp4` +
  `build_two_scene()` in build_umbrella.py; beat 2 was already two-scene).
- **Ep3 (HSV) — EXEMPT.** Its clips are full-beat-length programmatic
  renders (26–32 s each), so nothing loops. The rework did it right.
- **Ep9 — VERIFIED + FIXED (Nov 26, 2026).** Beat 4's 92.7 s was NOT a
  long beat: its Umbrella narration was a dragged TTS take (Helio reads
  the same text in 22.9 s; ratio 4.05×, speech itself slowed, same
  failure as Ep14 beat 2). Re-recorded in sentence groups with the same
  voice → 26.6 s (ratio 1.16×); defective take kept as
  `ep21-optics-lenses/beat4-defective.bak.mp3`. A series-wide audit the
  same day (every audio-umbrella file vs its Helio original, flag
  >1.4×) found NO other dragged takes. With the narration fixed, beat
  4's segment is ~29 s over a 10 s clip (~2.9× loop) — Ep9 joins the
  normal B-clip queue like the others; Ep12 stays the worst offender.
- **Every other episode (2, 4–8, 10–17): clips are ~10 s, beats run
  17–43 s → each beat loops its one sequence ~2–4.3×.** These need
  B-clips, wired exactly like Ep1: clip A first half, clip B second half,
  narration continuous, total duration unchanged (subtitles stay valid).

Some episodes already have UNUSED alternate clips on disk — check before
generating: ep5 `beat1gen-swatches.mp4`, `beat3gen.mp4`; ep10
`beat2-atmospheric.mp4` + `media-generation-ep10-beat3/beat4…` files;
ep12 `beat1gen-tv-glow.mp4`, `beat5gen-pixel-shimmer.mp4`. If an alternate
fits its beat's second half, wire it instead of generating.

Generation budget: max 6 videos per work session. Batches below are in
priority order (worst loop factor first). Prompts follow the house style:
concept-true second angle on the same beat, no people, no readable text.

## Batch 1 — Ep12 Screens (worst in the series)
STATUS (Nov 26, 2026, later session): b1, b2, b3 GENERATED and
frame-verified (pixel-grid glide / LCD cross-section with LC molecule
layer / LED-zone dimming plane) — in clips/ as beat1b/beat2b/beat3b.mp4.
b5 ADOPTED from the existing alternate: beat5gen-pixel-shimmer.mp4
copied to beat5b.mp4 (macro self-lit pixels, fits the OLED beat);
beat1gen-tv-glow.mp4 was REJECTED for b1 (living-room mood shot, does
not depict the pixel-grid concept). b4 (QLED) and b6 (MicroLED) FAILED
with upstream media errors (502/503) on the first attempt; RETRIED and
GENERATED Nov 26, 2026 (evening): beat4b.mp4 (blue beam entering a
nanocrystal layer, converting to saturated red/green clusters) and
beat6b.mp4 (macro grid of individual RGB diodes, some dark) — both
10 s, frame-verified, synced to the Mac. Ep12's LANDSCAPE B-clip set is
COMPLETE (6/6).
PORTRAIT SET (added Nov 26, 2026, evening session): Ep12's build uses
separate portrait-native clips (clips/portrait/), so rotation needs
portrait B-clips too — the landscape-only set would have left portrait
looping. All 6 portrait B-clips GENERATED native 720x1280, 10 s,
frame-verified (LCD cross-section / QLED conversion / OLED night-sky
spot-checked), installed as clips/portrait/beatNb.mp4 and synced to the
Mac. NOTE for every later batch: episodes with clips/portrait/ need
BOTH orientations generated (12 clips per episode); Ep1/Ep2 are the
exception (portrait derives from landscape segments). WIRING
(build_two_scene into BOTH stages of ep12's build_umbrella.py) waits
until the owner's current local build_all run finishes, so scripts
don't change mid-build.
WIRING DONE (Nov 26, 2026, late evening — owner green light: "Ep12
could use nicer animations"): build_umbrella.py gained a
BEAT_CLIP_B map (all 6 beats) + make_two_scene_vtrack() (Ep1 pattern);
both the landscape and portrait stages now play A clip first half /
B clip second half under continuous narration, loop joins crossfaded.
Verified with a full VM build: plain totals IDENTICAL to the
pre-change umbrella build (landscape 227.629583 s, portrait
227.636667 s — subtitles stay valid), every segment duration matched
the baseline exactly, stereo 48 kHz, no silences ≥1.2 s, and
second-half frame grabs confirm the B scenes on screen (landscape
beat 1 subpixel grid, beat 2 LCD cross-section; portrait beat 4 QLED
nanocrystals, beat 6 MicroLED grid — saved in ep12's verify/).
Updated build_umbrella.py synced to the Mac byte-verified. Ep12
B-clip work is COMPLETE (generation + wiring).
- b6 MicroLED/plasma/recap (43 s, 4.3×): "Extreme macro of a microLED
  panel surface, thousands of tiny self-lit red green and blue diodes
  glowing independently, some switching off to pure black, no text"
- b5 OLED (39 s): "A dark room with an OLED screen showing a night sky,
  the black parts of the image completely black and lightless while the
  stars shine, camera slowly orbiting the screen, no people, no text"
- b2 LCD/LED-LCD (34 s): "Cross-section view of an LCD panel with a bright
  backlight behind a grid of liquid crystal shutters opening and closing
  over colored filters, light leaking through the closed shutters, no text"
- b4 QLED (34 s): "A beam of blue light passing through a film of glowing
  quantum dots, the dots converting the light into pure saturated red and
  green, sparkling nanocrystal layer close-up, no people, no text"
- b1 Pixel grid (30 s): "Slow drone-like glide over a vast glowing grid of
  RGB subpixels stretching to the horizon, each pixel a tiny trio of red
  green and blue lights, no text"
- b3 Mini LED (30 s): "A backlight plane of hundreds of tiny LED zones
  dimming and brightening independently in waves behind a translucent
  screen, local dimming made visible, no people, no text"

## Batch 2 — Ep14 Y'CbCr
- b2 Luma/colour difference (38 s): "A colorful street scene splitting
  into a sharp black-and-white layer and a soft blurry color layer
  floating apart like glass panes, then recombining, no people, no text"
- b3 Conversion (38 s): "Three glowing channels of red green and blue
  light flowing through a rotating mathematical prism and emerging as one
  bright white-gold stream and two muted color streams, no text"
- b6 Plane layout (34 s): "Overhead view of a video frame separating into
  stacked transparent sheets, one detailed grey sheet and two smaller
  soft color sheets being filed into a data grid, no people, no text"
- b4 Range full vs TV (32 s): "Two identical gradient ramps side by side
  on a dark background, one using the full height of a tall frame, the
  other squeezed into a shorter middle band with empty space above and
  below, no text"
- b5 Chroma subsampling (32 s): "A sharp colorful mosaic of tiny squares
  where the brightness detail stays crisp while the color squares merge
  into bigger blocks of four, zooming out until it looks identical, no text"
- b1 Why Y'CbCr exists (28 s): "An old black-and-white television glowing
  in a dark room slowly gaining color as two faint color signals fade in
  around its sharp grey image, vintage broadcast mood, no people, no text"

## Batch 3 — Ep16 HDR
- b2 Wide gamut (38 s): "A glowing triangle of color expanding outward on
  a dark horseshoe-shaped spectrum, swallowing new saturated colors at
  its edges as it grows, no text"
- b3 PQ (36 s): "A staircase of light climbing from near-total darkness
  to a blinding bright landing, with many more small steps crowded at the
  dark bottom than at the bright top, no people, no text"
- b5 Static vs dynamic metadata (33 s): "A movie scene of a sunset shown
  twice, once graded with one fixed setting for the whole scene and once
  re-graded shot by shot so every frame glows at its best, no people, no
  readable text"
- b6 Dolby Vision (33 s): "A cinema screen in a dark theater whose image
  subtly re-tunes itself scene by scene, shadows opening and highlights
  rolling off smoothly as if guided, no people, no text"
- b4 HLG (30 s): "A live broadcast camera view of a stadium at dusk being
  shown simultaneously on an old dim television and a bright modern one,
  the same signal looking right on both, no people, no readable text"
- b1 What HDR is (29 s): "A window in a dark room opening onto a bright
  landscape, the interior shadows stay deep and detailed while the
  exterior is dazzling, both readable at once, no people, no text"

## Batch 4 — Ep10 Display Fundamentals + Ep2
- ep10 b2 CRT (36 s): use the existing `beat2-atmospheric.mp4` if it fits;
  else "Phosphor dots on a curved CRT glass glowing as an electron beam
  sweeps across them line by line, trails fading behind the beam, macro
  view, no text"
- ep10 b4 Screens (35 s): wire the existing media-generation beat4 file if
  unused; else "A wall of different screens in a dark showroom, each
  showing the same sunset with visibly different contrast and glow, slow
  pan, no people, no readable text"
- ep10 b3 Projectors (34 s): wire the existing media-generation beat3 file
  if unused; else "A projector beam cutting through darkness and dust,
  the cone of light widening toward a bright screen, cinema mood, no
  people, no text"
- ep10 b1 Contrast ratio (32 s): "A split screen of pure black against
  brilliant white with a grey gradient between them being measured by a
  rising brightness scale of light, abstract and clean, no text"
- ep10 b5 No free lunch (34 s): "A balance scale in darkness weighing a
  glowing bright panel against a deep black panel, tipping back and
  forth, neither side winning, no people, no text"
- ep2 ch4 Color depth (31 s): "A smooth color gradient on a dark screen
  slowly gaining more and more intermediate steps until the visible bands
  melt into a perfectly smooth ramp, no people, no text"

## Batch 5 — Ep2 remainder + Ep5
- ep2 ch6 Banding/recap (30 s): "A dawn sky gradient with visible banding
  stripes that slowly dissolve into a smooth gradient as dithering noise
  sparkles across it, no people, no text"
- ep2 ch3 Additive/subtractive (28 s): "Beams of red green and blue light
  mixing to white on a dark stage, then the same colors as inks swirling
  together into near-black in a glass dish, two halves of one shot, no text"
- ep2 ch1 Model is math (26 s): "Glowing numbers and coordinate axes in
  dark space folding into a cube of pure color, mathematics becoming a
  color solid, no readable text"
- ep2 ch2 RGB primaries (25 s): "Three spotlights in red green and blue
  sweeping across a dark wall, their overlaps blooming into cyan magenta
  yellow and white, no people, no text"
- ep2 ch5 Quantization (24 s): "A smooth ramp of light being sliced into
  a staircase of flat steps by a descending grid of horizontal lines,
  each step locking to the nearest line, no text"
- ep5 b5 White points (34 s): "The same white sheet of paper under a
  candle, a tungsten bulb and daylight from a window in sequence, the
  paper's white point shifting warm to cool while it stays 'white', no
  people, no text"

## Remaining (draft prompts, wire after batches 1–5)
- Ep4 (beats 28–35 s): b3 XYZ — "A 1931 laboratory scene in stylized form,
  three colored lights being matched to a test color by turning dials,
  abstract, no people, no readable text"; b4 mixing flaw — "Two colors
  mixing along a straight glowing line that bulges unevenly, equal steps
  looking unequal, no text"; b5 Pantone — "A fan deck of color swatches
  being flipped beside a printing press sheet, one swatch matching the
  printed color exactly, no readable text"; b2 adaptation — "A room whose
  light shifts from warm to cool while a white card slowly re-balances,
  then a color-blind simulation palette fading in beside it, no people";
  b1 LMS — "Inside a stylized eye, three types of cone cells lighting up
  in overlapping waves of long medium and short wavelengths, no text";
  b6 recap — "Three doors labelled by imagery only: an eye, an equation
  glow, an ink drop, opening in sequence onto the same color, no text"
- Ep5 rest: b6 transfer — "Light entering a camera sensor becoming an
  electrical signal wave, then the wave becoming light again on a screen,
  a round trip through a glowing cable, no text"; b4 primaries — "Two
  triangles of light on a dark spectrum, the bigger one reaching further
  into green, colored corners pulsing, no text"; b1 model vs space —
  "An abstract wireframe color solid gaining fixed anchors and a white
  point marker, turning from pure math into a mapped space, no text";
  b2 gamut — use `beat3gen.mp4` if it fits beat 2's second half, else a
  rotating triangle of light inside a horseshoe spectrum; b3 spectral
  locus — use `beat1gen-swatches.mp4` if it fits, else a prism splitting
  white light into a curved rainbow boundary
- Ep6 (26–31 s): b4 eyes/gamma — "A dark scene brightening in perceptual
  steps, each step looking equally brighter to an eye silhouette, no
  text"; b1 stops — "A landscape photograph with rings of light doubling
  in brightness one stop at a time from shadow to highlight, no people";
  b5 BT.1886 — "A television in a dim room whose gamma curve glows above
  it, bending to match the room's ambient light, no readable text";
  b6 tone mapping — "A high-contrast scene of sun and shadow being gently
  compressed, highlights rolling off and shadows lifting while detail
  survives everywhere, no people"; b2 squeeze — "A wide glowing scale of
  brightness being squeezed into a narrower one, its ends folding
  softly instead of clipping, no text"; b3 gamma — "A straight diagonal
  line of light bending into a smooth curve as a hand-less dial turns,
  mid-tones lifting, no text"
- Ep7 (24–29 s): b3 cones — "A retina surface in daylight with cone cells
  sparkling in red green and blue clusters, fine detail resolving, no
  text"; b5 light — "Sunlight through a window changing angle and color
  across a room from dawn to noon to dusk in one smooth pass, no people";
  b1 visual system — "Light entering an eye and travelling as glowing
  signals along a nerve pathway toward a stylized brain, no text";
  b6 color temperature — "A black metal bar heating from deep red through
  orange to white-hot, its glow color shifting with temperature, no
  text"; b2 rods — "A moonlit garden in near monochrome, shapes visible
  but colors drained, rod vision mood, no people"; b4 LMS input —
  "Three overlapping sensitivity curves as glowing ribbons responding to
  a passing spectrum of light, no text"; b7 contrast — "Grey squares on
  black and white backgrounds appearing different though identical, the
  backgrounds sliding apart to reveal the trick, no text"
- Ep8 (24–35 s): b7 BT.1886/CICP (35 s) — "A stream of glowing metadata
  tags flowing alongside a video signal into a television, the TV reading
  them and adjusting its picture, no readable text"; b5 Rec.2020 (31 s) —
  "A huge triangle of laser-pure colors expanding over a dark spectrum,
  dwarfing two smaller triangles inside it, no text"; b1 What BT means —
  "A wall of old broadcast monitors from different decades all showing
  the same test scene slightly differently, standards evolving, no
  people, no readable text"; b2 Reading the table — "Rows of glowing
  specification lines being checked off by a moving highlight, abstract
  document in dark space, no readable text"; b4 Rec.709 — "A living-room
  HDTV showing a crisp colorful nature scene, the HD era arriving, no
  people, no readable text"; b3 Rec.601 — "A vintage CRT television with
  a slightly soft interlaced image glowing in a dark retro room, no
  people, no readable text"; b6 Rec.2100 — "A television picture gaining
  HDR brilliance and a wider color triangle in one smooth upgrade sweep,
  no people, no text"
- Ep11 (25–34 s): b2 DLP (34 s) — "A microscopic array of tiny mirrors
  tilting back and forth thousands of times, flickering light toward and
  away from a lens, macro view, no text"; b5 light sources (31 s) — "A
  projector lamp, an LED array and a laser diode side by side igniting
  in sequence, their beams differing in purity, no people, no text";
  b6 brightness (28 s) — "A projector image of white paper versus the
  same projector showing saturated colors, the colors visibly dimmer
  than the white, split view, no text"; b1 throws light (27 s) — "A
  small projector in a dark room throwing a widening cone of light that
  lands as a bright movie image on a wall, no people, no text";
  b4 LCoS (27 s) — "Light reflecting off a mirror-like chip through a
  liquid crystal layer, colors separating and recombining in a prism,
  macro optical view, no text"; b3 3LCD (25 s) — "White light splitting
  through dichroic mirrors into red green and blue paths, each crossing
  its own panel, then recombining in a prism into one image, no text"
- Ep13 (26–34 s): b3 sRGB (34 s) — "The familiar triangle of sRGB glowing
  on a dark spectrum while monitors phones and TVs around it all agree
  on the same colors, no people, no readable text"; b1 SDR (30 s) — "An
  old living-room TV picture with modest brightness and contrast, cozy
  and limited, a window of brighter real light beside it, no people";
  b4 transfer function (29 s) — "A curve with a straight toe near black
  bending into a smooth power curve, traced by a moving point of light,
  no text"; b2 gamma (26 s) — "A CRT-era monitor brightening its
  mid-tones as a gamma curve bends above it, no readable text"
- Ep15 (17–20 s, ~2× — lowest priority, optional): b1 — "A cinema
  projector beam carrying a wider triangle of color than a home TV,
  theater darkness, no people, no text"; b3 — "Two triangles of color,
  cinema and display versions, shifting slightly against each other on a
  dark spectrum, no text"; b2 — "A phone and a cinema screen showing the
  same saturated teal-and-orange scene, nearly identical, no people"
- Ep17 (20–31 s): b6 CMYK (31 s) — "Four printing plates in cyan magenta
  yellow and black sliding over one another, a full-color image building
  up layer by layer on paper, no readable text"; b5 CMYK intro (28 s) —
  "Three ink puddles in cyan magenta and yellow merging toward darkness,
  a fourth black puddle deepening the shadows, macro, no text"; b1
  subtractive (25 s) — "White light passing through stacked colored
  filters, each filter removing part of the spectrum until almost
  nothing remains, no text"; b3 mixing layers (22 s) — "Two translucent
  layers of paint overlapping on glass, the overlap darker and richer
  than either layer alone, backlit, no people, no text"; b4
  Kubelka–Munk (21 s) — "Paint pigments as tiny particles scattering and
  absorbing light inside a translucent layer, rays bouncing between
  grains, macro abstraction, no text"; b2 one layer (20 s) — "A single
  brushstroke of paint on white paper, light entering it and bouncing
  back tinted, extreme close-up, no people, no text"

## Wiring pattern (same as Ep1)
Per episode: add a `BEAT_CLIP_B`-style map + `build_two_scene()` to
build_umbrella.py (copy Ep1's), name generated files after the beat they
extend (e.g. `clips/beat6b.mp4`; Ep2 uses `clips/chNb.mp4`). Builders
that assemble segments differently (Ep2's chapter builder, Ep9) need the
branch placed in their own segment loop. Durations must not change.
After wiring: rebuild on the Mac via build_all.py, re-verify (video ==
audio duration, stereo, frame-grab both halves of a rotated beat).
