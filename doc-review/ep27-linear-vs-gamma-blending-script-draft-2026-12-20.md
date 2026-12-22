# Episode 63 — What is Linear vs Gamma Blending? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the closing episode of the Alpha Compositing section
(Episodes 58–63), commissioned the same day.

Placement: Episode 63, closing the Alpha Compositing
section. It hands off to nothing specific: the next section
(Color in Software, from Episode 64) is another draft set,
so the close is a generic gesture at "the tools that run
this pipeline", per the section plan.

Continuity — the Ep8 overlap, handled head-on: Episode 8's
beat 3 ("sRGB Framebuffer Blending") already teaches the
core lesson in full — decode, blend in linear, re-encode,
and the encoded-space failure ("Blend in encoded space
instead, and translucent overlaps come out too dark, with a
visible fringe where they meet"). This episode therefore
does NOT re-teach it. Beat 1 quotes the earlier warning in
one breath, names its home (the framebuffer), and states
what is new here: the same error inside compositing, where
the averaging is weighted by coverage. The new material is
beats 2–4: the size of the error in numbers (the stored
half that is a fifth of the light), why alpha aims the
error at exactly the semi-transparent pixels (coverage
weighting in encoded space, the hue shift, premultiplication
done in linear), and the full linear pipeline as a workflow
— including the one channel that is never encoded. It also
collects Episode 61's second fringe (straight-alpha
filtering) and separates the two causes explicitly, as
Episode 61 promised. Series wording rule applied
throughout: "blend in gamma space", not "blend in encoded
space" — except where Episode 8's own sentence is being
recalled, which keeps its wording inside the reference.
Backward references: Episode 7 (transfer functions), Episode
13's spoken hook ("light it, blend it, composite it — and
you owe one more step", cashed in beat 4's pipeline without
quoting it), Episode 21 (scene-linear float buffers).

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice
("G P U", "H D R", "S D R" where needed). Decimals and
counts are written as the narrator says them ("point five",
"one twenty-eight"). Narration as drafted: 799 words,
≈5:23 at the series' measured pace. Beat headers below are
planning aids for this draft only — they never reach the
screen.

Factual base (per the owner's standing direction): there is
no dedicated Wikipedia article for this episode (Dec 20,
2026 Wikipedia mapping, gap 5). The home material is "Alpha
compositing", § "Gamma correction", with "Gamma correction"
behind it, and the practitioner companion — John Novak,
"What Every Coder Should Know About Gamma" (2016) —
verified Dec 20, 2026 before citing, as the mapping
required: the essay exists at the author's blog under that
title and date, and its worked numbers are the ones beat 2
uses.

## Beat 1 — A Bug This Series Has Met Before (clip: beat1.mp4)
"Episode Eight ended its blending beat with a warning: blend in the stored, encoded values, and translucent overlaps come out too dark, with a visible fringe where they meet. That episode was talking about the framebuffer — a G P U blending one texture into the surface behind it. This episode returns to the same bug in its other home: compositing, where layers are stacked by hand and the blending is weighted by alpha. The setup is identical at heart. The values in an ordinary image are not light. They are gamma-encoded — compressed by a power curve so that a small number of bits is spent where the eye is most sensitive, the bargain this series struck back in the S D R episodes. Arithmetic on encoded values is arithmetic on the compression, not on the light. Compositing is nothing but arithmetic: coverage-weighted averages, pixel after pixel, layer after layer. Run the averaging on the encoded numbers and every translucent edge, every soft shadow, every overlap inherits the error. The fringe Episode Eight found at a texture's border is what this error looks like at a layer's edge."

## Beat 2 — Half the Code, a Fifth of the Light (clip: beat2.mp4)
"The size of the error is easy to underestimate, because encoded numbers look so reasonable. Take the middle code: point five, one twenty-eight on an eight-bit dial — the value everyone calls fifty percent gray. As light, it is nothing of the kind. Undo the encoding, with the usual exponent of about two point two, and point five becomes roughly point two two: about a fifth of the light, not a half. A true half of the light encodes to about point seven three — one eighty-six on the dial. Now run the simplest composite there is: black and white, at fifty percent coverage. In linear light the answer is half the light, which re-encodes for display as one eighty-six. Average the encoded codes instead and the answer is one twenty-eight — a blend visibly, measurably too dark, darker than the physics it claims to mix. Nothing in the example is exotic. Every gradient, every anti-aliased edge, every semi-transparent pixel in every composite is this average, computed somewhere. The only question is whether it was computed on the light, or on the codes."

## Beat 3 — Why Alpha Aims the Error (clip: beat3.mp4)
"Opaque blending can sometimes hide this error. Alpha cannot, because alpha aims it. Src-over weights the foreground by its coverage and the background by whatever the foreground leaves open — and when both colors are encoded, the weights are applied to the wrong quantities, by an amount that changes with the coverage. At full coverage the error vanishes. At zero coverage it vanishes. In between — exactly where edges, smoke, glass and soft shadows live — it peaks: the overlap comes out too dark, and its hue shifts, because each channel's error depends on that channel's own values. The fringe is the signature: a dark seam tracing every translucent boundary. Premultiplication is pulled in too — multiply color by alpha in gamma space and the stored color is wrong before blending even starts, which is why the correct order is fixed: premultiply in linear space, then encode. Yet gamma-space compositing is everywhere, because for decades it was the affordable option. Decoding every pixel of every layer costs real work, eight-bit pipelines were built around the stored values, and the error is polite — it darkens and fringes rather than breaking the picture outright. Much shipped software blends in gamma space to this day, and its soft shadows carry the seam."

## Beat 4 — The Linear Pipeline (clip: beat4.mp4)
"The correct pipeline is by now familiar, because it is the one the H D R episodes built for other reasons. Decode everything to linear light on the way in. Composite there — over, in, atop, xor, plus, the Porter-Duff family and every blend mode — in values proportional to light, where coverage weighting and premultiplication are the operations physics would perform. Keep the working buffers in float, where nothing clips and nothing is rounded mid-flight. Encode exactly once, at the end, for the display. One channel stays out of the encoding entirely: alpha itself. Alpha is not a brightness. It is a fraction of coverage — a geometric quantity — and it is carried linearly in both worlds, because encoding it would corrupt the weights the pipeline exists to protect. This is why the modern rendering world, which lives in scene-linear float from the first light to the final tone map, gets compositing right almost by accident — and why the eight-bit editor, compositing in gamma space, has to be taught. Six episodes ago, alpha was a spare channel in a file. It turns out to be where color, coverage and light all meet. What runs this pipeline for a living — the color-managed tools of the trade — is the next story this series tells."

---

Draft facts, for the record: no dedicated Wikipedia article
(Dec 20, 2026 mapping, gap 5). Base text — "Alpha
compositing", § "Gamma correction": "The R G B values of
typical digital images do not directly correspond to the
physical light intensities, but are rather compressed by a
gamma correction function… computer programs that deal with
such images must decode the R G B values into a linear
space (by undoing the gamma-compression), blend the linear
light intensities, and re-apply the gamma compression to
the result"; "When combined with premultiplied alpha,
pre-multiplication is done in linear space, prior to gamma
compression"; "the alpha channel may or may not undergo
gamma-correction, even when the color channels do" (see
flag 2 below). Sources, and what each anchors:

- Wikipedia, "Gamma correction" — the power-law encoding
  behind beat 1's "compressed by a power curve" and the
  decode–blend–encode order; also the series' own
  Episodes 7 and 8, which teach the transfer function and
  the framebuffer case and are this episode's stated
  foundation.
- Novak, John (Sep 21, 2016). "What Every Coder Should
  Know About Gamma", the author's blog (verified Dec 20,
  2026: title, author and date confirmed; the essay's
  premise — most graphics software still mishandles gamma —
  supports beat 3's "much shipped software" sentence).
  Beat 2's numbers are the essay's worked example and
  check arithmetically against the power law: 0.5 raised
  to 2.2 is 0.218, "approximately 22%" of the light; a
  true fifty percent of the light sits at code 186 of
  255 (0.5^(1/2.2) = 0.730). The essay's own framing of
  the blending error — alpha compositing in s R G B space
  produces hue and brightness shifts — is beat 3's hue
  sentence.
- The series' own scripts — beat 1's recalled warning is
  Episode 8, beat 3, as recorded in the Dec 20, 2026
  mapping ("Blend in encoded space instead, and
  translucent overlaps come out too dark, with a visible
  fringe where they meet"); the narration recalls it in
  substance without putting quotation marks around a
  paraphrase. Episode 61's filtering fringe is the second
  cause beat 3 separates from this one, as promised there.
  Episode 13's hook ("light it, blend it, composite it —
  and you owe one more step") is the debt beat 4's
  pipeline pays.

Disagreements and loose ends, flagged rather than resolved:
(1) **Exponent shorthand.** Beat 2 says "the usual exponent
of about two point two". The display encoding the series
uses is s R G B, whose true transfer function is a
piecewise curve, not a pure 2.2 power — a distinction
Episodes 7 and 8 already own. The 2.2 figure is the
standard approximation (and Novak's), the worked numbers
are computed with it, and at these magnitudes the s R G B
values agree to within a code or two; the narration's
"about" and "roughly" carry the approximation openly.
(2) **Alpha and gamma: the source hedges, the narration
commits.** "Alpha compositing" says the alpha channel "may
or may not undergo gamma-correction". Beat 4 states the
linear-pipeline convention — alpha is coverage, carried
linearly — because that is the practice the episode is
teaching (and the premise of Episodes 58–61's math: the
coverage weights in the gamma-corrected over formula are
the linear alphas). The hedge is recorded here so
production knows the source leaves both doors open; the
draft's position is that a coverage fraction has no
brightness to encode. (3) **"Much shipped software"** is
Novak's documented premise (2016) plus the mapping's note
that editors and U I toolkits still blend in encoded space;
it is deliberately unquantified — no product is named and
no fraction is claimed. (4) No claim was withheld as
untraceable in this episode.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 39 to Episode 52; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 52 to Episode 54; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 54 to Episode 63; in-text references updated by topic. No teaching content, facts or hedges changed.
