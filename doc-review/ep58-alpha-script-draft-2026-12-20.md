# Episode 58 — What is Alpha? — SCRIPT DRAFT (Dec 20, 2026)

DRAFT for the owner's approval. Not yet produced: no episode
folder, no narration recorded, no clips built. Written Dec 20,
2026 as the opener of the Alpha Compositing section (Episodes
58–63), commissioned the same day. The section teaches what
alpha *does*; this episode defines the number the other five
operate on.

Placement: Episode 58, opening the Alpha Compositing section.
It follows Episode 57 (White Balance, the last of the Cameras section) by position only — the section opens a new
topic. Inside the section it hands off in order:
the stacking question goes to Episode 59 (Painter's
Algorithm), the algebra to Episode 60 (Porter-Duff), and the
storage fork it names in beat 4 to Episode 61 (Premultiplied
Alpha).

Continuity: the series has met alpha only as storage — a
channel in P N G files, modes spent on it in texture formats,
a brightness multiplier hidden in it by R G B M — and this
episode says so in beat 1, by topic and never by episode
number, because in the final order those episodes sit after
this section. It builds on Episode 2 (a color is channels of
numbers; Episode 2's script never mentions alpha, and this
episode fills exactly that hole). It introduces the
straight-versus-premultiplied fork in beat 4 without teaching
it — the full treatment is Episode 61's, and nothing here
depends on it yet. It does not teach any compositing
operator; over is named only as the thing later episodes
formalise.

Spoken-text rules applied: plain speakable narration, series
tone. Letter acronyms are spaced for the TTS voice ("R G B",
"P N G", "H D R"). Numbers are written the way the narrator
says them ("nineteen eighty-four"). Narration as drafted:
785 words, ≈5:17 at the series' measured pace. Beat headers
below are planning aids for this draft only — they never
reach the screen.

Factual base (per the owner's standing direction): the
Wikipedia article "Alpha compositing" (fetched Dec 20, 2026)
as the base — the alpha channel's definition and range, the
matte/coverage framing, the formats table, and the history
(Smith and Catmull at NYIT in the late 1970s; Wallace 1981;
Porter and Duff 1984; Smith's own account of the name) — with
Porter & Duff 1984 (doi:10.1145/800031.808606) as the
governing primary behind it. The storage appearances recalled
in beat 1 are the series' own produced and drafted scripts,
per the Dec 20, 2026 alpha-compositing mapping.

## Beat 1 — The Fourth Channel (clip: beat1.mp4)
"This series has stored alpha for a long time without ever saying what it does. It sits in P N G files as a full channel of its own. Texture formats spend whole modes on it. One H D R trick hid a brightness multiplier inside it, in the channel nobody was using. In every case alpha was treated as storage — a place to put a number. Here is what the number means. A pixel's color says what light it carries: so much red, so much green, so much blue. Alpha is a fourth number, stored beside the color, and it answers a different question: how much of this pixel is actually there? Alpha runs from zero to one. Zero means the pixel is fully transparent — nothing of it reaches the final picture. One means fully opaque — it covers what is behind it completely. And everything between is partial: half there, a quarter there. R G B says what a pixel is. Alpha says whether, and how much, it shows up at all. In an eight-bit file that scale has two hundred and fifty-six steps, and the four channels travel together so routinely that the bundle has a name of its own: R G B A, the A riding along behind the color."

## Beat 2 — Coverage: How Much of the Pixel Is Covered (clip: beat2.mp4)
"The cleanest way to think about alpha is coverage. Imagine a shape drawn across the pixel grid — a circle, a letter, the edge of a leaf. Some pixels fall entirely inside the shape. Some fall entirely outside. And the pixels along the edge are cut by it: the shape covers part of the pixel and misses the rest. Alpha records that fraction. A pixel the shape covers completely gets an alpha of one. A pixel it misses gets zero. A pixel it covers halfway gets a half — and when the layers are combined, that pixel contributes exactly half of its color and lets half of the background through. This is why the edges of things can be smooth instead of stair-stepped: the staircase is still there, but every step is blended in exact proportion to the area it covers. It is also why alpha is more than a transparency dial. Glass, smoke and shadow are not shapes with hard edges, but they still cover a pixel partially — they let some of what is behind them through and add some of themselves. Film compositors kept this record before computers did: every element shot for a composite carried a matte, a separate strip saying exactly where the element was and was not. Alpha is that matte, kept for every pixel. One number, the covered fraction, describes all of it."

## Beat 3 — A Name from an Interpolation (clip: beat3.mp4)
"The idea is older than the home computer. The alpha channel was introduced in the late nineteen seventies, at the New York Institute of Technology's Computer Graphics Lab, by Alvy Ray Smith and Ed Catmull — two names that recur through the whole history of computer graphics. Smith later explained the name. The classic formula for interpolating between two values uses the Greek letter alpha to control the amount of the mix: alpha times A, plus one minus alpha times B. Compositing one image over another is exactly that interpolation, pixel by pixel — so the value controlling it, stored per pixel, took the letter's name. In nineteen eighty-one, Bruce Wallace derived the same combining rule from a physical model of reflecting and transmitting surfaces. And in nineteen eighty-four, Thomas Porter and Tom Duff gave the idea its full algebra — the subject of Episode Fifty-One. But everything in that algebra stands on this one number: a stored, per-pixel answer to the question of how much is there."

## Beat 4 — One Number, Two Ways to Store It (clip: beat4.mp4)
"Alpha sounds simple, and the trouble starts with a choice the number forces on you. When a pixel is half covered and its color is green, what exactly do the color channels hold? One answer: the color itself, at full strength, with alpha kept separate — the green the surface would have if you saw all of it. That is called straight alpha, and it is how P N G stores it. The other answer: the color already scaled by the coverage — half-strength green, because only half of it will ever be seen. That is premultiplied alpha, and whole industries store it that way instead. The two look identical on a shelf and behave differently in the math, and confusing them corrupts pictures — Episode Fifty-Two is devoted to the difference. First, though, the oldest question alpha raises. If every pixel knows how much of it is there, in what order do you stack the layers? Painters answered that centuries before computers — and the next episode borrows their method."

---

Draft facts, for the record: Wikipedia base — "Alpha
compositing" (alpha compositing or alpha blending is the
process of combining one image with a background to create
the appearance of partial or full transparency; each pixel
has an additional numeric value in its alpha channel, ranging
from 0 to 1, where 0 is fully transparent and 1 is fully
opaque; to combine elements correctly it is necessary to
keep an associated matte for each element, and the matte
contains the coverage information — the shape of the geometry
being drawn — making it possible to distinguish where
something was drawn from where the image is empty). Beat 2's
coverage reading is that matte definition carried into
per-pixel terms; the half-covered edge pixel is the standard
consequence of coverage sampling and is stated as such, not
quoted. Primary sources, and what each anchors:

- Porter, Thomas; Duff, Tom (July 1984). "Compositing
  digital images", SIGGRAPH '84, doi:10.1145/800031.808606 —
  the geometrical (coverage-based) approach to compositing
  behind beats 2 and 3, and the algebra beat 3 hands off to
  Episode 60.
- Wallace, Bruce A. (1981). "Merging and transformation of
  raster images for cartoon animation", SIGGRAPH '81,
  doi:10.1145/800224.806813 — beat 3's physical
  reflectance/transmittance derivation of the same over
  operator, as the Wikipedia article records it.
- Smith, Alvy Ray (1995). "Alpha and the History of Digital
  Compositing" — beat 3's name origin, in Smith's own words
  as quoted by Wikipedia: "We called it that because of the
  classic linear interpolation formula αA+(1−α)B that uses
  the Greek letter α (alpha) to control the amount of
  interpolation between, in this case, two images A and B."
  The narration paraphrases the formula in words rather
  than quoting.
- The series' own scripts, via the Dec 20, 2026
  alpha-compositing mapping — beat 1's storage roll-call:
  the P N G draft's "a full alpha channel: an opacity value
  for every pixel, beside the color"; the BC7 draft's
  alpha beat; R G B M's "the one channel you were not
  using: alpha"; B C six H's spoken deferral ("B C six H
  is color only. Alpha belongs to B C seven…"). Beat 4's
  claim that P N G stores straight alpha is the Wikipedia
  formats table (PNG: type "straight"); the premultiplied
  side is stated generically ("whole industries") here and
  anchored to a named format in Episode 61.

Disagreements and loose ends, flagged rather than resolved:
(1) **"Transparency" versus "coverage."** Reference material
slides between the two readings of alpha (an opacity dial
versus an area fraction). The draft teaches coverage as the
primary reading — it is Porter and Duff's geometrical
framing and the one the rest of the section's math needs —
and folds partial transparency (glass, smoke, shadow) into
it in beat 2's close, which is the standard reconciliation,
not a quotation. (2) **Beat 1's storage roll-call is
deliberately positional-free.** In the final episode order
the P N G, BC7 and R G B M episodes sit after this section,
so the narration names the storage tricks by topic only and
never claims them as already-aired lessons; production
should keep it that way. (3) No claim was withheld as
untraceable in this episode. The one candidate — that Smith
and Catmull went on to found Pixar — is widely documented
but is not in the fetched sources, so the narration says
only that their names recur through the field's history.

Positional correction (Dec 20, 2026, applying the cross-section
consistency pass): the placement note no longer says this
episode "follows Episode 28 (Screens) by position only" — its
actual predecessor in the final order is Episode 48 (White
Balance, the last of Photography and Cameras). Nothing else
was changed.

Renumbering (Dec 20, 2026, final 101-episode map): this episode moved from Episode 34 to Episode 47; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, 108-episode map): this episode moved from Episode 47 to Episode 49; in-text references updated by topic. No teaching content, facts or hedges changed.

Renumbering (Dec 21, 2026, FINAL 108-episode map): this episode moved from Episode 49 to Episode 58; in-text references updated by topic. No teaching content, facts or hedges changed.
