# Source anchors — What is Lens Aberration? (Ep48)

TRIM NOTE (Dec 26, 2026): narration trimmed under the owner-approved mix (words per beat now [158, 145, 169, 160]); compressions only — definitions kept in substance, no claim added. Beat 4's cancel sentence carries the number repair: the promise it answers was Concave's close, now Episode 46 (was 'Episode 82' in the old 125 map). Beat 1's 'the last three episodes' and 'a bargain the F-number episode will cash in full' — the F-number tail was trimmed per the itemized plan; the forward reference itself remains true (F-Number sits in Cameras) but is no longer cashed as a promise. Beat 1 S1's 'last three episodes' is TRUE under the mix (Concave, Focal Length, Angle of View precede).




Carried from the approved draft's fact record
(files/doc-review/ep48-lens-aberration-script-draft-2026-12-21.md).
Wikipedia base: "Optical aberration" (the five monochromatic
Seidel aberrations + the chromatic pair), "Chromatic
aberration" (longitudinal and lateral forms; achromatic and
apochromatic corrections), "Lens" § History (Hall 1733,
Dollond's 1758 patent). Checked live Dec 21, 2026.

- Spherical aberration: marginal rays of a positive lens are
  refracted too strongly and cross nearer the lens; stopping
  down refuses the rim rays (the F-Number article states the
  resulting sharpness bargain explicitly).
- Chromatic: index varies with wavelength, blue bent more
  than red. Longitudinal — wavelengths focus at different
  axial positions; stopping down mitigates via depth of
  focus. Lateral — images differ in size, fringes grow with
  distance from the axis; the aperture cannot touch it.
- Coma: successive aperture zones image an off-axis point as
  displaced, growing circles piling into a comet.
- Astigmatism: tangential and sagittal foci at different
  distances — beat 3's spoked wheel (spokes sharp or rim
  sharp, never both).
- Field curvature: the image of a flat object forms on a
  curved (Petzval) surface; a flat sensor cannot hold center
  and corners sharp together.
- Distortion: magnification varies across the field —
  barrel (falls with height, typical of wide lenses),
  pincushion (rises, typical of telephotos); displaces
  points without blurring them.
- Achromatic doublet: strong positive crown + weaker
  negative flint; the flint's stronger dispersion cancels
  the crown's color error while net converging power
  remains; two wavelengths (red, blue) share one focus; the
  residue is the secondary spectrum. Apochromat: three
  wavelengths to one focus, low-dispersion / fluorite glass.

PRODUCTION RULES from the draft's flags:
- THE COUNT IS PRESENTATIONAL, NOT CANONICAL (owner's
  standing flag): the narration names six defects treating
  chromatic as one family with two forms (Seidel counts
  five monochromatic + chromatic; some texts total seven).
  Do NOT print "the six aberrations" — or any total count —
  on screen as a canonical claim.
- Distortion's direction (barrel-in-wide, pincushion-in-
  telephoto) is the typical pattern, not a law; visuals
  show the typical pairing as the narration states it, no
  stronger.
- Coma's tail direction (toward / away from the axis) is
  design-dependent; the narration commits to none — the
  drawn comet must not label a direction as canonical.
- Withheld, do not add: Seidel / third-order theory by
  name, spherochromatism, the Abbe number, named designs
  (Cooke triplet, double-Gauss), vignetting.

---
PHOTO REWORK (Dec 31, 2026, owner's review note: "you show
patterns but it'd be real useful if you could show the
aberrations on a photograph or an image"): every aberration is
now demonstrated on ONE generated photograph (a dusk street of
globe lamps, straight facades, backlit branches and a spoked
bicycle wheel — clips/plate-photo.jpg, AI-generated, LFS),
carried through the whole episode: spherical blooms on it in
beat 1, longitudinal chromatic defocus + a branch inset in
beat 2's opening, lateral chromatic radial channel rescale in
beat 2's close, and beat 3's four panels show coma, the wheel
under astigmatism, a field-curvature focus sweep and a
barrel/pincushion miniature of the same frame. Simulations:
photo_demos.py (numpy + PIL) — channel-separation/defocus
models for the chromatic pair, spatially varying blur true to
each PSF's shape (spherical mixture disc, radial comet fans,
tangential/sagittal line-foci split on the wheel crop,
radially graded focus blend), pure radial remap for
distortion. SHAPES are the true behaviours; AMPLITUDES are
demonstrative — the lateral-CA split (~10 px at the corners),
the coma fan length and the spherical disc are amplified past
a good lens's, toward a poor lens wide open, so each effect
reads at a glance and at phone size. The 2D constructions
(spherical fan, per-color fans, doublet) stay where they
explain mechanism. Narration unchanged — no line named a
pattern visual that the photograph does not also contain.
