# Ep22 "What is Alpha?" — Restructure Proposal (Dec 23, 2026)

**Status: PROPOSAL ONLY.** No production file has been touched. The owner
approves wording before any re-recording.

Owner decisions behind this proposal (Dec 23, 2026):
1. The episode should **start with alpha blending — the phenomenon** — not
   with alpha as a stored channel / definition.
2. The coverage beat (current Beat 2, "Coverage: How Much of the Pixel Is
   Covered") is **removed** from this episode.

Current state: script is 785 words, plain content 325.2 s, Mac final
341.93 s. The Dec 23, 2026 length standard for new work is ~3–4 minutes,
roughly 450–530 words. The restructured script proposed below is
**529 words** → ≈219 s plain (at this episode's measured narration pace,
785 words = 325.2 s), ≈236 s with intro/outro cards — inside the band.

---

## 1. New beat structure

Four beats, as the pipeline expects. Titles in series Title Case style.

- **Beat 1 — Blending: Two Pictures in One Pixel** (NEW). Opens on the
  phenomenon: two pictures sharing one pixel — glass over a landscape, a
  window over a desktop — the pixel as a mix, and alpha as the number
  that sets the proportions. The 0-to-1 range is introduced in blending
  terms (nothing of the front / front replaces the back / partial mixes),
  closing on the surviving definition pair: "R G B says what a pixel is.
  Alpha says whether, and how much, it shows up at all."
- **Beat 2 — More Than a Transparency Dial** (NEW position for surviving
  material). Two jobs. (a) The **opacity generalization** — the tail of
  the removed coverage beat: glass, smoke and shadow are not shapes with
  hard edges, yet one number still drives how much of them shows and how
  much of the background survives. This is where it lands: promoted from
  the coverage beat's tail to the second beat's opening, reworded so it
  no longer leans on the geometric framing ("cover a pixel partially"
  becomes "let part of what is behind through"). (b) The **storage
  material**, compressed from the old Beat 1: alpha as the fourth number
  stored beside the color, the 256 steps, the R G B A bundle. Storage is
  still taught — it just no longer opens the episode.
- **Beat 3 — A Name from an Interpolation** (title survives). The old
  Beat 3, now the deepening of Beat 1 instead of a detour: blending *is*
  the classic interpolation, which is where the name comes from. The
  **film-matte passage** from the removed Beat 2 moves here as the
  opening — it is history, and it bridges from "compositors kept this
  record" to NYIT. The Wallace 1981 sentence is cut for length (see §3;
  first restore candidate if the owner wants words back).
- **Beat 4 — One Number, Two Ways to Store It** (title survives). The old
  Beat 4 with two coverage phrasings reworded ("half covered" → "only
  half there"; "scaled by the coverage" → "scaled by its alpha"). Its
  closing stack-order question survives **verbatim** — see §4: Ep23's
  script explicitly answers "the question the last episode set up," so
  that handoff is load-bearing and is NOT cut.

### Where the coverage idea now lives in the series

Removing the beat does not orphan the concept, for two reasons.

**(a) Ep24 Porter-Duff introduces the geometry itself.** Its script never
cites Ep22 for coverage; Beat 1 builds the four regions from scratch:

> "Take two pixels, each with a color and an alpha — each covering part
> of its square. Lay them on top of each other. What are all the
> sensible ways to combine them? Their approach was geometric. Where
> the two pixels overlap on the page, there are only four regions to
> think about: the part covered only by the front pixel, the part
> covered only by the back pixel, the part covered by both, and the
> part covered by neither. Every compositing operation is a decision
> about those regions — which ones survive into the result, and whose
> color fills the ones that do."

Beat 2 then uses the term directly: "Its coverage arithmetic can be
said in one breath: the result's alpha is the front pixel's coverage,
plus the back pixel's coverage scaled by the fraction the front leaves
uncovered." The restructured Ep22 still supplies the plain-language
substrate Ep24 formalizes two episodes later — "how much of this pixel
is actually there," "half there, a quarter there." **No Ep24 change is
required.**

**(b) The owner's Dec 23, 2026 decision adds a dedicated "What is
Alpha-to-Coverage?" episode in Anti-Aliasing, after MSAA** — the
geometric reading of alpha (alpha spent as sample coverage) gets its
own full treatment there, which is also where the removed beat's
smooth-edges material ("blended in exact proportion to the area it
covers") properly belongs: it is an anti-aliasing claim.

### Fate of the removed Beat 2, sentence by sentence

- Geometric block (shape over the pixel grid; inside/outside/edge-cut
  pixels; "Alpha records that fraction"; the halfway pixel; the
  smooth-staircase passage; "One number, the covered fraction, describes
  all of it"): **cut from this episode.** Its concept is re-founded by
  Ep24's own geometric setup and treated fully in the Alpha-to-Coverage
  episode.
- Opacity generalization ("Glass, smoke and shadow are not shapes with
  hard edges…"): **moves to new Beat 2**, reworded (see §2). Reasoning:
  in a blending-first episode this passage is not a tail — it is the
  proof that alpha is a general mixing quantity and not only a shape
  device, and Beat 2 is where the episode widens from "two pictures
  mixing" to "one number for every kind of partial presence."
- Film-matte passage ("Film compositors kept this record before
  computers did… Alpha is that matte, kept for every pixel."): **moves
  to new Beat 3** as its opening. Reasoning: it is a historical claim,
  and Beat 3 is the history beat; it also gives Beat 3 a concrete
  pre-computer image before the NYIT names.

---

## 2. Proposed narration — exact text

Spoken number forms as in the existing scripts ("P N G", "R G B",
"nineteen eighty-four", "two hundred and fifty-six"). Word counts are
per beat; total **529 words**.

### Beat 1 — Blending: Two Pictures in One Pixel (105 words)

"Two pictures have to share one pixel. Glass hangs over a landscape. A
window floats over the desktop. Neither wins outright — the pixel ends
up a mix of both. What sets the proportions? A number travels with the
front picture: alpha. Alpha runs from zero to one. Zero means the pixel
is fully transparent — nothing of it reaches the final picture. One
means fully opaque — it covers what is behind it completely. And
everything between is partial: half there, a quarter there. R G B says
what a pixel is. Alpha says whether, and how much, it shows up at all."

### Beat 2 — More Than a Transparency Dial (118 words)

"Alpha is more than a transparency dial. Glass, smoke and shadow are
not shapes with hard edges, but they still let part of what is behind
through and add some of themselves. One number drives all of it. A
pixel's color says what light it carries: so much red, so much green,
so much blue. Alpha is a fourth number, stored beside the color, and it
answers a different question: how much of this pixel is actually there?
In an eight-bit file that scale has two hundred and fifty-six steps,
and the four channels travel together so routinely that the bundle has
a name of its own: R G B A, the A riding along behind the color."

### Beat 3 — A Name from an Interpolation (150 words)

"Film compositors kept this record before computers did: every element
shot for a composite carried a matte saying where the element was and
was not. Alpha is that matte, kept for every pixel. The alpha channel
was introduced in the late nineteen seventies, at the New York
Institute of Technology's Computer Graphics Lab, by Alvy Ray Smith and
Ed Catmull. Smith later explained the name: the classic interpolation
formula writes the mix with the Greek letter alpha — alpha times A,
plus one minus alpha times B. Compositing one image over another is
exactly that interpolation, so the value controlling it, stored per
pixel, took the letter's name. In nineteen eighty-four, Thomas Porter
and Tom Duff gave the idea its full algebra — the subject of Episode
Twenty-Four. But everything in that algebra stands on this one number:
a stored, per-pixel answer to the question of how much is there."

### Beat 4 — One Number, Two Ways to Store It (156 words)

"Alpha sounds simple, and the trouble starts with a choice it forces.
When a pixel is only half there and its color is green, what exactly
do the color channels hold? One answer: the color itself, at full
strength, with alpha kept separate — the green the surface would have
if you saw all of it. That is called straight alpha, and it is how
P N G stores it. The other answer: the color already scaled by its
alpha — half-strength green, because only half of it will ever be
seen. That is premultiplied alpha, and whole industries store it that
way instead. The two look identical on a shelf and behave differently
in the math — Episode Twenty-Five is devoted to the difference. If
every pixel knows how much of it is there, in what order do you stack
the layers? Painters answered that centuries before computers — and
the next episode borrows their method."

**Totals:** 105 + 118 + 150 + 156 = **529 words** (current: 785).
Estimated plain duration ≈219 s (3:39); with intro/outro ≈236 s (3:56).
Estimated beat starts with cards: 0:10 / 0:54 / 1:43 / 2:45 (estimates
from word counts at the episode's measured pace; real timings come from
ASR on the new takes).

---

## 3. Diff summary

### Surviving verbatim (sentence-level)

- "Alpha runs from zero to one." / "Zero means the pixel is fully
  transparent — nothing of it reaches the final picture." / "One means
  fully opaque — it covers what is behind it completely." / "And
  everything between is partial: half there, a quarter there." /
  "R G B says what a pixel is." / "Alpha says whether, and how much, it
  shows up at all." (old B1 → new B1, repositioned after the phenomenon
  opening)
- "A pixel's color says what light it carries: so much red, so much
  green, so much blue." / "Alpha is a fourth number, stored beside the
  color, and it answers a different question: how much of this pixel is
  actually there?" / "In an eight-bit file that scale has two hundred
  and fifty-six steps, and the four channels travel together so
  routinely that the bundle has a name of its own: R G B A, the A
  riding along behind the color." (old B1 → new B2)
- "Alpha is that matte, kept for every pixel." (old B2 → new B3)
- "But everything in that algebra stands on this one number: a stored,
  per-pixel answer to the question of how much is there." (old B3 →
  new B3, closing)
- "One answer: the color itself, at full strength, with alpha kept
  separate — the green the surface would have if you saw all of it." /
  "That is called straight alpha, and it is how P N G stores it." /
  "That is premultiplied alpha, and whole industries store it that way
  instead." / "If every pixel knows how much of it is there, in what
  order do you stack the layers?" / "Painters answered that centuries
  before computers — and the next episode borrows their method."
  (old B4 → new B4)

### Moved

- Film-matte passage: old B2 tail → new B3 opening (one edit: "a
  separate strip" dropped).
- Glass/smoke/shadow generalization: old B2 tail → new B2 opening
  (reworded, see below).
- Storage definition + R G B A passage: old B1 → new B2.
- Alpha-range passage: old B1 → new B1, after the new opening.

### Edited (same content, new wording)

- "It is also why alpha is more than a transparency dial." → new B2's
  opener, "Alpha is more than a transparency dial." (also the beat
  title).
- "Glass, smoke and shadow are not shapes with hard edges, but they
  still cover a pixel partially — they let some of what is behind them
  through and add some of themselves." → "…but they still let part of
  what is behind through and add some of themselves." (coverage
  framing removed; the claim is unchanged.)
- "The classic formula for interpolating between two values uses the
  Greek letter alpha to control the amount of the mix" → compressed to
  "the classic interpolation formula writes the mix with the Greek
  letter alpha" (formula itself verbatim).
- "When a pixel is half covered and its color is green" → "When a
  pixel is only half there and its color is green"; "the color already
  scaled by the coverage" → "the color already scaled by its alpha"
  (old B4's two coverage phrasings).
- "Alpha sounds simple, and the trouble starts with a choice the
  number forces on you." → "…a choice it forces." (length trim).

### Cut

- Old B1's storage roll-call opening, six sentences: "This series has
  stored alpha for a long time without ever saying what it does." /
  "It sits in P N G files as a full channel of its own." / "Texture
  formats spend whole modes on it." / "One H D R trick hid a
  brightness multiplier inside it, in the channel nobody was using." /
  "In every case alpha was treated as storage — a place to put a
  number." / "Here is what the number means." — per owner decision 1;
  a compressed storage passage survives in new B2. (Production note in
  source.md still holds: storage appearances were named position-free
  on purpose; nothing positional is reintroduced.)
- Old B2's geometric coverage block, eleven sentences: "The cleanest
  way to think about alpha is coverage." through "One number, the
  covered fraction, describes all of it." — per owner decision 2.
- "The idea is older than the home computer." (old B3 — the matte
  opening now does this work.)
- "— two names that recur through the whole history of computer
  graphics." (old B3 — length trim.)
- "In nineteen eighty-one, Bruce Wallace derived the same combining
  rule from a physical model of reflecting and transmitting surfaces."
  (old B3 — **cut for length only**; it is the first restore candidate
  if the owner prefers history completeness over the 530-word top of
  band: restoring it puts the script at ~554 words, ≈230 s plain.)
- "First, though, the oldest question alpha raises." and "and
  confusing them corrupts pictures" (old B4 — length trims; the
  stack-order question and the Ep25 pointer both survive.)

### New

- Beat 1's phenomenon opening (five sentences): "Two pictures have to
  share one pixel. Glass hangs over a landscape. A window floats over
  the desktop. Neither wins outright — the pixel ends up a mix of
  both. What sets the proportions? A number travels with the front
  picture: alpha."
- Beat 2's thesis line: "One number drives all of it."
- No new facts are introduced anywhere; every factual claim in the
  proposed text already exists in the approved script and its
  source.md anchors.

---

## 4. Knock-ons (if the owner approves this wording)

**Narration.** All four beats change text → whole-episode re-record
(Rueful Umbrella), new takes in `audio-umbrella/`. No beat survives
untouched, so there is no partial-splice shortcut.

**Timings + subtitles.** Full regeneration: `make_timings.py` on the
new takes, `timings.json` replaced wholesale; `panels.py` sentence
anchors remapped for all four beats and beat headers updated for
Beats 1–2. All 9 subtitle files regenerated (EN plain ≈99 cues today →
≈66 expected at the new length; EN studio at the +10 s shift; the 7
translations). The 7 translated scripts (`script.fr.md`, `script.es.md`,
`script.it.md`, `script.pt-br.md`, `script.pt-pt.md`, `script.zh.md`,
`script.pa.md`) need re-translation of effectively the whole episode.

**Clips, per beat.**
- `clips/beat1.mp4` — **full visual rework**: the current clip is the
  storage/fourth-channel visual; the new beat needs the blending
  phenomenon (layered glass/window over a backdrop, mix proportions
  changing with alpha). New scene work in `make_clips.py`.
- `clips/beat2.mp4` — **full visual rework**: the current clip is built
  on the coverage grid/shape visual (smoke plate); the new beat is
  glass/smoke/shadow generalization + the stored-channel material.
- `clips/beat3.mp4` — **re-render, structure reusable**: history /
  interpolation scenes stand; a new opening scene carries the film
  matte; anchors shift.
- `clips/beat4.mp4` — **re-render**: visual concept unchanged (straight
  vs premultiplied); two spoken phrases change and all timings shift.
- Portrait cuts are derived by `build_umbrella.py` at build time (this
  episode has no native portrait clips), so nothing separate is owed
  there. All four clip durations change → join, loudness pass and the
  standard six cuts regenerate on the Mac build.

**Chapters.** `chapters.md` regenerated: new titles for Beats 1–2,
all timestamps move (estimates in §2). The staging package's
`description.txt` chapter block updates to match.

**Cards / thumbnail.** Intro/outro cards are unchanged (episode
number, title and hue do not move), so the package `thumbnail.png`
remains the correct card; the replacement flow re-extracts it from the
new final at 6.5 s as standard practice.

**Staged package + YouTube replacement.** Refresh
`files/publishing/staging/alpha-section/ep22-alpha/`: new final mp4,
all 9 subtitle files, `description.txt` chapters, `notes.md`. Ep22 is
already uploaded **unlisted** (staged Dec 23, 2026:
https://youtu.be/cN3fSknn9dk), so the replacement follows the Dec 23
Ep23–27 pattern: new unlisted upload with copied metadata and end
screen, Alpha Compositing playlist swap with order re-verified,
Ep21's Next line and Ep23's Previous line re-pointed to the new URL,
old upload deleted. Publishing chat executes; nothing goes public.

**Records.** `source.md` must be revised at production time: its
anchor "Coverage is the primary reading taught (Porter & Duff's
geometrical framing)" contradicts the new structure — the record
should state that Ep22 teaches alpha as the blending quantity, that
Ep24 founds the coverage geometry, and that Alpha-to-Coverage treats
it fully. `manifest.md` durations and the mega-build ready list's
Ep22 entry are updated at rebuild. (Neither file is touched by this
proposal.)

**Cross-references in other Alpha-section scripts** (grepped
Dec 23, 2026 across painters-algorithm, porter-duff,
premultiplied-alpha, additive-blend-modes, linear-vs-gamma-blending):

- **Ep23 Painter's Algorithm — DEPENDENCY, satisfied.** Beat 1 closes:
  "It is also called depth sorting, and it is the first real answer
  this series has to **the question the last episode set up: given
  layers that overlap, in what order do you draw them?**" That is
  Ep22's current Beat 4 closing question. The proposal keeps that
  question and its painter answer **verbatim**, so Ep23 needs no
  change. (This is why the stack-order close was not cut for length.)
- **Ep24 Porter-Duff — no dependency on Ep22's coverage beat.** It
  introduces the four regions itself (quoted in §1) and never refers
  back to Ep22 for the concept. No change.
- **Ep25 Premultiplied Alpha — ordinary-language use only.** "Take a
  pixel that is seventy percent green at fifty percent coverage." /
  "the color already scaled by its coverage." These read fine on
  Ep24's geometry and on Ep22's surviving "how much is there"
  language. No change.
- **Ep26 Additive and Blend Modes — rests on Ep24, not Ep22.** "Porter-
  Duff decided where a layer's paint survives — which parts of the
  pixel it covers." / "Porter-Duff decides how coverages combine." No
  change.
- **Ep27 Linear vs Gamma Blending — one FLAGGED line, owner's call.**
  Beat 4: "Six episodes ago, **alpha was a spare channel in a file.**
  It turns out to be where color, coverage and light all meet." The
  "spare channel" phrase describes the OLD Ep22's storage-first
  framing; under the restructure Ep22 opens with blending, so the
  characterization goes stale. The same beat's "It is a fraction of
  coverage — a geometric quantity" stands on Ep24 and needs nothing.
  Fixing the flagged line means a whole-beat re-record in Ep27 (its
  visuals were reworked Dec 23, 2026 with narration untouched). **Not
  proposed here** — flagged for the owner to rule on separately.

**Net production scope once approved:** 1 episode re-recorded
(4 beats), 2 clips reworked + 2 re-rendered, full timings/subtitle/
translation regeneration, 1 staging package refreshed + 1 unlisted
replacement upload, 2 record files updated (source.md, manifest.md).
No other episode's script changes; Ep27 carries one optional flagged
line.
