# Episode 99 — What is Aliasing? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Commissioned
Dec 20, 2026 with the rest of the Anti-Aliasing section
(Episodes 99–103).

Placement: Episode 99, opening the Anti-Aliasing section, which
sits near the end of the series — after Measurement (89–93) and
Filtering (94–98), before Convolution (104–108). François scoped
this episode inside the Filtering topics, then ruled it belongs
here instead: the phenomenon episode opens the section of its
cures. The four episodes after this one are the cures, in
escalating cleverness — supersampling, M S A A, F X A A, T A A —
and this episode's whole job is to make the disease precise
enough that each cure's bargain can be judged.

Continuity: the episode polices the section boundary from its
side. The filtering episodes fought the same sampling law inside
textures, at the moment a texture is read; this section fights
it at the moment the image itself is drawn. Beat 4 says exactly
that, and refers to the filtering episodes generically — they
are being drafted in parallel, and this draft makes no claim
about their text. Nothing here teaches a cure beyond the closing
glance at the next episode's strategy ("take more samples").
No content past Episode 103 is promised.

Spoken-text rules applied: plain speakable narration, series
tone. Numbers are written the way the narrator says them
("twenty-four times a second"). No letter acronyms need spelling
in this episode; Nyquist is a name and is spoken as written.
Narration as drafted: 798 words, ≈5:22 at the series' measured
pace. Beat headers below are planning aids for this draft only —
they never reach the screen.

Factual base (per the owner's standing direction): the Wikipedia
article "Aliasing" (fetched Dec 20, 2026) as the base — spatial
and temporal aliasing, the moiré and wagon-wheel examples, the
identical-samples account of why aliases occur — with the
"Nyquist frequency" article and the Nyquist–Shannon sampling
theorem behind beat 4's two-samples-per-wiggle rule, named in
the Filtering section plan as a section primary. The one place
where the base article's framing is NOT followed is flagged in
the Draft facts.

## Beat 1 — Stairs and Stripes (clip: beat1.mp4)
"A rendered picture is not a window onto the scene. It is a grid of answers, one per pixel, and each answer comes from asking a single question at a single point: what is here? A diagonal edge crossing that grid cannot say, I pass through the corner of this square. It can only be in or out, pixel by pixel — so the edge comes out as a staircase. Those stairs are the famous jaggies. Fine detail fails in the opposite direction. Render a brick wall or a striped shirt from far away, and the pattern buckles into broad, swirling bands that were never in the scene: a moiré pattern. Stairs and stripes look like opposite problems. They are the same problem. Both appear when the detail in the scene is finer than the grid of samples sent to capture it — and both have the same name. This is aliasing. Notice what the grid never does: it never looks between its points. Everything between two neighboring samples is never asked about — so the picture lies simply: stairs where there was a slope, stripes where there was a weave."

## Beat 2 — The Wheel That Turns Backward (clip: beat2.mp4)
"Aliasing is not only about space. Sample anything in time, too coarsely, and it lies the same way. A film camera takes its samples twenty-four times a second, and a spoked wheel spinning fast enough breaks the bargain: between one frame and the next, each spoke lands almost where the following spoke was, and the wheel appears to slow, to stop — even to turn backward. That is the wagon-wheel effect, and it is aliasing wearing a clock. You have seen its cousins in phone footage: helicopter blades bending like rubber, propellers frozen mid-spin when they should be screaming. The camera's frame rate is the sampling rate, the spin is the signal, and the bargain breaks exactly as it does for the wheel. A still image set in motion shows the same lie. Edges that sit still behave; nudge the camera, and the staircase starts to crawl, textures shimmer, thin lines blink in and out of existence. Nothing in the scene is changing that fast. The samples are simply being retaken, frame after frame, and each new grid of answers disagrees slightly with the last. Motion does not create a new artifact. It animates the old one."

## Beat 3 — The Impostor (clip: beat3.mp4)
"Here is why it happens. A set of samples does not belong to one signal. Take a fine, fast wiggle and sample it sparsely: the dots you collect can be joined up into the true wiggle — or into a slower, smoother wave that passes through the very same dots. Two different signals, identical samples. When the picture is rebuilt, it is rebuilt from the dots, and the dots cannot tell you which signal sent them. So the rebuild picks a candidate — and past a certain fineness, it picks the impostor: the slow wave instead of the fast one. The false pattern is called an alias, in the old sense of the word: an assumed name, a false identity. Push the true wiggle finer and finer, and the impostor does something telling: it gets slower. Added fineness, past the point your samples can describe, reads back as added slowness — the spectrum folds over on itself. The fast detail has not vanished. It has come back wearing the slow detail's face. That is why a moiré's stripes are so convincing, and so wrong: they are a real reconstruction, of a signal that was never there."

## Beat 4 — The Two-Sample Law (clip: beat4.mp4)
"There is a hard line, and it has a name: Nyquist. To capture a wiggle honestly, you need at least two samples per wiggle — one near the crest, one near the trough. Sample slower than twice the finest detail present, and the impostors move in; sample faster, and the reconstruction can be the true signal. Half your sampling rate is the highest detail you may keep: the Nyquist frequency. Audio learned this first. Music is sampled a little over twice as fast as the highest pitch we can hear, with a filter shaving off everything above the line before sampling. Pictures get no such mercy. A hard edge is not a tidy wiggle; it carries detail at every scale, finer without limit, so no pixel grid ever samples it fast enough. Some aliasing always survives. In principle there are only two defenses: sample faster, or remove the too-fine detail before you sample — and every cure in this section is one of those two moves, or a fake of them. The filtering episodes fought this same law inside textures, at the moment a texture is read. This section fights it at the moment the image itself is drawn — and it starts, next episode, with the bluntest cure of all: take more samples."

---

Draft facts, for the record: Wikipedia base — "Aliasing"
(in digital signal processing, a reconstructed signal from
samples contains components not present in the original, caused
by components above the Nyquist frequency, f_s/2; spatial
aliasing in images, e.g. the moiré pattern in a poorly pixelized
brick wall; temporal aliasing in video and cinematography from
the limited frame rate, causing the wagon-wheel effect, a
reversal of direction describable as a negative frequency; the
term's origin in radio engineering, first written use in signal
processing in a 1949 Bell Laboratories memorandum by Tukey and
Hamming). Supporting sources, and what each anchors:

- "Nyquist frequency" (Wikipedia) and the Nyquist–Shannon
  sampling theorem: the Nyquist frequency is half the sampling
  rate of a discrete system; the Nyquist criterion — sampling
  above twice the highest frequency present — is the necessary
  and sufficient condition for the lowest alias to be the true
  signal. Beat 4's "at least two samples per wiggle" and "half
  your sampling rate" are this criterion in plain words; the
  narration deliberately keeps the rule at the level of the
  criterion and does not litigate the boundary case (a component
  exactly AT the Nyquist frequency), which the articles treat
  with strict inequalities. The same f_s/2 point is the article's
  "folding frequency," the axis the spectrum folds around —
  beat 3's "the spectrum folds over on itself."
- "Aliasing", § Description and § Temporal aliasing in the
  article's lead: the audio example (music sampled at 32,000 Hz
  aliases everything at or above 16,000 Hz; an anti-aliasing
  filter removes components above Nyquist before sampling) —
  beat 4's audio sentence generalises it to the familiar
  just-over-twice-the-highest-audible-pitch practice rather than
  quoting the article's numbers, and the narration's "filter
  shaving off everything above the line" is the article's
  anti-aliasing filter.
- "Aliasing", § Bandlimited functions: real signals have no
  upper bound on frequency content, so some aliasing always
  occurs when continuous functions are sampled — beat 4's "a
  hard edge carries detail at every scale, finer without limit"
  is this point applied to image edges, the standard reason a
  rendered image can never be made perfectly alias-free at any
  finite pixel rate.

Disagreements and loose ends, flagged rather than resolved:
(1) **The base article's one loose sentence is not followed.**
The "Aliasing" lead states that "temporal anti-aliasing is a
special case of MSAA where pixel samples are collected over
multiple frames." The "Temporal anti-aliasing" article and the
survey it rests on (Yang, Liu & Salvi 2020) define the modern
technique as temporally-amortized SUPERsampling, a reuse of
supersampling across frames, not a form of MSAA. This episode
says nothing that depends on the point; Episode 103's draft
follows the TAA article's definition, and the discrepancy is
recorded there as well. (2) **Crawling and shimmer** are
described in beat 2 as spatial aliasing re-sampled frame to
frame, which is the standard account (the samples change as the
scene moves relative to the grid); the Wikipedia article treats
crawling under temporal aliasing's umbrella in video. The
narration's framing — "motion animates the old one" — is a
plain-words bridge between the two, not a third claim.
(3) **"Twenty-four times a second"** is the standard sound-film
frame rate and is used as the generic camera rate for the
wagon-wheel example, as in the article; no claim is made about
any specific camera. (4) Withheld: the radio-engineering origin
of the term and the Tukey–Hamming 1949 memorandum (in the
article's history section) — real, but this episode spends its
history budget on the phenomenon, and the etymology beat is
carried instead by the "assumed name" gloss, which is the
word's ordinary meaning. (5) Also withheld: prealiasing vs
postaliasing (sampling vs reconstruction aliasing) — a genuine
distinction in the article that this episode does not need;
the Filtering section's reconstruction material covers the
neighbouring ground from its side.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 75 to Episode 88; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 88 to Episode 90; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 90 to Episode 99; in-text references updated by topic. No teaching content, facts or hedges changed.
