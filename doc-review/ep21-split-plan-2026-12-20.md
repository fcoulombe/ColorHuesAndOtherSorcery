# Episode 21 split plan — "What is HDR Color Data?" becomes two episodes (Dec 20, 2026)

Decision (François, Dec 20, 2026, on Muse's recommendation, after he
weighed retitling the episode "What is OpenEXR?"): the produced
Episode 21 (approved, finals 312.33 s landscape / 312.37 s portrait)
splits into two episodes:

- **Episode A — "What is HDR Color Data?"** — the half-float episode.
  Keeps the title. Flat position 21, closing the H D R section after
  Swapchain (Episode 20).
- **Episode B — "What is OpenEXR?"** — the file-format episode. Flat
  position 22, opening the Image and Video Codecs section before
  RGBM.

This plan and the two accompanying drafts
(ep21a-hdr-color-data-script-draft-2026-12-20.md,
ep22-openexr-script-draft-2026-12-20.md) are the decision package.
NOTHING here is produced, and sections.json is unchanged: until
production is ordered, the interim state stands — the produced Ep21
sits whole at the head of Codecs. Production happens only after
François reads the drafts.

## The current episode, in numbers

- Narration: 730 words, 42 sentences, 4 beats (10 / 10 / 13 / 9
  sentences). Plain cut 295.3 s; finals 312.33 s with intro/outro
  cards (≈17 s of cards).
- Fitted narration per beat (manifest): beat 1 — 62.0 s · beat 2 —
  71.6 s · beat 3 — 99.6 s · beat 4 — 61.3 s.
- Beat 3 is the straddle: its first three sentences are G P U
  material, its last ten are the file format. Beat 4 is G P U cost
  material wearing a file-format episode's closing handoff.

## How the 312 s divides

Measured by narration words, with seconds pro-rated inside beats
(beat totals are the manifest's fitted durations):

| Material | Words | Narration time | Share of narration |
|---|---|---|---|
| Half float (beats 1, 2, 4 + beat 3's G P U cluster) | 557 | ≈221 s | ≈75% |
| OpenEXR (beat 3's format cluster + Radiance cluster) | 173 | ≈73 s | ≈25% |
| **Total narration** | **730** | **≈294 s** | 100% |

So the produced cut is roughly **three quarters half float, one
quarter OpenEXR**. That asymmetry drives the whole split design:
Episode A is mostly salvage (about 71% of its drafted narration is
the approved text, verbatim or with the one audited correction),
while Episode B is mostly new writing built on a 173-word seed —
which is exactly the "substantial, named treatment" François asked
for on Dec 20 and then deferred judging ("I'll judge if we need
extra"). The split is the extra.

## Disposition table — every sentence cluster of the current episode

Destinations: **A** = Episode 21A "What is HDR Color Data?" ·
**B** = Episode 22 "What is OpenEXR?" · "verbatim" = the approved
narration carries over word for word · "redrafted" = the idea
survives, the words are new (reason given).

### Beat 1 — The Wall at One (153 words, 10 sentences, 62.0 s)

| Cluster | Words | → | Treatment |
|---|---|---|---|
| s1–s10, the whole beat (integer texture, the wall at one, banding in the shadows, "precision that floats") | 153 | A beat 1 | **Verbatim.** Pure half-float framing; no format content to move. |

### Beat 2 — Anatomy of a Half Float (179 words, 10 sentences, 71.6 s)

| Cluster | Words | → | Treatment |
|---|---|---|---|
| s1–s6 + s8–s10 (1/5/10 layout, 65,504, ~30 stops, 1,024 steps per doubling, fine/coarse steps, light measured in ratios) | 151 | A beat 2 | **Verbatim.** |
| s7 — "…the gap between neighbours is never more than about a tenth of a percent of the value itself." | 28 | A beat 2 | **Corrected, not verbatim.** This is the fact audit's one IMPRECISE claim (Dec 20, 2026 audit, shortlist #1): exact across the normal range, false in the subnormal tail. A adopts the audit's proposed wording: "…**across its working range**, the gap between neighbours is never more than about a tenth of a percent of the value itself." No other audited claim is touched — the audit found the other 31 correct. |

### Beat 3 — Where Half Float Lives (244 words, 13 sentences, 99.6 s) — the straddle

| Cluster | Words | ≈ s | → | Treatment |
|---|---|---|---|---|
| s1–s3 — G P U: RGBA16F first-class, brightness piles up for tone mapping, scRGB of the swapchain episode | 64 | ≈26 | A beat 3 | **Verbatim as the seed** of A's new G P U beat, expanded with ≈140 new words (scRGB's negative values as out-of-primary colors; linear arithmetic and the H D R finishing chain; why the swapchain could offer the format). |
| s4 — "On disk, half float has a home that was designed around it: Open E X R." | 16 | ≈6 | B beat 1 | **Near-verbatim**, reframed as B's opening move (B states the need, then names the home). |
| s5 — I L M built it for movie production, open source in 2003 | 21 | ≈9 | B beat 1 | **Verbatim**, then expanded with the history it compresses (work began 1999; the studio's main format since; Academy Award 2007; Academy Software Foundation stewardship today). |
| s6 — Half is a native pixel type, next to 32-bit float (depth) | 21 | ≈9 | B beat 2 | **Verbatim.** |
| s7 — Not limited to four channels: named channels — depth, motion vectors, mattes — mostly lossless compression | 31 | ≈13 | B beat 2 | **Verbatim.** Its compression tail is a forward glance; beat 4 of B pays it off in detail. |
| s8–s9 — "Why build a file format around a sixteen-bit float? Because film needed both ends at once…" | 33 | ≈13 | B beat 1 close | **Redrafted.** The question now closes B's history beat ("Why did a film studio's house format win?") instead of opening the format's introduction; s9's answer survives word for word after "Because". |
| s10 — "It became the standard H D R file of film and visual effects — and it is where Aces keeps its production images: half floats, in E X R files." | 30 | ≈12 | B beats 1 + 4 | **Split and redrafted.** The "standard file" clause lands in beat 1's history; the ACES clause lands in beat 4, where it gains its anchor (the ACES container, SMPTE ST 2065-4, is this format). Neither half is needed in A. |
| s11–s13 — Radiance shared one exponent across three channels; "Remember that shape. It comes back." | 28 | ≈11 | B beat 4 close | **Redrafted.** Radiance is a file format, so the ancestor belongs to the file episode; the redraft adds the one turn the split now allows — the shape comes back *shrunk into a G P U texture* — and hands directly to RGBM, next episode. |

### Beat 4 — Eight Bytes a Pixel (154 words, 9 sentences, 61.3 s)

| Cluster | Words | → | Treatment |
|---|---|---|---|
| s1–s7 — Eight bytes a pixel, 66 MB per 4K frame, the bandwidth bill, hardware history (lacked / stored-but-not-filtered / charged too much), "light, stored as light, nothing to decode" | 117 | A beat 4 | **Verbatim.** Pure G P U cost material — A's natural close. |
| s8 — "Where it is not — where all the hardware gives you is an ordinary eight-bit texture and an alpha channel — you smuggle the range through instead." | 27 | B beat 4 close | **Redrafted (moves).** This is the RGBM setup, and RGBM now follows B, not A. It joins the Radiance cluster in B's close, lightly reworded to sit after it. Left in A, it would promise an episode that no longer comes next. |
| s9 — "And that is where R G B M comes in." | 10 | B beat 4, final line | **Verbatim**, as B's last sentence — the same handoff the series already approved, one episode later. |
| — (nothing) | — | A beat 4 close | **New.** A needs its own ending: the working format vs the file, and the topic handoff to OpenEXR ("It opens the next part of this series, and its name is Open E X R."). ≈75 new words in draft A. |

**Cut: nothing.** Every sentence cluster of the approved episode
lands in A, in B, or in both-redrafted form. The only outright new
writing is A's beat-3 expansion (≈140 words), A's new close
(≈75 words), and B's new beats (≈600 words: layout and deep data,
the named compression shelf, the metadata notebook, the fuller
history).

## What each episode gains and loses

**A gains** a full G P U beat instead of three sentences (the
scRGB negative-value point the swapchain episode set up, linear
arithmetic, the finishing chain), a closing that ends the H D R
section on its own subject, and the audit's corrected spacing
claim baked in at the draft stage. **A loses** the OpenEXR
name-check in its middle (it keeps exactly one, as the closing
pointer) and the Radiance beat.

**B gains** everything a format episode needs and the combined cut
had no room for: the 1999→2003→today history, per-channel types
and layers, the header as metadata notebook (including the
chromaticities note — the series' "a file must say what its
numbers mean" theme, in the format that invented the habit),
scanline vs tiled layout with the mip chain in-file, multi-part
files and deep data (the 2.0 additions, 2013), the named
compression shelf (Piz, zip, run-length; B44, PXR24, DWA), and the
ACES container anchor. **B loses** nothing of substance — but it
can no longer assume beat 2 of the old episode: its beat 2
re-teaches "half is a native pixel type" in one line, which is
fine because A immediately precedes it.

**The series gains** two single-subject episodes where one
two-subject episode stood, and the Codecs section opens with a
real format episode before the texture encodings — the same shape
the S D R section has (concepts, then formats).

## Renumber and rebuild impact (production-time; NOT executed by this plan)

1. **sections.json:** insert `openexr` at the head of Codecs
   (position 22); `hdr-color-data` stays at 21, closing H D R.
   Everything from RGBM on shifts +1: RGBM 22→23, BC6H 23→24,
   planned codec episodes 24–32 → 25–33, CICP 33→34, Light 34→35,
   Optics 35→36, Display 36→37, Projectors 37→38, Screens 38→39,
   Paint 39→40, Rainbow 40→41. **Series: 40 → 41 episodes.**
   (Read the tail of this list together with decision G, taken the
   same day: Rainbow joins Light, Optics and Perception at 36 and
   Paint closes the series — G re-slots the Light→Paint tail on top
   of the +1 shift above; the split's own deltas, 21 and 22, are
   unaffected.)
2. **Card hues re-derive** for every shifted episode, since hue
   follows the display number (golden angle): intro/outro cards
   regenerated for the 8 produced episodes from RGBM onward
   (rgbm, bc6h, light-perception, optics-lenses,
   display-fundamentals, projectors, screens, paint), and their
   publishing/assets thumbnails and reel covers with them. A keeps
   hue(21) = 230.2°; B takes hue(22) ≈ 7.7° — the hue RGBM holds
   today, passed down the line.
3. **Produced Ep21 folder:** `episodes/hdr-color-data/` is
   reworked into A — beats 1, 2 (one sentence) and 4 (minus its
   last two sentences) keep their takes; new beat 3 and new beat-4
   close are new Rueful Umbrella takes; beats 3–4 clips re-cut
   (the canyon/suite/gpu plates carry over; the stage plate moves
   to B, below). A new folder `episodes/openexr/` is built from
   scratch for B: 4 beats of narration, new programmatic overlays
   (channel stack, tile grid, compression bars), and the stage
   plate from the old beat 3 as its film-studio visual.
4. **Subtitles and translations:** A's changed beats (3, and 4's
   close) and all of B need fresh translations in the 7 subtitle
   languages; A's beats 1–2 (and 4's kept sentences) carry over
   sentence-aligned from the produced episode's script.<lang>.md
   files.
5. **Mac rebuilds:** A and B full builds on the Mac (canonical
   masters); the 8 shifted produced episodes need re-card +
   re-join only — narration untouched — one build_all run, finals
   re-collected. VM finals for those episodes are superseded, as
   with every renumber.
6. **Records:** series-episode-map, Context.md, episodes/README,
   dashboard regeneration; publishing checklist (Ep21 instance
   becomes A; new Ep22 OpenEXR instance; instances 23+ renumbered);
   release calendar (keyed by episode number — feed slots from
   RGBM on shift one week if the Wednesday cadence holds); the
   Facebook TOC post and its record file (insert the Ep22 line,
   renumber lines 22–40 → 23–41); GitHub push of the renumber,
   same route as the sections pass.
7. **YouTube:** nothing published changes except one line —
   Ep20's live description Next pointer currently names RGBM; once
   A exists, the next episode after 20 is A. Fix at A's publish.
   The staged uploads (RGBM, BC6H, CICP) keep their files; their
   description chains re-point at the already-planned re-stage.
8. **The fact audit's open splice decision closes itself:** if the
   split is produced, the produced cut is retired and no splice to
   it is needed — A records the corrected wording from the start.
   If the split is *not* produced, the splice question on the whole
   cut remains François's, exactly as the audit left it.

## Open questions for François

1. **Deep data in B, beat 3** is drafted at name-check-plus-one-
   idea level (a list of samples per pixel; compositing without
   fringes). Keep it there, or cut it to give the compression
   shelf more room? The draft keeps it — it is the format's
   signature 2.0 feature and the only place the series will ever
   meet it.
2. **Spoken forms for the compression names** (B, beat 4): the
   draft writes "Piz" as a name, "B forty-four", "P X R
   twenty-four", "D W A". Production will want his ear on these —
   flagged again in B's Draft facts.
3. **Title of A** is settled by decision F ("What is HDR Color
   Data?" stays). Noted only for the record: the Dec 20 draft's
   working title was "What is Half Float?", if he ever wants the
   plainer name — the drafts as written keep his title.
4. **The combined 312 s cut** is retired once A + B exist
   (recommendation: yes). It remains in the archive and in Git
   history either way; nothing published carries it.
