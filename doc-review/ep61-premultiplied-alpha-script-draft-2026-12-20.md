# Episode 61 — What is Premultiplied Alpha? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the fourth episode of the Alpha Compositing section
(Episodes 58–63), commissioned the same day.

Placement: Episode 61, fourth in the Alpha Compositing
section. It pays off the fork Episode 58 named and the
simplification Episode 60 promised ("the arithmetic only
stays this simple because of how the color is stored"), and
its closing beat — the pixel that emits without occluding —
hands directly to Episode 62's additive blending.

Continuity: builds on Episode 60 (premultiplication is
src-over with the multiply done early), Episode 21 (the
half-float buffers that get filtered natively — the float
argument of beat 3), and Episode 8 (sampling and filtering
in linear; beat 2 names Ep8's fringe as the *other* fringe,
keeping the two causes separate ahead of Episode 63). Per
the Dec 20, 2026 mapping, the OpenEXR episode does NOT
state the format's premultiplied convention on air, so beat
3 introduces it as a fact about the format — traced to the
format's own Technical Introduction — and never as a recall
of an earlier episode; in the final order that episode
sits after this section in any case. Likewise the
swapchain's composite-alpha modes are a series gap (the
mapping verified Episode 20 contains no composite-alpha
content), so they are not cited. The HDR fact the section
was asked to carry — premultiplication is close to
mandatory in float, because alpha-zero pixels holding huge
R G B values leak under filtering — is beat 3's second
half.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice
("R G B", "P N G", "Open E X R"). Decimals are written as
the narrator says them ("point three five"). Numbers in
prose are written as words ("nineteen eighty-four" is not
needed here; the paper is cited by name). Narration as
drafted: 793 words, ≈5:20 at the series' measured pace.
Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Alpha compositing", § "Straight versus
premultiplied" (fetched Dec 20, 2026) — there is no
standalone article — with Porter & Duff 1984
(doi:10.1145/800031.808606) as governing primary, and the
OpenEXR Technical Introduction (openexr.com) for the
format's convention, both per the Dec 20, 2026 Wikipedia
mapping.

## Beat 1 — The Multiply Done Early (clip: beat1.mp4)
"Every over operation spends a multiplication. Before the front pixel's color can be blended, it is weighted by its alpha — a half-covered green contributes half its green. Porter and Duff's paper asked why that multiply should be repeated at every step of every composite, when it could be done once, in advance. That is premultiplied alpha. In straight alpha — the representation assumed so far — the color channels hold the surface's color at full strength, alpha kept separate beside it. Take a pixel that is seventy percent green at fifty percent coverage. Straight alpha stores exactly that: green point seven, alpha point five. Premultiplied alpha stores the product: green point three five, alpha point five — the color already scaled by its coverage. The stored R G B is no longer the surface's color. It is the amount of light this pixel actually contributes — its emission — and alpha is what it blocks: its occlusion. The reward shows in the over formula, which collapses: front over back becomes the front's stored color, plus the back's stored color times one minus the front's alpha. The whole Porter-Duff family takes its simple form only in this representation. Premultiplication is not an optimization layered on top of the algebra; it is the form the algebra was written in."

## Beat 2 — Filtering Is Where It Pays (clip: beat2.mp4)
"The deeper payoff appears the moment an image is resized, blurred or filtered. Filtering averages neighboring pixels together — and the neighbors include the transparent ones. In straight alpha, a fully transparent pixel still carries a full-strength color — the red around a sprite's edge, the black in an empty corner. That color is supposed to be invisible — alpha zero means it contributes nothing — but the average does not know that. Shrink the image and the invisible colors bleed into the visible ones: the sprite grows a halo in a color that was never on screen. Semi-transparent pixels are mis-weighted too: the average treats their color as if it were fully there, so faint pixels shout above their coverage. Premultiplied alpha makes the average honest. A transparent pixel's stored color is already zero — scaled away by its own alpha — so it contributes exactly nothing to any average. This is the second fringe story of the series. Episode Eight blamed fringes on blending in encoded space; fringes also grow wherever straight-alpha images get filtered. Same symptom, different cause — the last episode of this section separates them."

## Beat 3 — Light That Occludes Nothing (clip: beat3.mp4)
"Premultiplied storage can say something straight alpha cannot say at all. Consider a pixel holding real color with an alpha of zero. In straight alpha that pixel is close to a contradiction — fully transparent, yet colored — and tools routinely discard its color as garbage. In premultiplied terms it is perfectly precise: something that emits light but blocks nothing. A candle flame. A lens flare. A glow. Open E X R is built on exactly this reading: by the format's own convention, every color channel is stored premultiplied by alpha, so foreground plus one-minus-alpha times background is a correct over — and a pixel with color but zero alpha is legal there: a flame, stored in a file. In film work, premultiplied is simply the norm. And in the float buffers of the H D R episodes, it stops being a preference. Half-float pixels can hold values in the thousands — a light source, a specular highlight — and an alpha of zero sitting on values like that is a loaded leak: filter the image, and the invisible thousands average straight into their visible neighbors. In float, premultiplied is close to mandatory."

## Beat 4 — The Price, and the Label That Matters (clip: beat4.mp4)
"Premultiplication is not free. Squeezing color through a small alpha costs precision: at low alpha the stored color is a small number kept in few steps, and if the image is later brightened, or its alpha stripped away, the coarseness shows. Getting the straight color back means dividing by alpha — and at alpha zero the division fails; the transparent pixel's original color is gone, spent. None of this matters while the data stays in float. All of it matters in eight-bit files, which is why the formats split: P N G stores straight alpha, Open E X R stores premultiplied, and neither file announces which in so many words. Confuse the two and the same picture composites twice-multiplied and too dark, or never-multiplied and washed out. Knowing which representation a file uses is not a detail — it is the difference between the right picture and a wrong one. And the strangest premultiplied pixel — color with no occlusion at all — turns out to be a door. It is exactly how additive effects, glows and flames, are stored inside the same image as ordinary blending. That is the next episode."

---

Draft facts, for the record: Wikipedia base — "Alpha
compositing", § "Straight versus premultiplied" (with
straight alpha, the R G B components represent the color of
the object or pixel, disregarding its opacity; with
premultiplied alpha, the R G B components represent the
emission of the object or pixel, and the alpha represents
the occlusion; the over operator then becomes Co = Ca +
Cb(1−αa)). The worked example is the article's own: a
straight pixel of (0, 0.7, 0, 0.5) — seventy percent green
at fifty percent opacity — premultiplies to (0, 0.35, 0,
0.5), where 0.35 indicates seventy percent green emission
at fifty percent occlusion. Primary sources, and what each
anchors:

- Porter & Duff 1984, doi:10.1145/800031.808606 — beat
  1's premise (premultiplied alpha introduced by that
  paper, per the article's History section: "A 1984 paper
  by Thomas Porter and Tom Duff introduced premultiplied
  alpha using a geometrical approach") and beat 1's close:
  "The Porter–Duff operations have a simple form only in
  premultiplied alpha."
- Wikipedia, "Alpha compositing", § Comparison — beat 2
  nearly sentence for sentence: "The most significant
  advantage of premultiplied alpha is that it allows for
  correct blending, interpolation, and filtering. Ordinary
  interpolation without premultiplied alpha leads to R G B
  information leaking out of fully transparent (A=0)
  regions… this can result in borders of colors that were
  not visible in the original image. Errors also occur in
  areas of semitransparency because the R G B components
  are not correctly weighted." Also beat 4's precision
  cost: premultiplication "can reduce the available
  relative precision in the R G B values when using
  integer or fixed-point representation… noticeable loss
  of quality if the color information is later brightened
  or if the alpha channel is removed", and the article's
  warning that "knowing whether a file uses straight or
  premultiplied alpha is essential to correctly process or
  composite it."
- OpenEXR Technical Introduction (openexr.com, fetched
  Dec 20, 2026 via search) — beat 3's format convention,
  in the document's own words: "By convention, all color
  channels are premultiplied by alpha, so that foreground
  + (1−alpha) × background performs a correct 'over'
  operation"; "'Premultiplied' does not mean that pixels
  with zero alpha and non-zero color channels are
  illegal. Such a pixel represents an object that emits
  light even though it is completely transparent, for
  example, a candle flame"; "In the visual effects
  industry premultiplied color channels are the norm";
  and, for beat 4, the un-premultiplying hazard: an
  application with un-premultiplied channels "must undo
  the premultiplication by dividing the color channels by
  alpha. This division fails when alpha is zero."
- The formats split in beat 4 is the article's formats
  table: PNG listed as type "straight", OpenEXR at
  32-bit; TIFF is listed as "both", which is why the
  narration names only the two clean cases.

Disagreements and loose ends, flagged rather than resolved:
(1) **The HDR float argument is the section's commissioned
synthesis, not a quotation.** No fetched source states
"premultiplied is mandatory in float" in so many words; it
is the direct composition of two sourced facts — half-float
pixels hold values far past one (Episode 21, audited), and
straight-alpha filtering leaks invisible R G B into
averages (Wikipedia, § Comparison) — so the narration
phrases it as "close to mandatory" and this note records
the join. (2) **The article argues with itself about the
precision cost**, noting the low-precision argument is
"problematic" because the same quantization limits exist
without alpha and because low-alpha color influences the
composite correspondingly less. Beat 4 keeps the cost (it
is real for brightening and alpha-stripping, the two cases
the article itself names) and omits the rebuttal for
length; production should know the source hedges here.
(3) **Mipmapping is not named in the narration** although
the article's cited NVIDIA source makes the mipmap case
explicitly; "resized, blurred or filtered" covers it, and
mipmapping has its own episode later in the series
(Episode 96) which this draft must not front-run.
(4) **B C six H's missing alpha** (the produced episode's
spoken deferral) is not re-used here; it belongs to
Episode 58's storage roll-call. No other claim was
withheld as untraceable.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 37 to Episode 50; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 50 to Episode 52; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 52 to Episode 61; in-text references updated by topic. No teaching content, facts or hedges changed.
