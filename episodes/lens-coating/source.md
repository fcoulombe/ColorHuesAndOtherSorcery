# Source anchors — What is a Lens Coating? (Ep49)

TRIM NOTE (Dec 26, 2026): narration trimmed under the owner-approved mix (words per beat now [156, 161, 176, 153]); compressions only — definitions kept in substance, no claim added. TRIM — Dec 26, 2026 (owner-approved Optics mix): 803 -> 646 words; all four beats re-recorded whole (Rueful Umbrella), timings re-derived. Inside the re-records: beat 4's 'Episode 84's negotiations' corrected to Episode 49 (Lens Aberration, 169 order), and beat 4's spoken planning-language artifact 'the principle is the one from beat two' replaced with a direct statement (same class as Concave's fix). B3's 'visible receipt line kept whole per the proposal's survive list. Old out/ finals are STALE.


Carried from the approved draft's fact record
(files/doc-review/ep49-lens-coating-script-draft-2026-12-21.md).
Wikipedia base: "Anti-reflective coating" (index-matching
and interference coatings; multilayer stacks; moth-eye) and
"Thin-film interference" (quarter-wave layer, magnesium
fluoride, residual reflectance); the four-percent figure
from "Fresnel equations" as carried in Episode 36.
Checked live Dec 21, 2026.

- Bare glass head-on: R = ((n1 − n2)/(n1 + n2))² = 4.0% for
  n = 1.5 in air (Episode 36's figure, carried unchanged so
  the episodes cannot drift apart).
- Compounding: ten air–glass surfaces at 4% pass
  0.96^10 ≈ 66% — beat 1's "barely two-thirds". The
  dozen-surfaces zoom framing is Episode 39's own, kept
  consistent (a ten-element lens has twenty interfaces, not
  all air–glass; "a dozen or more surfaces where glass
  meets air" is the conservative count both episodes use).
- Single layer: quarter-wave film, index ideally the square
  root of the substrate's; magnesium fluoride (n ≈ 1.38
  vs ideal ≈ 1.23) brings a glass surface to roughly one
  percent. Physical thickness ≈ 100 nm at the design
  wavelength (quarter-wave of green inside the film).
- Multilayers: alternating contrasting-index films; low
  reflectance across a band of wavelengths and angles;
  "a few tenths of a percent" for a good broadband surface
  is the commonly published range, stated in narration as
  an approximation.
- The colored sheen: residual reflectance is
  wavelength-dependent — purple, green or amber bloom
  (Episode 39's "purple and green" + amber, the third
  commonly seen hue).
- Moth eye: hexagonal bumps ≈200 nm high on ≈300 nm
  centers, sub-wavelength, giving a continuous index
  gradient (Canon's SWC is the article's named camera
  example) — beat 4 keeps the structure, drops dimensions.
- References to Reflection (36) and Interference (39) are
  BACKWARD references (owner's standing flag): both
  episodes precede this one in the final order; the
  narration's "earlier in this series" phrasing is as
  drafted and stays.

PRODUCTION RULES from the draft's flags:
- The single-layer residue is spoken as "about one
  percent" (sources range ≈1.0–1.3%); do not print a more
  precise figure — the series speaks with one voice
  (Episode 39 settled the same figure).
- No layer count for "multicoating" is printed (makers use
  the word for anything from three layers to dozens).
- "About a hundred nanometres" covers the tuning range;
  do not print per-color thicknesses.
- Withheld, do not add: Rayleigh's 1886 tarnish anecdote,
  index-matching as a separate named mechanism, hard /
  scratch coatings, dielectric mirror coatings.

## With/without demonstration (added Dec 31, 2026, owner direction)

Beat 1's close now shows one photograph (clips/demo-lake.png — a
lake at dawn, shot into the sun) rendered two ways by the
simulation in make_clips.py `_demo_frames`, keyed to the
episode's own figures: UNCOATED — a chain of aperture-shaped
ghosts along the sun-centre axis (each a double bounce between
~4%-reflecting surfaces) plus a warm veiling lift, strongest
near the sun, that raises the shadows and drops contrast;
COATED — the untouched photograph, ghosts at ~1/16 strength
tinted with the coating's residual magenta-green. Disclosure:
the ghost stamps are amplified relative to a strict
0.04 x 0.04 of scene luminance, because the sun in the frame is
clipped far above scene luminance — they match the chain a real
uncoated lens shows against the sun and are sized to read at
phone size. No sharpening is applied anywhere; the coated frame
is the photograph itself.

## Opening glare simulation (added Dec 31, 2026, owner hybrid ruling)

Beat 1's opening is the episode's cinematic plate (clips/plate-bloom.mp4
— a lens under a warm source) full-frame. Its uncoated state is the same
photograph with a warm veiling lift, strongest over the front element,
and a soft bloom halo added by `_opening_plate` in make_clips.py,
crossfading to the untouched photograph as the coating "lands" (the
opening's original coat_u sweep, 2.5 s -> 11.5 s). Disclosure: as with
the with/without demonstration above, the wash is a simulation keyed to
the episode's ~4%-per-surface figures, scaled to the plate's dark grade
and sized to read at phone size; the coated state is the photograph
itself, unmodified, and no sharpening is applied anywhere. The
ray-traced hero element that previously floated over this plate was
removed under the owner's Dec 31, 2026 hybrid ruling; beat 4's element
train was rebuilt as a flat 2D construction in the same pass.
