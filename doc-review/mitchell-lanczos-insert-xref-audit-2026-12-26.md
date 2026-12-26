# Cross-reference audit — Mitchell–Lanczos insert (Dec 26, 2026)

Pass: owner ruling (Color chat, Dec 26, 2026, 11:12 EST):
"Add both after Anisotropic and produce them in full." TWO new
episodes are inserted at the END of Filtering, immediately after
Anisotropic Filtering (Ep101): What is Mitchell Filtering?
(Ep102) and What is Lanczos Resampling? (Ep103). Everything from
Anti-Aliasing onward shifts +2. Series total 167 episodes, 19
sections; Bilateral Filter (Ep114) still closes the CORE;
OpenColorIO (Ep167) is still the finale. RECORDS ONLY — no
narration was changed by this pass or this audit.

Scope scanned: the Filtering section's five scripts, every
script at/after the insert point (Anti-Aliasing, Convolution,
OpenColorIO), and a series-wide sweep of spoken narration for
spelled-out "Episode <number>" citations whose referent sits at
or after the insert point. Spoken narration = the quoted beat
text in `episodes/*/script.md`; production header lines (which
still cite the locked 108-episode map of Dec 21, 2026 across the
whole fleet) are production metadata, not spoken text, and are
excluded throughout — as in the previous audits.

## HEADLINE COUNT

**3 spoken numbered mentions falsified by this insert** (§1),
plus **1 seam item** created at the insert point itself (§0).
No other spoken citation or next/previous handoff in scope is
affected (§2). Repairs are owed at production; narration is
untouched until the owner rules.

## 0. SEAM — Anisotropic Filtering beat 4's five-filter summation (owner ruling needed at production)

Anisotropic Filtering (Ep101 — number unchanged), beat 4
("Five Answers to One Question"), verbatim in part: "That is
the set. Point sampling takes the nearest texel… And
anisotropic filtering abandons the square… Five filters, one
question, asked at five levels of honesty: which texels does
this pixel stand for, and in what proportion? …every sampler
setting in every graphics A P I is a point in the space those
five answers map. None of the five is the best filter…"

The beat sums the Filtering section up as a closed set of FIVE
answers and closes the section ("But sampling a texture is
only half the aliasing story."). With Mitchell (Ep102) and
Lanczos (Ep103) inserted behind it, the section has SEVEN
filters and Anisotropic no longer closes it — Mitchell and
Lanczos are precisely two more answers to the beat's own
question ("which texels does this pixel stand for, and in what
proportion?"). The closing half-the-story line itself stays
true at section level, but the five-set framing is falsified.
Repair, when the owner rules: whole-beat re-record of
Anisotropic beat 4 (reframe the summation as the first five
answers, hand off to Mitchell), or a beat-4 closing-line
re-record at minimum. **Falsified by this pass.**

No seam on the other side: Aliasing (now Ep104) opens with no
reference to any predecessor, and its beat-4 close ("…it
starts, next episode, with the bluntest cure of all: take more
samples") still points at Supersampling. Mitchell's and
Lanczos's own handoffs do not exist yet and will be written
correctly at production.

## 1. Spoken numbered mentions falsified by the +2 shift — 3

All three cite the SAME referent — Aliasing's aliasing
material (the wagon wheel of beat 2; the minified brick wall
and crawling of beats 1/4) — as "Episode One Hundred Two".
That was TRUE under the 165-episode order (Aliasing was
Ep102; these are the three citations the Dec 26, 2026 Light
split had just healed). Aliasing is now Ep104; spoken
"One Hundred Two" now lands on Mitchell Filtering.

| # | Episode (new №) | Beat | Verbatim | Referent |
|---|---|---|---|---|
| 1 | Supersampling (Ep105) | 3 | "It even calms the crawling from Episode One Hundred Two" | Aliasing — now Ep104 |
| 2 | MSAA (Ep106) | 4 | "And texture shimmer — the minified brick wall from Episode One Hundred Two — is not M S A A's department at all." | Aliasing — now Ep104 |
| 3 | TAA (Ep109) | 1 | "the wagon-wheel effect from Episode One Hundred Two, wheels turning backward" | Aliasing — now Ep104 |

Repair for each: whole-beat re-record with "Episode One
Hundred Four" when the owner rules (the standard remedy; no
splices). Until then the three lines join the standing
rulings pile.

## 2. Checked and still true

- **Filtering-internal chains** (all numbers < 102, unmoved):
  Point Sampling's close ("The next episode fixes the close
  end first") → Bilinear; Bilinear's close ("the mip chain —
  and it gets the next episode to itself") → Mipmapping;
  Mipmapping beat 3 ("a refinement that gets the next
  episode") → Trilinear; Trilinear beat 1 ("Take the last
  episode's floor") → Mipmapping; Anisotropic beat 1 ("the
  trilinear sample of the last episode") → Trilinear. All
  still land.
- **Filtering's backward citations**: Point Sampling's
  "Episode 8" (sRGB Texture) and "Episode 13" (Y′CbCr
  Texture) mentions, and Bilinear's "as Episode 8
  established" — referents unmoved, still true. Trilinear
  beat 1's "in Episode 95" (for Bilinear) was already stale
  before this pass (Bilinear has been Ep98 since the Light
  split; the citation dates from the 108-episode map) —
  pre-existing, unchanged by this insert, already on the
  rulings pile.
- **"Episode Ninety-Three" ×2** (Diffraction beat 3,
  Exposure beat 2 — both citing F-Number): F-Number is Ep55
  before and after. Still true.
- **Anti-Aliasing / Convolution internal next–previous
  lines**: relative order inside both sections is unchanged,
  so every "last episode" / "next episode" line inside them
  (Gaussian Blur's "Last episode's box blur", Sharpening's
  blurred-twin handoff, Edge Detection's "the kernel
  episode", Bilateral's "the blur episode", etc.) still
  lands on the same episode.
- **Bilateral Filter (Ep114) beat 4 close**: speaks no
  number; it still closes the Convolution section and the
  CORE. Its "that is where the series ends" framing is the
  pre-existing core-only looseness recorded Dec 25, 2026 —
  unchanged by this pass.

## 3. Pre-existing items — unchanged by this pass (not counted)

- MSAA beat 4's close ("The next cure gives up on samples
  entirely — and just fixes the finished picture: F X A A")
  still promises FXAA next; Alpha-to-Coverage (now Ep107)
  intervenes. Falsified by the Dec 23, 2026 A2C insert, not
  by this one.
- OpenColorIO (Ep167) beat 4's close ("Aces is next")
  remains orphaned while ACES is displaced — awaiting owner
  ruling, unchanged; OCIO remains the series finale.
- Script header lines across the fleet still cite the
  Dec 21, 2026 locked 108-episode map ("Episode 94 of the
  series…") — production metadata, never spoken, excluded
  from every audit including this one.
