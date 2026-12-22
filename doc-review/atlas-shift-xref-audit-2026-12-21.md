# Cross-reference audit — CAMERA TRIO + ATLAS PASS (+3 tail shift) (Dec 21, 2026)

**Scope.** The Dec 21, 2026 atlas pass inserted the camera trio
(Bayer Filter 88, Demosaicing 89, Camera RAW 90) at the head of
Cameras, shifting the six Cameras episodes to 91–96 and everything
after Cameras by +3: Filtering 94–98 → 97–101, Anti-Aliasing
99–103 → 102–106, Convolution 104–108 → 107–111 (Bilateral Filter
now Ep111, closing the CORE series), with the new open-ended Color
Spaces and Models atlas at Ep112–125. This audit scans (a) the
`script.md` narration of the 15 renumbered tail episodes, (b) their
doc-review drafts (files now named ep97–ep111), and (c) — because a
reference is broken by its TARGET moving, not by its speaker — every
other episode's `script.md` for absolute references to the shifted
ranges (Episodes 88–108, word and digit forms). "Recorded" = an
`audio-umbrella/beatN.mp3` take for that beat exists on the VM at
audit time. **Nothing in this audit was edited** — it is a report
for the owner's rulings, per the standing rule that narration is
never silently rewritten. Companion to
`color-first-xref-audit-2026-12-21.md`, whose 28 lines are a
separate, earlier list (but see §B — the two lists collide).

## Headline

- **6 spoken lines are false under the atlas numbering — all 6
  recorded.** 4 sit inside the renumbered tail episodes (§A); 2 sit
  outside them and point INTO the shifted Cameras block (§B).
- **1 framing item:** Bilateral Filter's recorded close still
  frames itself as the end of the whole series; it now closes the
  CORE series, with the Ep112–125 atlas after it (§C).
- The other tail references check out: every relative
  ("last / previous / next episode") reference inside the tail
  survives a uniform +3 shift, Bilateral Filter's "three episodes
  ago" (Gaussian Blur) is unchanged in distance, and the tail's
  references to unmoved episodes (8, 13) still land correctly.
- The 15 tail `script.md` production-note headers and the drafts'
  in-file headers/placement notes still assert the 108-episode map
  throughout — not spoken; catalogued in the appendix.

## A — Broken inside the renumbered tail (4 lines, all recorded)

| Ep (new) | Episode | Beat | Spoken line (abridged) | Claim | Correct under atlas |
|----|---------|------|------------------------|-------|---------------------------|
| 103 | Supersampling | 3 | "It even calms the crawling from Episode ninety-nine…" | Aliasing is Ep99 | Aliasing is Ep102 |
| 104 | MSAA | 4 | "…the minified brick wall from Episode ninety-nine…" | Aliasing is Ep99 | Aliasing is Ep102 |
| 106 | TAA | 1 | "…the wagon-wheel effect from Episode ninety-nine…" | Aliasing is Ep99 | Aliasing is Ep102 |
| 100 | Trilinear Filtering | 1 | "Every filter so far in this section has smoothed a choice that used to be a jump — texel to texel, in Episode 95." | Bilinear Filtering is Ep95 | Bilinear Filtering is Ep98 |

**Coordination warning on the first three:** these are the very
lines François ruled on Dec 21, 2026 (17:38 EST) — "fix all three
to 'Episode ninety-nine'" — because they previously said
"eighty-eight" under an older map. "Ninety-nine" was correct under
the color-first order (Aliasing Ep99) and the AA finisher's fix
has landed / is landing on that value. The atlas shift re-breaks
all three: the correct value is now **Episode One Hundred Two**
(the scripts' narration style writes the number in words). Any
fix must target 102, not 99.

## B — Broken outside the tail: targets moved into the trio's wake (2 lines, both recorded)

| Ep | Episode | Beat | Spoken line (abridged) | Claim | Correct under atlas |
|----|---------|------|------------------------|-------|---------------------------|
| 74 | Diffraction | 4 | "Episode Ninety, on the F number, will strike that bargain in numbers." | F-Number is Ep90 | F-Number is Ep93 |
| 91 | Exposure | 2 | "…the aperture's price is depth of field… Episode Ninety will spend a whole visit on it." | F-Number is Ep90 | F-Number is Ep93 |

**Coordination warning:** both lines are items #1 and #13 of the
24 mechanical fixes François approved Dec 21, 2026 (21:00 EST)
from the color-first audit, and the fix agent has ALREADY
re-recorded them to "Episode Ninety" — the correct color-first
value — within the last hour. Under the atlas numbering that new
recording is already stale: Ep90 is now Camera RAW, and F-Number
is **Ep93** ("Episode Ninety-Three"). The remaining 22 fixes in
that batch are unaffected — their targets (Reflection 72,
Interference 75, Concave Lens 82, Lens Aberration 84, Focal
Length 83, Lens Coating 85, CMYK 35, LCD and Mini LED 61, QLED
62, DLP 68, and Blender's OCIO distance) all sit before Cameras
and did not move.

## C — Framing item (recorded; not a number reference)

- **Ep111 Bilateral Filter, beat 4 close:** "…And that is where
  the series ends. It began with the admission that colors are
  complicated; it ends with a filter that looks at the picture
  before it decides… That is the end of Color, Hues, And Other
  Sorcery. Thank you for watching." This is François's original
  series-finale wording, restored in the draft's Dec 21, 2026
  final pass and recorded exactly as drafted. Under the atlas
  structure the line is true of the CORE series only: 14 atlas
  episodes (Ep112–125) now follow. Whether the close is reworded
  ("the core series"), kept as the core finale's sign-off, or
  left untouched is the owner's call — recorded here so the
  record is complete.

## D — Verified still true (summary)

- Bilateral Filter beat 3: "the plain Gaussian blur from three
  episodes ago" — Gaussian Blur 105 → 108, Bilateral 108 → 111;
  the distance is still three. ✓
- Every "last / previous / next episode" reference inside
  Filtering / Anti-Aliasing / Convolution: relative positions are
  unchanged by the uniform shift (e.g., Trilinear's "the last
  episode's floor" = Mipmapping, still its predecessor). ✓
- Point Sampling's references to Episode 8 (sRGB Texture) and
  Episode 13 (Y′CbCr Texture), and Bilinear Filtering's to
  Episode 8: targets unmoved. ✓
- The six Cameras episodes' own narration (91–96) contains no
  absolute references to each other's old numbers (88–93) or to
  the tail — Exposure's only absolute forward reference is the
  §B line. ✓
- A full-tree scan of every other episode's narration for word
  and digit references to Episodes 88–108 found no hits beyond
  §A and §B. ✓

## Appendix — production notes and drafts (not spoken)

- **script.md headers:** all 15 tail episodes' headers still read
  "Episode \<94–108\> of the series (\<Section\> section, Episodes
  \<94–98 / 99–103 / 104–108\>; final order per the locked
  108-episode map, Dec 21, 2026)" and cite the pre-rename draft
  filenames (ep94-…, ep95-…, …). Bilateral Filter's header
  additionally asserts "THE SERIES FINALE" (see §C). These lines
  are not narration, but they are stale as current-state
  assertions and will mislead any future pass that trusts them —
  same class as the appendix of the color-first audit.
- **Drafts (doc-review, files renamed to ep97–ep111 in this
  pass):** in-file title headers, Placement and Continuity notes
  still carry 108-map numbers throughout (e.g., the Aliasing
  draft's "# Episode 99", the Point Sampling draft's "opening the
  Filtering section (Episodes 94–98)"). Prior renumber passes
  renamed draft FILES without rewriting these in-file notes, and
  this pass kept that convention. Content-bearing exceptions a
  future editor should not trust at face value:
  - ep97 Point Sampling draft: "is saved for Episode 98's closing
    line" — Anisotropic Filtering is now Ep101. (Its line 12
    reference to "Episode 93 (What is Gamut Coverage?)" was
    already stale before this pass — Gamut Coverage is Ep44.)
  - ep101 Anisotropic Filtering draft: "Episode 99's to make if
    it wants it" — Aliasing is now Ep102.
  - ep102 Aliasing draft: "No content past Episode 103 is
    promised" and "Episode 103's draft" — TAA is now Ep106.
  - ep106 TAA draft: "wagon-wheel problem of Episode 99" —
    Aliasing is now Ep102 (the spoken version of this reference
    is §A, TAA beat 1).
  - ep107 Convolution Kernel draft: "series at Episode 108" —
    the core series now ends at Ep111.
  - Several drafts carry a "Renumbering (Dec 21, 2026…)" note
    recording an earlier move (e.g., Aliasing "moved from Episode
    88 to Episode 90", Anisotropic "from Episode 89 to Episode
    98") — historical provenance from intermediate maps, not
    current state.

*Audit produced by the atlas-pass finisher, Dec 21, 2026.
No script, narration, subtitle or draft text was edited by
this audit.*
