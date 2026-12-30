# CHAOS — Project Context

*For any agent (local or remote) picking up this project. Last updated Dec 3, 2026.*
*Owner: François Coulombe (Montréal). He checks accuracy himself and catches errors — verify before asserting.*

## What this is

A video series explaining the complicated concepts of color science for computer
graphics, built from François's manuscript. Whether it also becomes a book is
undecided; the videos are the live production track.

- **Show name (final): CHAOS — Color, Hues, And Other Sorcery.** Credit: "by François".
- **Title presentation (Nov 26, 2026):** the sting/outro show the phrase itself,
  stacked as an acrostic — Color / Hues / And / Other / Sorcery, each word bold
  white with its first letter in orange, so the initials spell CHAOS vertically.
  CHAOS is the acronym, not a wordmark: there is no big "CHAOS" text or one-line
  subtitle in the sting/outro anymore.
- **Outro == intro (owner decision Nov 26, 2026):** "the end sequence should be
  the same as the intro instead of being blank" — the old outro (no credit,
  2 s fade to black, second half of the music at half volume) read as blank at
  the end. The four outro assets are now byte-copies of the intro sting assets
  (audio included), and build_outro_landscape.py / build_outro_portrait.py now
  mirror the sting builders exactly (credit line + 0.6 s end fade). The old
  outros are preserved in build-tools/pre-outro-swap-backup/. Joins are
  unaffected (same filenames/specs); episodes pick the new ending up on their
  next build.
- **Outro audio removed (owner decision Nov 27, 2026):** the outro keeps the
  intro's video but is SILENT — no sting music at the end. The four outro
  assets were re-muxed with a silent audio track (video stream copied
  bit-for-bit; same layouts/durations: stereo 48 kHz / 6.014 s for -48k,
  mono 44.1 kHz / 6.000 s for plain; sizes now 461,690 / 460,940 /
  549,129 / 548,379 B). The outro builders carry a header note so a rebuild
  does not re-add the music. Joins unaffected.
- **Ending: hold + crossfade into the outro (owner decision Nov 27, 2026):**
  the final beat no longer hard-cuts to the outro screen — "not only should
  it cross fade but we might need a pause before switching to make it a
  proper end." Series-wide, in every episode's `join_umbrella.py`
  (`join_with_outro()`, with-intro-outro cuts only): the plain's last frame
  freezes for a 1.0 s HOLD with matching silence padded to the audio, then
  dissolves into the outro over a 0.8 s crossfade (the series' loop-join
  duration; the freeze is extended by the fade length so the dissolve's
  outgoing side is still the frozen frame). Net effect: the final grows by
  exactly the 1.0 s hold — the fade overlaps the join and adds no time.
  The outro is silent and the hold is silent, so the audio join is silence
  into silence and the episode body's loudness is unchanged. This join
  re-encodes (xfade cannot stream-copy); the with-intro join stays a
  stream-copy concat. WARNING for any re-encode of a plain: the plains'
  audio carries small timestamp gaps at the old segment joins (Ep1's
  plain: 188.82 s of samples vs a 189.12 s timestamped duration). A
  decode -> encode that ignores audio timestamps closes the gaps and the
  narration drifts up to ~0.3 s ahead of the picture by the last beat —
  the join's audio inputs therefore go through `aresample=async=1`,
  which pads the gaps back as silence and preserves the timeline.
- Manuscript: Google Doc titled **"Color Science for Computer Graphics"** (the Doc
  keeps this title — it is the manuscript, not the show). Doc ID
  `14c_pg_VjXG2m1f9EDaAUTxIvJsKMNd8dPUQZLdh2FUM`, link-shared as Editor.
  Tabs: TL;DR, Cover Page, Intro, Color Fundamental, More Color Fundamental,
  Camera, Displays, SDR, Y'CbCr, DCI-P3, HDR, Paint, [OLD] Color Fundamental,
  and "Intro — Episode Blueprint" (added by the assistant; the original tabs are
  François's own writing — do not edit them without being asked).

## Locked decisions

- **Episode length (owner decision, Dec 23, 2026): ~3 minutes for a**
  **straightforward topic; large, complex topics may take the full**
  **~4 minutes; 5 minutes is the ceiling.** At the Rueful Umbrella pace
  (~132 wpm) that is ~450 words standard, ~530 for a complex topic,
  hard cap ~660 words. **If a topic is bigger than the ceiling, break
  it down — split it into more than one episode rather than letting a
  single episode run long.** The Dec 20–21 drafting pass standardized scripts at ~770–800
  words (≈5:55 of speech), which is why the produced fleet runs
  5:42–6:11; that template is superseded. **Applies to everything
  forward** — the already-recorded fleet stays as is; every new draft
  gets its word count verified BEFORE recording.
  **Enforcement gate (owner, Dec 28, 2026, after noticing the Cameras
  episodes run 5:40–5:55):** the ceiling is a hard gate, not a
  guideline. The built final's duration is verified BEFORE staging,
  and no episode over 5:00 is staged or published without the owner's
  explicit per-episode override. An over-ceiling build is reported to
  him with a trim/split proposal — never staged as-is on the
  recorded-fleet exception.
- **Narrator: "Rueful Umbrella"**, voice ID `avocado_v2:vd2_somber_umbrella`
  (deep Australian male, older storyteller). This is THE narrator for the whole
  series. Earlier narration used "Helio" (`avocado_v2:MAI_03`) — superseded,
  being replaced everywhere. Voice auditions (British female etc.) were
  comparison pieces only; folders `out-british/`, `out-umbrella/` are dead
  ends. The production narration assets live in each episode's `audio-umbrella/`.
- **Soundtrack (final):** a code-synthesized dub track — Hook 1D's sting cut
  repeated twice, 12.63 s, SOFTENED version (bass identical to the approved
  original; everything else pitched down/softened). Master:
  `build-tools/dub-final-1d-stingx2.wav`; official copy:
  `episode/dub-intro-melodica.wav`; generator: `build-tools/dub_hook1d_soft.py`;
  pre-softening master kept as `dub-final-1d-stingx2-v1.wav`. All music is
  synthesized in code — no music generator, no real recordings.
- **Opening structure:** ONE merged intro card (10 s) + episode (+ outro 6 s
  on the with-intro-outro cuts). The separate title card was retired
  (Nov 26, 2026): each episode folder holds `intro-card.mp4` /
  `intro-card-portrait.mp4`, rendered by `build-tools/make_intro_cards.py` —
  the sting (trimmed at 5.4 s, before its fade-to-black; settled frame held
  to 10.0 s) with the episode title faded in ON the sting screen from 3.2 s
  (landscape: "EPISODE N" label + title under the credit; portrait: title
  only — no room for the label). EPISODE-NUMBER RULE (owner, Nov 26, 2026):
  the intro card is the ONLY place the episode number may appear — never
  in beat headers, overlays or any other in-episode graphic. Dub master plays 0–10 s continuously,
  fade-out over the last 0.8 s. `join_umbrella.py` joins card + plain
  (+ outro); build_umbrella.py no longer renders title cards.
- **Clip repetition rule (Nov 26, 2026):** a beat must not loop one ~10 s
  sequence over and over. Beats get TWO distinct scenes (clip A first half,
  clip B second half, narration continuous). Episode 1 is fully converted
  (`clips/beatNb.mp4` second scenes + `build_two_scene()` in its
  build_umbrella.py). Audit of the rest: Ep3 is EXEMPT (its clips are
  full-beat-length programmatic renders, 26–32 s, nothing loops); Ep9
  beat 4 (92.7 s narration) needs its clip length verified; Episodes 2,
  4–8, 10–17 loop ~10 s clips 2–4.3× per beat and need B-clips. Full
  per-episode plan with ready generation prompts, batch order (worst
  first: Ep12, Ep14, Ep16, Ep10+Ep2, …) and wiring notes:
  `build-tools/bclip-plan.md`. Note Ep5/Ep10/Ep12 already have unused
  alternate clips on disk that may serve as B-clips for free.
- **Formats:** every episode ships plain / with-intro / with-intro-outro, each
  in landscape 1280×720 (YouTube) and portrait 720×1280. Portrait is designed
  and rendered natively, never reframed/cropped from landscape. 720p is fine
  (owner decision) — do not upscale.
- **Portrait content parity (Nov 29, 2026):** portrait pages carry the SAME
  diagrams and content as their landscape counterparts — laid out natively
  for the portrait frame, but never re-drawn in a different visual
  treatment, never with extra diagrams the landscape doesn't have, and
  never missing ones it does. Ep5's designed portrait frames had grown
  their own flat dark-outline locus under the card (a different diagram
  from the filled spectral locus in the landscape clip), showed the Adobe
  triangle on the remapping beat where the landscape morphs to Rec. 2020,
  and dropped the transfer-function curves entirely; fixed at the source
  in ep5's panels.py. In designed-frame portraits, below-card content
  must also stay clear of the burned-caption zone (MarginV 330 puts the
  caption box as high as y≈858 of 1280; Ep5's panels now keep all
  below-card content within y 548–848).
- **Audio:** stereo, 48 kHz EVERYWHERE. A mono/stereo mismatch at a concat
  join passes ffmpeg checks but plays silent in QuickTime. Verify channel
  layout + per-window audio energy, not just durations.
- **Beat-join tail room (Nov 28, 2026):** every beat segment carries
  ≥ ~0.6 s of tail silence after its fitted narration before the segment
  ends. Segment duration defaults to exactly the fitted narration length,
  so a beat whose raw take ends flush gets its last word's decay clipped
  at the join — beats measured tight in build-tools/beat-join-audit.md
  carry a per-beat TAIL_PAD in their build_umbrella.py (pad sized to a
  ~0.70 s tail, audio padded with apad, visual filled by loop_fc). Joins
  are measured with silencedetect, never assumed.
- **Room-tone bed under segment tails (Dec 1, 2026):** segment tails are
  NEVER left as bare apad digital silence. apad pads with exact digital
  zeros, but the narration's own pauses sit on a noise floor
  (−51…−57 dBFS fitted, 0% zero samples), so at every join the "room"
  switched off and the next beat slammed back in — the owner flagged
  Ep7's beat 3→4 join as "the sound cuts" three times while the gap
  length (0.89 s) measured fine: the gap's CONTENT, not its length, was
  the defect. Standard: build_umbrella.py mixes a room-tone bed (pink
  noise, low-passed at 9 kHz, gained to each beat's own fitted floor
  level) under every segment — silent until 0.25 s before the fitted
  take ends, fading in under the decaying tail, continuing at floor
  level through the whole pad, so the floor is continuous across the
  join. Floor probing: at the centres of the take's first substantial
  pauses (per-frame RMS scan of the fitted chain, median of up to
  three; head probing only as fallback — many takes fade in over
  digital zero and carry a breath before the first word, which reads
  up to ~30 dB hot, and peak-based silencedetect fragments the
  breathy pauses and can find none at all). Durations and TAIL_PAD values are unchanged by the bed.
  Verified by measuring every join (exact-zero share of the gap,
  longest zero run, gap RMS vs the episode's own pause floor). Landed
  in Ep7 (ep13-sdr) Dec 1, 2026 and ported the same day to the five
  unreleased apad episodes — Ep9, Ep11, Ep14, Ep15, Ep17. Ep3 carries
  the same defect but stays exactly as published (owner's call,
  Dec 1, 2026). New episodes inherit the bed from the start. Ep18
  (created Dec 1, 2026 from ep13's beats 5–6) initially inherited
  ep13's head probe instead; its beat-1 take fades in from
  near-silence (head RMS −96.4 dBFS), which defeated the head probe
  and left its join bed ~20 dB under the pause floor, so on Dec 2,
  2026 ep18 was switched to the pause-centre probe like the port
  (owner-approved). Ep13 keeps the head probe — its takes open with
  pure floor and it measured fine.
- **Loudness (Nov 26, 2026):** narration is loudnorm-normalized in
  build_umbrella.py to −16 LUFS integrated, TP −1.5 dBTP, so every beat
  and episode sits at the same level. Implemented in the `loudnorm_fc()`
  helper: measure each narration file, apply loudnorm with the measured
  values, then trim the residual (measured on a scratch AAC render with
  the segment encode settings) with a fixed gain. Single-pass loudnorm
  undershoots ~1.5 LU on this material because the needed ~+10 LU gain
  hits the true-peak ceiling; even the measured pass lands ~1 LU low,
  hence the residual trim. Verified on Ep13: all four segments within
  ±0.7 LU of −16 after the patch (before: −25.2…−29.7 LUFS across
  Ep1/13/16, a ~4.5 LU spread). Initially patched into all episodes
  except Ep8/Ep15 (mid-restructure Nov 26); the follow-up passes have
  since landed for both — Ep8 verified Nov 27, 2026 (all 6 segments
  −16.01…−15.98 LUFS, durations unchanged: 281.19 s landscape /
  281.25 s portrait) and Ep15 verified Nov 27, 2026 (all 4 segments
  −15.98…−16.01 LUFS). The loudness rollout is now complete for all
  17 episodes.
- **Compression (Nov 27, 2026):** matched integrated loudness was not
  enough — the owner still heard the level wander between beats on the
  published Ep1. The cause is delivery dynamics: the takes differ in
  how hot their peaks and phrasing run, which integrated LUFS does not
  capture (Ep1 per-segment 3 s-window speech-RMS medians spread
  ~0.7 dB, LRA 1.3–3.2 LU, at identical −16 LUFS). Fix: a gentle
  compressor now runs in the narration chain BEFORE loudnorm, in all
  17 episodes' `loudnorm_fc()` — `acompressor threshold=-18dB,
  ratio=2, attack=20 ms, release=250 ms`, no makeup gain (loudnorm
  after it sets the final level). It is part of the measured chain
  too (probe, scratch render, delivered fragment, fallback), so we
  measure what we apply. Verified engaging on the real takes: ~3 dB
  of peak gain reduction on the hotter beats (Ep1 beat 3 peak
  −4.4 → −7.5 dBFS pre-loudnorm), ~1 dB on the quietest. Ep13
  rebuild: all 4 segments −16.00…−15.97 LUFS. Ep1 rebuild: all 7
  segments −16.00…−16.02 LUFS; the speech-RMS median spread across
  beats tightened 0.67 → 0.53 dB (medians −16.04…−15.51 dBFS);
  LRA essentially unchanged (1.1–3.3 LU) — the gentle settings even
  out the between-beat peaks without flattening within-beat
  dynamics. The intro sting is NOT compressed (still −14.16 LUFS,
  untouched by design).

## Visual standards (owner feedback — applies to all episodes)

1. The visual must depict the actual concept (HSV = a real animated
   cylinder/cone with live H/S/V readouts, not a static color wheel).
2. NO Ken Burns drifting/panning/zooming of stills. Movement must be the
   diagram itself animating (parameters changing).
3. Every sub-topic opens with on-screen text naming the topic (~2.5–3 s).
4. Lots of programmatic on-screen text with the narration (key terms, labels,
   values) — rendered in code so it stays localizable. The text must
   REINFORCE the content (owner, Nov 27, 2026, on the published Ep1):
   key terms appear on screen at their first spoken mention with a short
   plain gloss (e.g. sRGB, repeated when the narration returns to it),
   headers state the beat's subject in plain language, and no
   blueprint/planning vocabulary ever reaches the screen ("Cold open",
   "The promise" shipped in Ep1 and had to come out). Chips carry terms
   and concept lines a viewer can learn from, not echoes of narration
   jokes, and they stay up long enough to read (Ep1: headers 3.6 s,
   chips 5.8 s). Sub-section titles (owner, Nov 27, 2026): the on-screen
   title shown when a sub-section starts is the manuscript's own
   sub-section name (see series-episode-map.md for each episode's list)
   — that is the naming source of truth, not an invented title; beats
   that open/close an episode or continue a sub-section carry a plain
   content title. Exception (owner ruling, Nov 27, 2026): a manuscript
   name that reads as meaningless to a viewer does NOT go on screen,
   however faithful it is — Ep1 beat 3's sub-section "Real World
   Application" was taken out for exactly this reason, and that beat
   now opens with no header at all. Manuscript names remain the default
   source; this is a viewer-meaning check on top of them, not a licence
   to invent titles. The same names are used as the YouTube chapter titles,
   with chapter timestamps generated from the build's segment durations
   ("0:00 Intro" for the intro card, then one chapter per beat).
5. Portrait: text appears as TITLES (episode title briefly, a title per beat),
   NOT a persistent panel; the visual fills the frame once the title is gone.
   AMENDED (owner, Nov 28, 2026 — see the dated note below): in PORTRAIT
   only, the subsection/beat title itself now PERSISTS for the whole
   subsection instead of fading after ~3 s. No persistent panel/diagram
   was added — only the title banner stays. Landscape is unchanged.
6. Beats over ~25 s get at least two distinct visuals — looping one clip gets
   annoying. Wikipedia/Wikimedia Commons images (the manuscript links many)
   are the first source for stills.
7. NO planning language on screen: never render "Beat N" or similar — headers
   show the topic title only.
8. No presenter/people in generated clips (lip-sync fails). Accurate color
   diagrams are drawn programmatically, never image-generated.
9. Appeal matters (owner, Nov 26, 2026): lean toward the Episode 1 style —
   spectacular, cinematic, futuristic generated scenes that embody the color
   concept (colorist suites, holographic eyes, light laboratories) rather
   than plain or abstract filler. Balance: never more obscure than the
   concept needs — the scene must still SHOW the concept, just beautifully.
   AMENDMENT (owner, Dec 14, 2026 — "You should do this more often", on
   approving the Ep20 proof shot): cinematic footage FIRST. Flat PIL
   diagrams alone read as cheap ("looks like something that was done by
   someone who can't draw", on Ep20's Numbers Fly test). Where a beat's
   subject allows, lead with generated cinematic footage in the Ep1
   register (dark suite, photographic, concept-true, no people, no
   readable text), with programmatic overlays carrying the information;
   reserve pure diagrams for genuinely diagrammatic subjects (structs,
   matrices, curves, formulas, comparison tables). Ep20 beat 1 is the
   reference implementation (grading suite, landscape dissolving into a
   digit-stream, re-forming on a reference display; tag/dial overlays);
   Numbers Fly's token diagram is superseded.
10. Programmatic diagram clips render at 30 fps. (The old 15 fps renders,
    upconverted by frame duplication, made Ep7 beat 1's travelling pulse
    judder visibly; Ep7 was re-rendered at 30 fps Nov 26, 2026. Episodes
    3, 5, 8, 9, 13, 14, 16, 17 share the 15 fps pattern in make_clips.py —
    bump them if those episodes are re-rendered.)
11. Capitalization (Nov 26, 2026): on-screen text uses sentence case —
    first word and proper nouns capitalized; canonical technical casing
    (sRGB, Rec.709) preserved; not all-caps, not all-lowercase.
    EXEMPTION (user ruling, Nov 27, 2026): text that depicts a real
    printed document stays faithful to the original — e.g. Ep8 beat 1's
    ITU document cover masthead ("RECOMMENDATIONS",
    "RADIOCOMMUNICATION SECTOR") keeps its all-caps.
    AMENDMENT (owner, Dec 7, 2026): titles, headers and diagram titles
    use Title Case; sentence case applies to sentence-style
    labels/annotations; canonical forms take a space after "Rec."
    (Rec. 709 / Rec. 2020 / Rec. 2100) and Y′CbCr carries the prime
    (′) in display titles. A series-wide audit
    (files/doc-review/capitalization-audit-series-2026-12-07.md) found
    423 defective strings; corrections were applied to the Ep1–14 and
    Ep20–28 sources on Dec 7, 2026 (Ep15–19 covered by the parallel
    HDR pass). Published-episode re-uploads are HELD by owner decision.
12. No progressive reveal (Nov 26, 2026): information-dense pages (spec
    cards, summaries, diagrams the viewer must read) appear whole from
    the first frame; a highlight may follow the narration, but content
    is never withheld. Animation demonstrates the concept or the page
    is static.
    Ep14 amendment (owner, Nov 28, 2026): the detached white ring()
    highlight is RETIRED across all of Ep14 — it jumped on hard-coded
    schedules inside 10 s clips the build looped against ~35–45 s
    narrations, so it never followed the sound ("that problem is all
    across that episode"). Beat 2 is an owner-directed exception to
    the static-page reading of this standard: an animated derivation
    replaces the ring page (the BT.601 weighted sum builds under the
    channel bars, stacks into the Y′ bar at 0.555, and chroma is
    shown as difference gauges). Beats 3–5 keep complete pages with
    emphasis ON the narrated element (brighten / thicken / warm),
    timed to ASR word onsets; beats 2–5 clips therefore render at
    full padded segment length. Beat 6 is a static final layout —
    its packed→planar cell-flight loop was cut under the owner's
    rule "show the image or dont": an animation that loops without
    adding information gets cut to the still image. Other episodes'
    ring() uses (ep6, ep9, ep11, ep15, ep16, ep17) are untouched by
    this pass.
    Series-wide retirement (owner, Nov 28, 2026): the narration ring
    is now retired in EVERY episode — "the problem with the white
    rectangle is when it doesn't match what the narrator is saying.
    it's sometime ok but more often than not, it's not in sync and
    makes the whole thing confusing. so maybe just get rid of it."
    ring() and its call sites were deleted at the source in ep6, ep9,
    ep11, ep15, ep16 and ep17 (both orientations where present);
    pages render exactly as before minus the rectangle — no
    replacement emphasis, no re-timing. Ep14's on-element emphasis
    (beats 3–5) and animated derivation (beat 2) are NOT the
    rectangle and are unaffected. Timing windows that also drive
    real demos (ep6's marker sweeps and bit-depth/gamma states,
    ep15's transfer-curve marker, ep16's PQ marker and metadata
    playhead, ep17's blend/merge timing) were kept — only the ring
    selection and drawing were removed.
13. Panel masthead (owner ruling, Nov 27, 2026): the small orange
    masthead at the top of the diagram panels reads the SHOW name —
    "COLOR, HUES, AND OTHER SORCERY". It previously read "COLOR
    SCIENCE FOR COMPUTER GRAPHICS", the parked book's title; the book
    title must not appear on screen. Replaced at the source in the 10
    episodes whose panels.py draw it (Ep1, 3, 4, 5, 6, 7, 8, 9, 11,
    17); Ep8's faithful ITU document cover (item 11 exemption) is a
    different element and is untouched.
14. No orange text inside episodes (owner ruling, Nov 29, 2026):
    episode typography is white; orange survives only in the
    logo/cover artwork and intro/outro cards, and in data-colored
    diagram elements/labels. The series orange accent (255, 128, 0)
    must not be used as a text fill in panels, clips, headers or
    overlays — mastheads, headings, annotations, footers and readouts
    are white (255, 255, 255). Orange diagram elements (curves,
    markers, accent bars/rules, color bars) are unchanged, and a
    label whose color matches the data element it annotates keeps
    that color. Applied to Ep1–4 and Ep7–17 on Nov 29, 2026 (ACC_TXT
    pattern at text call sites); Ep5 and Ep6 follow in a separate
    pass because other work was editing those episodes at the time.
15. The spectral locus stands alone (owner ruling, Nov 29, 2026;
    terminology restated precisely Dec 6, 2026): when the spectral
    locus (the curved boundary of the chromaticity diagram) is the
    subject of a beat, NO gamut triangle is drawn inside it — "it
    has nothing to do with the spectral locus and it's confusing".
    Triangles belong to gamut discussion (Ep5 beats 2 and 5 keep
    theirs). A narration sentence may still NAME gamuts as a
    transition while the diagram holds the frame; the ban is on
    drawing the triangle. Caught on Ep5 beat 3 (landscape clip +
    portrait panel both drew the sRGB triangle over the diagram)
    within minutes of its first launch — the episode was taken down
    and the triangle removed at the source the same day. Series
    check at the time: Ep4 beat 3 traces the locus with no triangle,
    and Ep8 only draws triangles where gamuts are the subject —
    both clear.
    TERMINOLOGY (owner correction, Dec 6, 2026): the diagram is the
    CIE chromaticity diagram; the spectral locus is ONLY its curved
    boundary — the monochromatic points; the straight edge is the
    line of purples. Never call the whole diagram (the filled
    shoehorn) "the spectral locus" in narration, on-screen text or
    titles. Ep5 beat 3 originally did exactly that and was
    restructured Dec 6, 2026 (beat retitled "The chromaticity
    diagram", narration rewritten, republish pending) — the
    owner's restructure direction overrides the manuscript-name
    rule for that beat, since the manuscript's section is itself
    titled "Spectral Locus" (flagged for the owner's separate Doc
    decision; the Doc is not edited on this point).
16. Portrait banner text fits inside safe margins (owner flag,
    Nov 29, 2026): portrait titles/mastheads must keep their ink
    within x 72..648 of the 720-wide frame (≥10% side margins),
    shrunk to fit at the renderer — never drawn edge-to-edge. The
    files did not overflow the frame; social players scale the
    720×1280 video to fill taller phone screens and crop ~9% off
    each side, so ink near the edges reads as clipped (Ep5's beat
    titles ran to x=694 and its masthead started at x=36). One
    fit mechanism at the renderer (Ep5: panels.py base() _fit +
    SAFE_X/SAFE_W), no per-title hacks. Series audit (Nov 29,
    2026, report only): no other episode's portrait title hard-clips
    its frame; the centred make_header episodes (Ep10, 12–16) keep
    ≥70 px margins and the fit-to-620 overlay episodes (Ep1–3) keep
    ≥50 px — Ep1's three long headers sit at 53–62 px margins and
    Ep4's "LMS at work — chromatic adaptation" header at 48 px,
    the closest to the crop zone after Ep5.
17. CAPITALIZATION (owner, Dec 7, 2026 — "A lot of the text looks
    unprofessional because it's not well capitalized"): ALL
    on-screen text must be properly capitalized. Title Case for
    titles, headers and diagram titles; proper sentence case for
    sentence-style labels and annotations (capital first word;
    canonical forms for proper nouns and acronyms / standard
    names — HDR10, HDR10+, Dolby Vision, PQ, HLG, Rec. 2020,
    ST 2084). Pure data labels (numbers, "120 nits", axis ticks,
    formulas) are unaffected. Applied to Ep15–19 in the Dec 7,
    2026 fix pass; whether published Ep1–14 get the same sweep is
    the owner's separate call.
18. SEQUENTIAL ANNOTATIONS AT ONE ANCHOR MUST NOT OVERLAP
    (diagnosed Dec 7, 2026): when two on-screen lines take turns
    at the same position, the earlier line's draw window must
    END where the next line's begins. Ep18's beat-3 diagram
    broke this twice ("The description is true." was drawn
    A[4]<=t<A[6] while its successor drew from A[5]; the closing
    pair stacked with open-ended t>= windows), and Ep18's
    portrait beat 2 drew its phase-3 header over the previous
    one from A[9] — the lines rendered on top of each other,
    which is what the owner spotted at ~3:18–3:20 of the staged
    Ep18 (he read them as overlapping captions). All three
    spots fixed at the source Dec 7, 2026 and frame-verified.
    (The Ep15–19 finals' embedded mov_text streams were
    separately verified cue-identical to the Studio SRTs with
    zero timing overlaps — the mux path is clean and no
    upload-copy change is needed.)

## Platform safe zones

- LinkedIn (Dec 10, 2026): the mobile full-screen video feed cover-fits
  9:16 to taller phone screens (centre 82% of width visible at 19.5:9,
  80% at 20:9) plus header/right-rail/bottom-text overlays. Feed copies
  use a padded master, FITTED PER EPISODE (owner decision Dec 12, 2026
  — readability first, superseding the fixed 78%): measure the
  episode's widest diagram/text ink, use the largest scale that keeps
  it inside the 80% window (78% is the floor), rendered on a 1080×1920
  canvas (top offset 180 px) with lanczos scaling + a mild unsharp
  pass, CRF 16. Series masters unchanged; full standard in
  publishing/linkedin-plan.md.
- Facebook Reels (Dec 10, 2026): same cover-fit clipping, confirmed by
  the owner's screenshot of the Ep8 Reel. Measured on that screenshot
  (fiducial: the beat header's orange underline, 92 px wide in the
  source, 171 px on screen): in the Page view ~90% of the width
  survives (source window ≈ x 36–684); the full-screen feed worst case
  is the same 80–82% as LinkedIn. The SAME padded master (78%, centred,
  120 px top offset) therefore serves both platforms — verified on a
  padded Ep8 copy (title, pipeline boxes and sampling diagram fully
  visible under both the 90% and 80% windows). Facebook difference: its
  caption block (Page name + caption) overlays the video from ~79.5%
  of frame height, lower than LinkedIn's — burned captions (bottom
  edge 67% padded) clear it, but diagram-internal bottom lines
  (Ep12 warning line, Ep14 spec block, Ep15 PQ line) land at 79–86%
  padded and can sit behind that block; a deeper-lift FB variant
  (75% scale, 30 px top offset, content ends at 77%) exists if wanted.

## Content rules

- NEVER name Framestore or Maxime Masse. The approved wording is "the head of
  lookdev at the VFX studio I was working at".
- CRT wording, verbatim in substance: "excellent / near-perfect blacks" (not
  "perfect blacks"), "limited max resolution" (not "low resolution").
- Verified figures: Adobe RGB (1998) green primary is (0.21, 0.71). Gamut
  coverage set (CIE 1931): Rec.709 = 35.9%, DCI-P3 = 53.6%, Rec.2020 = 75.8%.
  (77.6% is Adobe Wide Gamut RGB's share of CIELAB — a different metric; do
  not mix the two sets.)
- Stick to what the manuscript supports; do not pad thin sections. Known thin
  sources are flagged in each episode's manifest.md (Ep13 short by design,
  Ep15 two sentences, Ep16 ACES truncated, Ep17 subtractive-only, Ep12 IPS/VA
  headings empty).
- Open manuscript flags awaiting the owner: Ep2 heading typo "CMKY", Transfer
  Function covered in both Ep5 and Ep6, LUV named in Ep4's title with no
  subsection.
- Ep2 must mention RGB and CMYK by name (owner, Dec 5, 2026 — he wrote
  "CMKY"; CMYK is the correct spelling). Audit Dec 5, 2026: both are already
  in the narration (Ch2 is the RGB model; Ch3 names CMYK in full), the
  on-screen headers ("RGB Color Model", mid-beat "CMYK Color Model", the
  models-lineup chip) and the tags. Any future Ep2 rewrite/re-voice must keep
  both mentions. The episode title names neither (the manuscript heading
  names both); a title change needs new intro cards + re-upload — separate
  owner decision. No video regen was ordered with this ruling.
- Ep3 must say HSV and HSL — HSL named alongside HSV (owner, Dec 5, 2026).
  Audit Dec 5, 2026: HSL is already named in the narration (beats 1, 4, 5, 6),
  the on-screen headers ("HSV / HSL", "HSV / HSL Geometries"), the chapters
  and the tags. Any future Ep3 rewrite/re-voice must keep HSL alongside HSV.
  The episode title names HSV only (the manuscript section is "HSV / HSL");
  a title change needs new intro cards + re-upload — separate owner decision.
  No video regen was ordered with this ruling.
- No front-running later episodes' topics (owner, Dec 5, 2026): an episode
  may introduce its own subject, but must not lean on topics owned by
  later, unshipped episodes — no depth on projectors (Ep26), HDR / Dolby
  Vision (Ep15 / Ep19) or screens (Ep27) before their episodes ship.
  Ground new material in what the series has already covered. (First
  applied Dec 5, 2026: Ep14's yardstick beat was reworked — the
  projector / QLED / Dolby Vision device bars were replaced by the
  sRGB ⊂ P3 ⊂ Rec. 2020 nested-triangles scale.)

- HDR BLOCK FACT-CHECK (Dec 7, 2026): the owner asked for a
  fact-check of the HDR block (he does not know HDR well enough
  to check it himself). Full audit in
  files/doc-review/hdr-block-fact-check-2026-12-07.md: 80 claims
  across Ep15/16/17/18/19 — 72 correct, 7 imprecise, 1 wrong
  (Ep19 beat 1's dual-layer heritage line). The owner approved
  fixing all 8; all 8 were applied Dec 7, 2026 by
  single-sentence splice (details in each episode's
  manifest.md), subtitles regenerated in every language,
  chapters recomputed, and a full capitalization sweep of
  Ep15–19 on-screen text was folded into the same pass
  (standard 17 above). The staged Unlisted uploads of
  Ep15/16/17/18 carry the OLD lines and are replaced after the
  owner's clean rebuild of the five episodes; Ep19 stages
  fresh. The same pass also fixed Ep18's overlapping
  annotation draw windows (standard 18 above).

## Episodes

Folders under `episodes/`, map in `series-episode-map.md`:

**Sections refactor (Dec 20, 2026):** the series is grouped into sections — Color Fundamentals (1–6), SDR (7–14), HDR (15–21), Screens (22–30), Projectors (31–34), Light and Perception (35–43), Optics and Lenses (44–51), Cameras (52–57), Alpha Compositing (58–63), Color in Software (64–69), Image Codecs (70–76; BC6H's home is Image Codecs, cross-listed in the HDR playlist), Video Codecs (77–82), Paint (83–88), Measurement (89–93), Filtering (94–98), Anti-Aliasing (99–103), Convolution (104–108, closing the series). `build-tools/sections.json` is the single source of truth for the order; episode folders are numberless slugs and episode numbers are derived from the flat order there. The series is now **108 episodes** in 17 sections. Decision D (Dec 20, 2026): DCI-P3 (Ep14) closes the SDR section instead of heading HDR — P3 is a gamut, not an HDR format. Decision E (Dec 20, 2026, as corrected the same day): Swapchain (Ep20) is a full HDR-section member. Decision F (Dec 20, 2026): Ep21 SPLIT into Episode A "What is HDR Color Data?" (closes HDR at Ep21) and Episode B "What is OpenEXR?" (Image Codecs, Ep66, immediately before BC6H) — both produced Dec 20, 2026 in the split pass. Decision H (Dec 20, 2026): the Codecs section split into Image Codecs and Video Codecs. FINAL ORDER (Dec 20, 2026, evening; plan of record: doc-review/optics-light-split-plan-2026-12-20.md): Light/Optics/Perception SPLIT — Displays and Projectors slide up to Ep22–24; a new Photography and Cameras section (Ep25–33) takes Reflection, Refraction, Diffraction, Interference, Polarization, the produced Optics and Lenses (Ep30), Exposure, F-Number and White Balance; Light and Perception + Rainbow move to the END as the closing Light section (Ep85–88, with new Scattering and Absorption episodes); Alpha Compositing Ep34–39, Color in Software Ep40–45, Paint Ep59–64, Measurement Ep65–69, and Filtering / Anti-Aliasing / Convolution at Ep70–84. Decision R (Dec 20, 2026, late evening): Displays and Projectors EXPANDS — the produced Projectors (Ep23) and Screens surveys stay as survey/intro episodes and seven deep-dives are inserted (DLP 24, 3LCD 25, LCoS 26 after Projectors; Screens → 27; LCD and Mini LED 28, QLED 29, OLED 30, MicroLED and Plasma 31 after Screens); Photography and Cameras gains Shutter Speed (39), ISO (41) and Contrast (42) the same evening (owner amendment) and runs Ep32–43 with Optics and Lenses at Ep37. Scoping plan: doc-review/displays-expansion-plan-2026-12-20.md. Amendments 2–3 (Dec 20, 2026, later the same evening): Display Calibration (Ep34) is added closing Displays and Projectors; a standalone CRT episode (Ep23) opens the technology episodes; Plasma (Ep32) and MicroLED (Ep33) split out of the combined episode — Displays and Projectors is final at Ep22–34 (13 episodes), the series at 101 episodes, Rainbow the finale at Ep101. Dec 21, 2026 (FOUR rulings): (1) CRT moves within Displays and Projectors from Ep23 to Ep27, immediately before Screens — the projector family (Projectors survey Ep23, DLP Ep24, 3LCD Ep25, LCoS Ep26) runs Ep23–26, then CRT Ep27, Screens Ep28; the rest of Displays and Projectors is unchanged (Ep22–34). (2+3) The five phenomena episodes (Reflection, Refraction, Diffraction, Interference, Polarization) leave Photography and Cameras and join the closing Light section, relative order kept, after Light and Perception and before Scattering. (4) A new standalone Optics and Lenses section (Ep35–42) sits between Displays and Projectors and Photography and Cameras — the produced Optics and Lenses survey opens it at Ep35, plus seven new planned episodes (Convex Lens 36, Concave Lens 37, Focal Length 38, Lens Aberration 39, Lens Coating 40, Aspheric Lens 41, Zoom Lens 42; drafts commissioned separately, records only). Photography and Cameras keeps six camera episodes at Ep43–48 (Exposure, Shutter Speed, F-Number, ISO, Contrast, White Balance). Downstream: Alpha Compositing Ep49–54; Color in Software Ep55–60; Image Codecs Ep61–67 (RGBM 65, OpenEXR 66, BC6H 67); Video Codecs Ep68–73 (CICP 73); Paint Ep74–79; Measurement Ep80–84; Filtering Ep85–89; Anti-Aliasing Ep90–94; Convolution Ep95–99; Light Ep100–108 (Light and Perception 100, Reflection 101, Refraction 102, Diffraction 103, Interference 104, Polarization 105, Scattering 106, Absorption 107, Rainbow 108 — finale). Series total: 108 episodes, 16 sections. Scoping plan: doc-review/optics-section-plan-2026-12-21.md.
Dec 21, 2026 (FIFTH ruling — FINAL): the whole Light section moves up to sit immediately after Displays and Projectors, before Optics and Lenses (Light Ep35–43: Light and Perception 35, Reflection 36, Refraction 37, Diffraction 38, Interference 39, Polarization 40, Scattering 41, Absorption 42, Rainbow 43 — Rainbow closes the Light section, no longer the series); "Photography and Cameras" is renamed Cameras (Ep52–57); Optics and Lenses runs Ep44–51; downstream Alpha Compositing Ep58–63, Color in Software Ep64–69, Image Codecs Ep70–76 (RGBM 74, OpenEXR 75, BC6H 76), Video Codecs Ep77–82 (CICP 82), Paint Ep83–88, Measurement Ep89–93, Filtering Ep94–98, Anti-Aliasing Ep99–103, Convolution Ep104–108 — Bilateral Filter (Ep108) closes the series. Series total: 108 episodes, 16 sections.
Dec 21, 2026 (04:46 EST rulings): (1) Displays and Projectors internal reorder — Screens (survey) and CRT move BEFORE the projector family: Display Fundamentals (22), Screens (23), CRT (24), Projectors (25), DLP (26), 3LCD (27), LCoS (28); Ep29–34 unchanged. Screens and Projectors cards regenerated at their new hues (Screens 145.2°, Projectors 60.2°). NOTE: the produced Display Fundamentals narration carries two positional handoffs that this reorder makes false — beat 3's "the next episode goes deep on projectors" (the next episode is now Screens) and beat 4's "the next-but-one episode goes deep on screens" (Screens is now the next episode) — flagged for a future splice, NOT edited. (2) The Light section (Ep35–43) is renamed Light and Perception — name only. Series total unchanged: 108 episodes, 16 sections.
Dec 21, 2026 (04:56 EST ruling — SUPERSEDES the Displays half of the 04:46 EST rulings): "Displays and Projectors" SPLITS into two sections, Screens first. Screens (22–30): Display Fundamentals (22), Screens (23), CRT (24), LCD and Mini LED (25), QLED (26), OLED (27), Plasma (28), MicroLED (29), Display Calibration (30 — closes Screens). Projectors (31–34): Projectors (31), DLP (32), 3LCD (33), LCoS (34 — closes Projectors). Numbers 22–34 preserved as a block; everything from Ep35 on unchanged; the Light and Perception rename stands. Cards regenerated: Screens stays Ep23 (hue 145.2°, unchanged); Projectors is now Ep31 (hue 165.2°). The two flagged Display Fundamentals lines remain false under the split (Projectors is now Ep31; Screens is the next episode) — still flagged, NOT edited. Series total unchanged: 108 episodes, now 17 sections.
Dec 21, 2026 (COLOR-FIRST PASS — owner adopted in the publishing chat Dec 21, 2026, 10:57 EST, "Adopt the color-first order"; implementation confirmed Dec 21, 2026, 18:55 EST): the sections are REORDERED color-first — Alpha Compositing (22–27) and Color in Software (28–33) move up immediately after HDR; Paint (34–39) and Measurement (40–44) follow; Image Codecs (45–51) and Video Codecs (52–57) form the bridge; Screens (58–66), Projectors (67–70), Light and Perception (71–79), Optics and Lenses (80–87) and Cameras (88–93) move later; Filtering (94–98), Anti-Aliasing (99–103) and Convolution (104–108) are unchanged. Episodes 1–21 keep their numbers; internal order inside sections is unchanged. Cards regenerated for all movers at the new numbers' golden-angle hues. Spoken cross-reference audit: doc-review/color-first-xref-audit-2026-12-21.md. Series total unchanged: 108 episodes, 17 sections.

Dec 21, 2026 (CAMERA TRIO + ATLAS PASS — owner ruling in the publishing chat, ~21:33 EST, "Add the camera trio and set up the atlas section"; SETUP ONLY — no drafting, narration or production commissioned): three capture episodes are inserted at the FRONT of Cameras — What is a Bayer Filter? (Ep88), What is Demosaicing? (Ep89), What is Camera RAW? (Ep90) — ahead of the existing six (Exposure 91, Shutter Speed 92, F-Number 93, ISO 94, Contrast 95, White Balance 96); Cameras runs Ep88–96 (9 episodes). Everything after Cameras shifts +3: Filtering 97–101, Anti-Aliasing 102–106, Convolution 107–111. The CORE series is now 111 episodes and still closes with Bilateral Filter (Ep111). A new final section, Color Spaces and Models (Ep112+), is an OPEN-ENDED atlas / living reference — NOT part of the closed core curriculum — opening with 14 starter entries (Ep112–125: CIELAB, CIELUV, OKLab, OKLCH, Munsell Color System, Natural Color System, ICtCp, IPT, CAM16, Adobe RGB, ProPhoto RGB, ACEScg, scRGB, YCoCg), recorded as stubs under a fixed entry template (problem solved; coordinates; primaries / white point / transfer function where relevant; linear vs encoded; where used; conversion pitfalls). Series total: 125 episodes, 18 sections (111 core + 14 atlas stubs, atlas open-ended). Cross-reference audit for the +3 tail shift: doc-review/atlas-shift-xref-audit-2026-12-21.md.
Dec 23, 2026 (BLEND MODES ATLAS PASS — owner ruling in the Color chat, Dec 23, 2026: a section at the end that explains blend modes one at a time for anyone that wants to know about obscure blend modes; SETUP ONLY — no drafting, narration or production commissioned): a SECOND open-ended atlas section, Blend Modes (Ep126+), is appended AFTER Color Spaces and Models — nothing renumbers; the atlases grow by appending at the end. It opens with 20 starter entries (Ep126–145: Dissolve, Darken, Color Burn, Linear Burn, Darker Color, Lighten, Color Dodge, Lighter Color, Vivid Light, Linear Light, Pin Light, Hard Mix, Difference, Exclusion, Subtract, Divide, Hue, Saturation, Color, Luminosity) — one episode per standard editor blend mode NOT already treated elsewhere in the series: Ep26 (What is Additive Blending?) treats Plus / Linear Dodge in depth, and Normal is the over operator itself (Ep24, What is Porter-Duff?) and gets no atlas entry. Multiply, Screen, Overlay, Soft Light and Hard Light — formerly surveyed in Ep26 — are treated in the atlas (entries 147–151), after Ep26's Dec 2026 refocus (owner-approved full package, Color chat) made it a purely additive episode, recorded as stubs under a fixed entry template (the formula; its neutral element; darkens, lightens, or both; separable or non-separable; where editors expose it; behaviour in linear and HDR data). Series total: 145 episodes, 19 sections (111 core + 14 color-spaces atlas stubs + 20 blend-modes atlas stubs, both atlases open-ended).
Dec 23, 2026 (ALPHA-TO-COVERAGE PASS — owner ruling in the Color chat, Dec 23, 2026, 17:07 EST, "Add Alpha-to-Coverage in Anti-Aliasing after MSAA (Convolution and the atlases shift +1)"; SETUP ONLY — no drafting, narration or production commissioned): a NEW episode, What is Alpha-to-Coverage? (Ep105, slug alpha-to-coverage), is inserted in Anti-Aliasing immediately after MSAA (Ep104), so Anti-Aliasing runs Ep102–107 (6 episodes). Everything from old Ep105 onward shifts +1: FXAA (106), TAA (107), Convolution (Ep108–112; Bilateral Filter, Ep112, still closes the CORE series), Color Spaces and Models atlas (Ep113–126), Blend Modes atlas (Ep127–146). The CORE series is now 112 episodes. The calendar stays keyed by POSITION: every episode from old Ep105 onward takes the next weekly Wednesday slot (Bilateral Filter lands Wed Dec 6, 2028; the last Blend Modes slot becomes Wed Aug 1, 2029). Series total: 146 episodes, 19 sections (112 core + 14 color-spaces atlas stubs + 20 blend-modes atlas stubs, both atlases open-ended). Cross-reference audit for the +1 tail shift: doc-review/a2c-shift-xref-audit-2026-12-23.md.
Dec 23, 2026 (BLEND MODES ATLAS APPEND PASS — owner ruling in the Color chat, Dec 23, 2026, 18:07 EST, approving the full Ep26 package with Option 1 of doc-review/ep26-retitle-and-opening-proposal-2026-12-23.md §3.3; SETUP ONLY — no drafting, narration or production commissioned): five entries are appended at the END of the Blend Modes atlas — What is Multiply? (Ep147), What is Screen? (Ep148), What is Overlay? (Ep149), What is Soft Light? (Ep150), What is Hard Light? (Ep151) — the five modes formerly surveyed in Ep26, moved here because Ep26's refocus made it a purely additive episode (What is Additive Blending?). Nothing renumbers; the atlases grow by appending at the end. The calendar stays keyed by POSITION: the five take the next weekly Wednesday slots after Wed Aug 1, 2029 (Wed Aug 8, Aug 15, Aug 22, Aug 29 and Sep 5, 2029). Series total: 151 episodes, 19 sections (112 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs, both atlases open-ended).
Dec 24, 2026 (ORDER-INDEPENDENT TRANSPARENCY INSERT PASS — owner ruling in the Color chat, Dec 24, 2026, 13:37 EST, "After Premultiplied Alpha, before Additive Blending"; SETUP ONLY — no drafting, narration or production commissioned): a NEW episode, What is Order-Independent Transparency? (Ep26, slug order-independent-transparency), is inserted in Alpha Compositing immediately after Premultiplied Alpha (Ep25), so Alpha Compositing runs Ep22–28 (7 episodes). Everything from old Ep26 onward shifts +1: Additive Blending (27), Linear vs Gamma Blending (28), Color in Software (Ep29–34), Paint (Ep35–40), Measurement (Ep41–45), Image Codecs (Ep46–52; RGBM 50, OpenEXR 51, BC6H 52), Video Codecs (Ep53–58; CICP 58), Screens (Ep59–67), Projectors (Ep68–71), Light and Perception (Ep72–80), Optics and Lenses (Ep81–88), Cameras (Ep89–97), Filtering (Ep98–102), Anti-Aliasing (Ep103–108; MSAA 105, Alpha-to-Coverage 106, FXAA 107, TAA 108), Convolution (Ep109–113; Bilateral Filter, Ep113, still closes the CORE series), Color Spaces and Models atlas (Ep114–127), Blend Modes atlas (Ep128–152). The CORE series is now 113 episodes. The calendar stays keyed by POSITION: every episode from old Ep26 onward takes the next weekly Wednesday slot (Bilateral Filter lands Wed Dec 13, 2028; the last Color Spaces slot becomes Wed Mar 21, 2029; Blend Modes run Wed Mar 28 – Wed Sep 12, 2029). Series total: 152 episodes, 19 sections (113 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs, both atlases open-ended). Cross-reference audit for the +1 tail shift: doc-review/oit-insert-xref-audit-2026-12-24.md.
Dec 24, 2026 (SCREEN-DOOR TRANSPARENCY INSERT PASS + LINEAR VS GAMMA BLENDING REPOSITION — owner rulings in the Color chat, Dec 24, 2026: 23:42 EST, "In Alpha, after OIT", and 23:44 EST, Linear vs Gamma Blending moves to before Premultiplied Alpha; SETUP ONLY — no drafting, narration or production commissioned): a NEW episode, What is Screen-Door Transparency? (Ep28, slug screen-door-transparency), is inserted in Alpha Compositing immediately after Order-Independent Transparency (Ep27), and Linear vs Gamma Blending is REPOSITIONED within the section from its last slot to Ep25, immediately after Porter-Duff — so Alpha Compositing runs Ep22–29 (8 episodes): Alpha (22), Painter's Algorithm (23), Porter-Duff (24), Linear vs Gamma Blending (25), Premultiplied Alpha (26), Order-Independent Transparency (27), Screen-Door Transparency (28), Additive Blending (29, now the section finale). Everything after Alpha Compositing shifts +1 for the insert (the Linear move is inside the section and does not touch the tail): Color in Software (Ep30–35), Paint (Ep36–41), Measurement (Ep42–46), Image Codecs (Ep47–53; RGBM 51, OpenEXR 52, BC6H 53), Video Codecs (Ep54–59; CICP 59), Screens (Ep60–68), Projectors (Ep69–72), Light and Perception (Ep73–81), Optics and Lenses (Ep82–89), Cameras (Ep90–98), Filtering (Ep99–103), Anti-Aliasing (Ep104–109; MSAA 106, Alpha-to-Coverage 107, FXAA 108, TAA 109), Convolution (Ep110–114; Bilateral Filter, Ep114, still closes the CORE series), Color Spaces and Models atlas (Ep115–128), Blend Modes atlas (Ep129–153). The CORE series is now 114 episodes. The calendar stays keyed by POSITION: every episode from old Ep29 onward takes the next weekly Wednesday slot (Bilateral Filter lands Wed Dec 20, 2028; the last Color Spaces slot becomes Wed Mar 28, 2029; Blend Modes run Wed Apr 4 – Wed Sep 19, 2029). Series total: 153 episodes, 19 sections (114 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs, both atlases open-ended). Cross-reference audit for the insert + reposition: doc-review/screen-door-insert-xref-audit-2026-12-24.md.
Dec 25, 2026 (SCREEN-DOOR TRANSPARENCY PRODUCTION — owner commission via the publishing chat, Dec 25, 2026, "We need screen door to do final alpha review"; produced in full on the VM, mirroring the Ep27 OIT production): What is Screen-Door Transparency? (Ep28, slug screen-door-transparency) is PRODUCED AND BUILT. Script 4 beats (Keep or Discard · From Stipple to Hash · The Price Is Noise · Where It Lives), narration-only **518 words** (141/123/134/120) counted BEFORE recording, inside the length standard. Claim audit BEFORE recording: doc-review/ep28-screen-door-claim-audit-2026-12-25.md — **19 claims, 19 correct** after draft-time corrections (Wyman & McGuire I3D 2017 and Enderton et al. I3D 2010 read in full; the stochastic one-pass claim fenced to the basic form; temporal accumulation claimed only for stochastic forms; no inventor named). Rueful Umbrella whole-beat takes; TAIL_PAD {1: 0.18, 2: 0.18, 3: 0.35, 4: 0.50}. Visuals: a real screen-door pass computed at 640×360 (8×8 Bayer thresholds (rank+0.5)/64, decorrelated variants per layer, real depth buffer) — pixel-verified at prep: kept fractions EXACTLY 0.2500/0.5000/0.7500 at alpha 0.25/0.50/0.75, opposite submission orders 0 differing pixels, stochastic accumulation error 0.5000 → 0.0497 over 1→64 frames. Finals in episodes/screen-door-transparency/out/: landscape-with-intro-outro **257.47 s** (4:17), portrait **257.53 s**, 8 subtitle streams each (cues en 71, fr 67, es 62, it 62, pt-br 65, pt-pt 65, zh 47, pa 55), full decode clean, join self-checks OK. Cards frame-verified: landscape "Episode 28", portrait title-only, hue 112.7°. Chapters 0:10 / 1:15 / 2:13 / 3:15. Staging package at publishing/staging/alpha-section/ep28-screen-door-transparency/ (final cmp-verified, thumbnail, description with Previous = Ep27 OIT / Next = Ep29 Additive, 16 subtitle files, notes.md) — **NOT UPLOADED**; it rides with the combined Alpha restage after the owner's final Alpha review. Portrait CRF-26 preview (15.2 MB) at episodes/screen-door-transparency/out/preview-ep28-portrait-crf26.mp4. With Ep28, all eight Alpha episodes (22–29) exist as finished cuts for the review.
Dec 25, 2026 (APPENDIX RESTRUCTURE PASS — owner rulings in the Color chat, Dec 24, 2026: Software appendix 23:52–23:54 EST; Light and Perception after Alpha 23:54 EST; Optics after Light 23:55 EST; Cameras after Optics 23:55 EST; Screens after Cameras 23:55 EST; Projectors after Screens 23:55 EST; SETUP ONLY — no drafting, narration or production commissioned): five sections move up directly behind Alpha Compositing — Light and Perception (Ep30–38), Optics and Lenses (Ep39–46), Cameras (Ep47–55), Screens (Ep56–64), Projectors (Ep65–68) — with their internal order unchanged, and Color in Software leaves the core to become a 14-episode APPENDIX at the very end of the series (Ep148–161, after the Blend Modes atlas): What is a Working Color Space? (148), What is a Scene-Referred Color Space? (149), What is a Color Pipeline? (150), SDR/HDR pairs for DaVinci Resolve (151–152), Blender (153–154), Unreal Engine (155–156), Unity (157–158) and Substance Painter (159–160), and What is OpenColorIO? (161) — the existing produced episode moved here as the finale. Thirteen new stub folders were created (setup only); the produced davinci-resolve-color / blender-color / unreal-engine-color episodes are the source material for their SDR/HDR split pairs and their folders stay untouched on disk. Paint (Ep69–74), Measurement (Ep75–79), Image Codecs (Ep80–86; RGBM 84, OpenEXR 85, BC6H 86), Video Codecs (Ep87–92; CICP 92), Filtering (Ep93–97), Anti-Aliasing (Ep98–103; MSAA 100, Alpha-to-Coverage 101, FXAA 102, TAA 103) and Convolution (Ep104–108; Bilateral Filter, Ep108, still closes the CORE series) keep their relative order behind the moved block; the Color Spaces and Models atlas takes Ep109–122 and the Blend Modes atlas Ep123–147. The CORE series is now 108 episodes. ACES (aces) and ICC Profiles (icc-profiles) are DISPLACED — AWAITING OWNER RULING: neither is in the new structure; their folders and all production stay untouched on disk and nothing is deleted. The calendar stays keyed by POSITION: every episode from old Ep30 onward takes the next weekly Wednesday slot (Bilateral Filter lands Wed Nov 8, 2028; the last Color Spaces slot becomes Wed Feb 14, 2029; Blend Modes run Wed Feb 21 – Wed Aug 8, 2029; the Color in Software appendix runs Wed Aug 15 – Wed Nov 14, 2029). Series total: 161 episodes, 19 sections (108 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs + 14 software appendix episodes; the atlases and the appendix are open-ended). Cross-reference audit for the restructure: doc-review/appendix-restructure-xref-audit-2026-12-25.md.
Dec 25, 2026 (LIGHT AND PERCEPTION TAIL BUILDS — owner, Color chat, Dec 25, 2026: "Light and perception section is next"; VM builds, relaunch 2 after two predecessor agents died in daemon restarts): **Scattering (Ep36) BUILT on the VM** — plain 317.30 s landscape / 317.33 s portrait; with-intro 327.30 / 327.33 s; with-intro-outro **334.33 / 334.33 s**; 8 subtitle tracks embedded in every joined cut; all cuts decode clean end-to-end; intro card frame-checked in the rendered landscape final ("Episode 36 / What is Scattering?"). Finals collected into files/out/; portrait CRF-26 preview (10.4 MB) at episodes/scattering/out/preview-ep36-portrait-crf26.mp4. (Build history: build_umbrella + make_subtitles completed in one run; a daemon restart killed join_umbrella mid-join, the partial landscape with-intro-outro was discarded, and join_umbrella was re-run clean — its own duration checks passed on all four joins.) **Absorption (Ep37) BUILT on the VM** in the same run — plain 341.50 s landscape / 341.60 s portrait; with-intro 351.50 / 351.60 s; with-intro-outro **358.53 / 358.63 s**; 8 subtitle tracks in every joined cut; all cuts decode clean; intro card frame-checked in the rendered landscape final ("Episode 37 / What is Absorption?"); finals collected into files/out/; portrait CRF-26 preview (10.5 MB) at episodes/absorption/out/preview-ep37-portrait-crf26.mp4. (First attempt OOM-killed — ffmpeg SIGKILL on the beat-4 landscape segment encode under concurrent VM memory pressure; the single sanctioned retry ran clean end-to-end.) **Rainbow (Ep38) BUILT on the VM** in the same run, completing the Light and Perception section — plain 300.43 s landscape / 300.50 s portrait; with-intro 310.43 / 310.50 s; with-intro-outro **317.43 / 317.53 s**; 8 subtitle tracks in every joined cut; all cuts decode clean; intro card frame-checked in the rendered landscape final ("Episode 38 / What is a Rainbow?"); finals collected into files/out/; portrait CRF-26 preview (12.4 MB) at episodes/rainbow/out/preview-ep38-portrait-crf26.mp4. (Clean first attempt, no OOM.) Progress checkpoint: hidden_files/light-builds-progress-2026-12-25.md — all three tail episodes DONE.
Dec 26, 2026 (LIGHT AND PERCEPTION TAIL — pt-PT MASTER REBUILDS — owner decision, Color chat, Dec 26, 2026: "Rebuild the three masters with the corrected pt-PT embedded"): the Dec 26 pt-PT source fix (genuine PT_PT tables written into the three episodes' make_subtitles.py — they had aliased PT_PT = PT_BR — subtitles regenerated, package SRTs refreshed, live YouTube pt-PT tracks swapped separately by the publishing chat) left the built masters' EMBEDDED pt-PT streams carrying the duplicated pt-BR text. All three masters are now REBUILT so the embedded pt-PT stream is the corrected European Portuguese. Method: subtitle embedding lives only in join_umbrella.py (it muxes subtitles/*.srt into the joined cuts; the plain cuts carry no subtitle streams — probed), and narration/audio/timings/clips/cards were unchanged, so the rebuild re-ran join_umbrella.py only, serially, one episode at a time; the plain cuts remain byte-identical to the Dec 25 build. **Scattering (Ep36)**: first join attempt OOM-killed ~7 s into the landscape with-intro-outro normalize encode (coincided with a runtime restart spike; the final itself was untouched, temp stub cleaned), second attempt clean — with-intro-outro **334.33 / 334.33 s**. **Absorption (Ep37)**: clean first attempt — **358.53 / 358.63 s**. **Rainbow (Ep38)**: clean first attempt — **317.43 / 317.53 s**. All three: 8 subtitle streams in every joined cut, full decode clean end-to-end, embedded pt-PT extracted from BOTH orientations and verified text-identical to the corrected episode pt-PT SRT and different from the embedded pt-BR (pre-rebuild baseline was identical — the defect). New finals collected into files/out/; the three staging packages' video copies replaced (cmp byte-identical). Pre-rebuild finals backed up to hidden_files/light-ptpt-rebuild-backup-2026-12-26/ (all 18 finals sha256-verified before the first overwrite). Checkpoint: hidden_files/light-ptpt-rebuild-progress-2026-12-26.md.

Dec 26, 2026 (LIGHT SECTION SPLIT PASS — owner approved the recommended package of doc-review/light-section-split-proposal-2026-12-26.md, Color chat, Dec 26, 2026: the Light and Perception episodes run ~6 minutes, way above the limit, with two topics squeezed into several of them — "can you just split them in half?"; RECORDS ONLY — no drafting, narration or production commissioned in this pass): Light and Perception expands 9 → 13 episodes (Ep30–42). Reflection (Ep31) SPLITS — beats 1–2 stay as What is Reflection?, beats 3–4 become What is the Fresnel Effect? (Ep32, NEW stub, slug fresnel-effect; 413 inherited narration words, est. ~3:04; Beat 4's Refraction handoff verified still true). Refraction (Ep33) SPLITS THREE WAYS — beats 1–2 stay; beat 3 becomes What is Dispersion? (Ep34, NEW stub, slug dispersion; 203 words, est. ~1:43; the inherited beat needs a whole-beat re-record for a self-standing opening) and beat 4 becomes What is Total Internal Reflection? (Ep35, NEW stub, slug total-internal-reflection; 206 words, est. ~1:50; opens cleanly standalone). Interference (Ep37) SPLITS — beats 1–2 stay as What is Interference?, beats 3–4 become What is Thin-Film Interference? (Ep38, NEW stub, slug thin-film-interference; 405 words, est. ~3:15). Four stub folders created (setup only). Diffraction (Ep36), Polarization (Ep39), Scattering (Ep40), Absorption (Ep41) and Rainbow (Ep42) keep their content and renumber. Scattering and Rainbow trims to the 5:00 ceiling (~120 and ~50 words) are PENDING PRODUCTION WORK recorded in the split proposal — NOT done in this pass. Everything from old Ep39 (Optics and Lenses) onward shifts +4: Optics and Lenses (Ep43–50), Cameras (Ep51–59), Screens (Ep60–68), Projectors (Ep69–72), Paint (Ep73–78), Measurement (Ep79–83), Image Codecs (Ep84–90; RGBM 88, OpenEXR 89, BC6H 90), Video Codecs (Ep91–96; CICP 96), Filtering (Ep97–101), Anti-Aliasing (Ep102–107; MSAA 104, Alpha-to-Coverage 105, FXAA 106, TAA 107) and Convolution (Ep108–112; Bilateral Filter, Ep112, still closes the CORE series, now 112 episodes); the Color Spaces and Models atlas takes Ep113–126, the Blend Modes atlas Ep127–151, and the Color in Software appendix Ep152–165, still closing with What is OpenColorIO? (Ep165). ACES (aces) and ICC Profiles (icc-profiles) remain DISPLACED — AWAITING OWNER RULING, unchanged by this pass. The calendar stays keyed by POSITION: every episode from old Ep39 onward takes a Wednesday slot four weeks later (Bilateral Filter lands Wed Dec 6, 2028; the last Color Spaces slot becomes Wed Mar 14, 2029; Blend Modes run Wed Mar 21 – Sep 5, 2029; the Color in Software appendix runs Wed Sep 12 – Dec 12, 2029). Series total: 165 episodes, 19 sections (112 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs + 14 software appendix episodes; the atlases and the appendix are open-ended). Cross-reference audit for the split: doc-review/light-split-xref-audit-2026-12-26.md (24 spoken numbered mentions in 16 episodes still falsified — three of them now point at the Fresnel Effect episode, which inherited their referent; three "Episode One Hundred Two" citations HEALED — Aliasing is Ep102 again; two seam repairs owed at split production). The staged Light and Perception YouTube playlist (Dec 26, 2026) is superseded by the split and will be withdrawn/re-staged after split production — noted in its STAGED.md; the live Facebook TOC post was NOT re-mirrored in this pass (record only). CARD RULING (owner, Dec 26, 2026, mid-pass, verbatim): "We don't need the number printed on the card" — cards carry no episode number; the global number appears only at publish and in the TOC. Effect on this pass: the +4 intro-card regeneration was STOPPED mid-pass — 52 of the 74 number-changed card sets had already been regenerated carrying their new numbers (files left as they are, harmless; NO finals were rebuilt for card reasons) and the remaining 22 were not regenerated. build-tools/make_intro_cards.py now ignores the per-episode EP_LABEL and renders title-only cards for every episode (both orientations), and every per-episode build_umbrella.py / build.py EP_LABEL has been blanked to "" (79 files carried a number; 49 were already blank). Hue derivation is UNCHANGED — still keyed to the episode's global position — flagged as a noted sub-decision for the owner, not changed in this pass.

Dec 26, 2026 (MITCHELL-LANCZOS INSERT PASS — owner ruling in the Color chat, Dec 26, 2026, 11:12 EST: the owner flagged Lanczos, then Mitchell, as missing from Filtering — "Add both after Anisotropic and produce them in full"; RECORDS ONLY in this pass — full production of both episodes is commissioned and dispatched separately): TWO new episodes are INSERTED at the END of Filtering, immediately after Anisotropic Filtering (Ep101): What is Mitchell Filtering? (Ep102, NEW stub, slug mitchell-filtering) and What is Lanczos Resampling? (Ep103, NEW stub, slug lanczos-resampling). Filtering now runs Ep97–103 (7 episodes). Everything from Anti-Aliasing onward shifts +2: Anti-Aliasing (Ep104–109; MSAA 106, Alpha-to-Coverage 107, FXAA 108, TAA 109), Convolution (Ep110–114; Bilateral Filter, Ep114, still closes the CORE series, now 114 episodes), Color Spaces and Models atlas (Ep115–128), Blend Modes atlas (Ep129–153) and the Color in Software appendix (Ep154–167), still closing with What is OpenColorIO? (Ep167). ACES (aces) and ICC Profiles (icc-profiles) remain DISPLACED — AWAITING OWNER RULING, unchanged by this pass. RELEASE CALENDAR SUPERSEDED the same day — owner ruling (Color chat, Dec 26, 2026, 11:18 EST): "Ignore release calendar we re gonna change strategy and post sections" — the weekly Wednesday position-keyed cadence is abandoned and publishing/release-calendar.md is marked SUPERSEDED/IGNORED at the top; it was NOT updated for this shift (no dates recomputed), and its dates no longer govern anything. The release strategy changes to posting by sections; details to come from the owner. Series total: 167 episodes, 19 sections (114 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs + 14 software appendix episodes; the atlases and the appendix are open-ended). NO cards regenerated (Dec 26, 2026 card ruling: cards are title-only; the global number appears only at publish and in the TOC). The TOC record (publishing/toc-post-sections-draft-2026-12-20.md) carries the 167-episode order; the live Facebook TOC post still shows 165 and was NOT re-mirrored in this pass (separate owner go). Cross-reference audit for the insert: doc-review/mitchell-lanczos-insert-xref-audit-2026-12-26.md — 3 spoken numbered mentions falsified (the three "Episode One Hundred Two" citations of Aliasing, in Supersampling, MSAA and TAA — healed by this morning's Light split, un-healed by this shift) and 1 seam item (Anisotropic Filtering's beat-4 five-filter summation and section close; repair owed at production, whole-beat re-record if the owner rules). Narration untouched.

Dec 26, 2026 (OPTICS SPLIT PASS — owner approved the recommended mix of doc-review/optics-trim-proposals-2026-12-26.md, Color chat, Dec 26, 2026, 14:24 EST: "Go with the recommended mix — series to 169"; RECORDS ONLY in this pass — the split and trim production is commissioned and dispatched separately): TWO episodes in Optics and Lenses SPLIT. What is a Convex Lens? (Ep44) keeps beats 1–2; its beats 3–4 become What is a Real Image? (Ep45, NEW stub, slug real-image; 392 inherited narration words, est. ~2:49). What is Focal Length? (Ep47) keeps beats 1–2; its beats 3–4 become What is Angle of View? (Ep48, NEW stub, slug angle-of-view; 394 inherited narration words, est. ~3:04). Optics and Lenses now runs Ep43–52 (10 episodes): Optics and Lenses (43), Convex Lens (44), Real Image (45), Concave Lens (46), Focal Length (47), Angle of View (48), Lens Aberration (49), Lens Coating (50), Aspheric Lens (51), Zoom Lens (52). The other five Optics episodes (Concave Lens, Lens Aberration, Lens Coating, Aspheric Lens, Zoom Lens) are TRIMMED to the length standard in the parallel production (to 636/642/642/632/634 words per the proposal) — no structural change for them here. Everything from old Ep51 (Cameras) onward shifts +2: Cameras (Ep53–61), Screens (Ep62–70), Projectors (Ep71–74), Paint (Ep75–80), Measurement (Ep81–85), Image Codecs (Ep86–92; RGBM 90, OpenEXR 91, BC6H 92), Video Codecs (Ep93–98; CICP 98), Filtering (Ep99–105), Anti-Aliasing (Ep106–111; MSAA 108, Alpha-to-Coverage 109, FXAA 110, TAA 111) and Convolution (Ep112–116; Bilateral Filter, Ep116, still closes the CORE series, now 116 episodes); the Color Spaces and Models atlas takes Ep117–130, the Blend Modes atlas Ep131–155, and the Color in Software appendix Ep156–169, still closing with What is OpenColorIO? (Ep169). ACES (aces) and ICC Profiles (icc-profiles) remain DISPLACED — AWAITING OWNER RULING, unchanged by this pass. The release calendar is NOT recomputed in this pass: it stays SUPERSEDED/IGNORED under the owner's Dec 26, 2026 ruling ("Ignore release calendar we re gonna change strategy and post sections"). NO cards regenerated in this pass (Dec 26, 2026 card ruling: cards are title-only; production owns the cards for the nine affected Optics folders at their 169 positions). Series total: 169 episodes, 19 sections (116 core + 14 color-spaces atlas stubs + 25 blend-modes atlas stubs + 14 software appendix episodes; the atlases and the appendix are open-ended). Cross-reference audit for the split: doc-review/optics-split-xref-audit-2026-12-26.md (2 spoken positional lines falsified by the mix — Convex beat 2's and Concave beat 4's "two episodes from now", both repairs already inside the production's planned re-records; 1 seam repair in Focal Length beat 1; 0 numbered citations newly falsified in the +2 tail; a 9-mention stale-number catalogue for the seven Optics scripts with correct 169 values for production). Narration untouched.
Dec 26, 2026 (RETITLE PASS — owner ruling in the Color chat, Dec 26, 2026): Ep35 (slug total-internal-reflection) is RETITLED from "What is Total Internal Reflection?" to "What is the Critical Angle?". TITLE ONLY — the slug, the position (Ep35; Light and Perception 5.6), the content and the narration are unchanged; the episode still teaches total internal reflection, and its single beat's on-screen topic header ("Total Internal Reflection: The Bend That Gives Up") is produced content, not the episode title, and was NOT changed. Records updated: build-tools/sections.json (title + dated history-note amendment), series-episode-map.md (Ep35 entry), the TOC record publishing/toc-post-sections-draft-2026-12-20.md (Ep35 line + header note; the live Facebook TOC post was NOT re-mirrored — record only) and dashboard.html (regenerated). Episode-folder title carriers updated: build_umbrella.py EP_TITLE (the string the card generator reads), script.md H1, the seven translated script H1s (script.es/fr/it/pa/pt-br/pt-pt/zh.md) and the make_subtitles.py header string that generates them, manifest.md H1, source.md H1. Cards regenerated with the current generators: the intro cards (both orientations) carry the new title, title-only, frame-verified from rendered frames; the outro cards were regenerated at the UNCHANGED hue 355.3° (position-keyed; Ep35 did not move) and came out byte-identical to the files they replaced. The replaced cards are backed up at hidden_files/tir-retitle-cards-backup-2026-12-26/ (md5-verified). The regenerated cards and the changed metadata files were pushed to the Mac byte-verified; the episode final must be REBUILT on the Mac (clean_all + build_all for total-internal-reflection only; clips unchanged, no make_clips) to bake the new cards, and the publishing chat retitles/re-stages the staged upload after the rebuild. Series total unchanged: 169 episodes, 19 sections. Narration untouched.
Dec 26, 2026 (RETITLE PASS — owner ruling in the Color chat, Dec 26, 2026, 18:19 EST): Ep38 (slug thin-film-interference) is RETITLED from "What is Thin-Film Interference?" to "What is Iridescence?". TITLE ONLY — the slug, the position (Ep38; Light and Perception 5.9), the content and the narration are unchanged; the episode still teaches thin-film interference (its beat-2 narration already names the phenomenon: "iridescence, color that will not sit still"), and its on-screen chapter headers ("Coatings: Interference Hired to Undo Reflection"; "Structural Color: The Butterfly's Stack of Films") are produced content, not the episode title, and were NOT changed. Records updated: build-tools/sections.json (title + dated history-note amendment), series-episode-map.md (Ep38 entry), the TOC record publishing/toc-post-sections-draft-2026-12-20.md (Ep38 line + header note; the live Facebook TOC post was NOT re-mirrored — record only) and dashboard.html (regenerated). Episode-folder title carriers updated: build_umbrella.py EP_TITLE (the string the card generator reads), script.md H1, the seven translated script H1s (script.es/fr/it/pa/pt-br/pt-pt/zh.md) and the make_subtitles.py header string that generates them, manifest.md H1, source.md H1. Cards regenerated with the current generators: the intro cards (both orientations) carry the new title, title-only, frame-verified from rendered frames; the outro cards were regenerated at the UNCHANGED hue 47.8° (position-keyed; Ep38 did not move) and came out byte-identical to the files they replaced. The replaced cards are backed up at hidden_files/tfi-retitle-cards-backup-2026-12-26/ (md5-verified). The regenerated cards and the changed metadata files were pushed to the Mac byte-verified (16 files, read-back md5 match); the episode final must be REBUILT on the Mac (clean_all + build_all for thin-film-interference only; clips unchanged, no make_clips) to bake the new cards, and the publishing chat retitles/re-stages the staged upload (mJgJN083s4s) after the rebuild. Series total unchanged: 169 episodes, 19 sections. Narration untouched.

Dec 27, 2026 (REFRACTION MERGE PASS — owner ruling in the Color chat, Dec 27, 2026: "Actually, let's combine dispersion and critical angles"; the Refraction family titles and the matched-card instruction are his from the same conversation): TWO changes land together. (1) Ep33 (slug refraction) is RETITLED from "What is Refraction?" to "What is Refraction: Snell's Law?" — TITLE ONLY; the slug, the position (Ep33; Light and Perception 5.4), the content and the narration are unchanged, and the in-flight ladder-rework production already carries the new title in the refraction folder (build_umbrella.py EP_TITLE) and regenerates its cards. (2) What is Dispersion? (old Ep34, slug dispersion) and What is the Critical Angle? (old Ep35, slug total-internal-reflection) MERGE into ONE episode at Ep34: "What is Refraction: Dispersion and Critical Angle?" (NEW slug dispersion-and-critical-angle, folder episodes/dispersion-and-critical-angle/). Dispersion's single beat (215 words, 9 sentences) becomes beat 1 and Critical Angle's single beat (206 words, 13 sentences) becomes beat 2; narration is inherited VERBATIM from both episodes (audio-umbrella takes inherited per beat; timings re-derived into a two-beat timings.json; subtitles regenerated in all 8 tracks from the two episodes' tables). SEAM AUDIT: Critical Angle's beat opens cleanly mid-series ("Bending away from the normal has a limit, and past it, optics changes character") and its close ("Bend light, trap light — that is the toolkit the lens episodes ahead will spend") remains true as the merged episode's exit; Dispersion's closing summation ("But notice what dispersion proves, because the whole series leans on it: white light was never one thing…") reads as a beat-level summation rather than an episode close — a judgment call, left as-is and flagged to the owner; NO seam re-record was made. Visuals inherited: Dispersion's clips including the Dec 27 in-flight 3D lens/doublet rework and smoothed prism finale, and Critical Angle's clips as-is (Dec 26 diamond scene included). Cards generated fresh as a MATCHED PAIR (owner instruction, Dec 27, 2026): title-only, hue keyed to position 34 (217.8°), intro hue == outro hue, frame-verified from the rendered cards. Light and Perception now runs Ep30–41 (12 episodes). Everything from old Ep36 onward shifts −1: Optics and Lenses (Ep42–51), Cameras (Ep52–60), Screens (Ep61–69), Projectors (Ep70–73), Paint (Ep74–79), Measurement (Ep80–84), Image Codecs (Ep85–91; RGBM 89, OpenEXR 90, BC6H 91), Video Codecs (Ep92–97; CICP 97), Filtering (Ep98–104), Anti-Aliasing (Ep105–110; MSAA 107, Alpha-to-Coverage 108, FXAA 109, TAA 110) and Convolution (Ep111–115; Bilateral Filter, Ep115, still closes the CORE series, now 115 episodes); the Color Spaces and Models atlas takes Ep116–129, the Blend Modes atlas Ep130–154, and the Color in Software appendix Ep155–168, still closing with What is OpenColorIO? (Ep168). ACES (aces) and ICC Profiles (icc-profiles) remain DISPLACED — AWAITING OWNER RULING, unchanged by this pass. NO cards regenerated for the renumbered tail (Dec 26, 2026 card ruling: cards are title-only; numbers live only at publish and in the TOC). The two source episode folders (dispersion, total-internal-reflection) stay on disk untouched. Records updated: build-tools/sections.json (retitle + merge + renumber + dated history-note amendment), series-episode-map.md (Ep33/Ep34 entries + −1 renumber with provenance clauses + pass note), the TOC record publishing/toc-post-sections-draft-2026-12-20.md (168 lines; the live Facebook TOC post was NOT re-mirrored — record only) and dashboard.html (regenerated). Backup: hidden_files/pre-refraction-merge-backup-2026-12-27.tar; old→new mapping + spoken-citation overlay: hidden_files/refraction-merge-mapping-2026-12-27.json (every already-flagged falsified citation targeting old Ep36+ drops by 1; NO narration changed). Series total: 168 episodes, 19 sections. Narration untouched except as inherited.
Dec 27, 2026 (ALPHA 25/26 SWAP PASS — owner ruling in the Color chat, Dec 27, 2026, by tap on the option "Swap Ep25 and Ep26 — records and YouTube metadata, no re-records", confirmed by typed message): WITHIN Alpha Compositing, What is Premultiplied Alpha? (slug premultiplied-alpha) and What is Linear vs Gamma Blending? (slug linear-vs-gamma-blending) SWAP positions — Premultiplied Alpha becomes Ep25 and Linear vs Gamma Blending becomes Ep26 — so Porter-Duff's (Ep24) closing line ("That assumption has a name, and it is the next episode: premultiplied alpha") is TRUE. The pre-swap narration audit found no order dependence: Premultiplied's gamma reference points at Episode Eight, and Linear vs Gamma Blending never mentions premultiplied alpha. RECORDS AND METADATA ONLY — no narration re-recorded, no episode rebuilt, no card regenerated, no video re-uploaded. Both episodes are already PUBLIC on YouTube (published Dec 27, 2026: Premultiplied Alpha https://youtu.be/wg1SbPfwngI, Linear vs Gamma Blending https://youtu.be/tAckUpGU2Jk) with title-only cards; their baked card hues, keyed to their old positions, now sit one slot off the position formula (each episode's intro still matches its own outro) — flagged to the owner before the tap and accepted. The YouTube metadata pass (Alpha playlist PLEmdnl-yWLnk and master playlist order, live description headers and Previous/Next chains across Ep24–27, end screens) is dispatched separately from the Color chat. NOT fixed by this swap — both stay on the rulings pile with narration untouched: Porter-Duff's beat-4 Plus line "it comes back two episodes from now" (Additive Blending is Ep29, five episodes later, in both orders) and Premultiplied Alpha's beat-4 close "That is the next episode" (pointing at additive effects, glows and flames — Additive is not next in either order); Linear vs Gamma Blending's section-exit close ("Six episodes ago… where the series goes next: Color in Software") is likewise unchanged and stays on the pile. Nothing else moves; Alpha Compositing still runs Ep22–29. Series total unchanged: 168 episodes, 19 sections. Records updated: build-tools/sections.json (swap + dated history-note amendment), series-episode-map.md (Ep25/Ep26 entries swapped with provenance clauses + pass note), the TOC record publishing/toc-post-sections-draft-2026-12-20.md and the mirror text publishing/toc-post-168-for-mirror.txt (25/26 lines swapped; the LIVE Facebook TOC post still shows the pre-swap order until a re-mirror runs under a separate owner go), publishing/staging/alpha-section/STAGED.md (dated swap section appended) and the four Alpha package description.txt files (Ep24 Next, Ep25/Ep26 headers + chains, Ep27 Previous), and dashboard.html (regenerated). Backup: hidden_files/alpha-25-26-swap-backup-2026-12-27/; mapping + consequences: hidden_files/alpha-25-26-swap-mapping-2026-12-27.json.

| # | Folder | Topic |
|---|--------|-------|
| 1 | intro | Colors are complicated (Intro) |
| 2 | whats-a-color-model | What is a Color Model? RGB and CMYK |
| 3 | hsv | HSV / HSL |
| 4 | lms-pantone-xyz | LMS, Pantone, LUV, XYZ |
| 5 | color-space | What is a Color Space? |
| 6 | dynamic-range | What is Dynamic Range? |
| 7 | sdr | What is SDR? |
| 8 | srgb-texture | What is an sRGB Texture? |
| 9 | lut | What is a LUT? (PRODUCED Dec 3, 2026 — finals 307.37 s landscape / 307.43 s portrait, 8 subtitle streams, −15.93/−15.95 LUFS; joins bed-carried — landscape zero-clean, portrait one residual 4.12 ms run at join 3; book-section draft for the SDR tab still unapproved — the manuscript has no LUT coverage and was NOT touched) |
| 10 | bt-standards | What is ITU Recommendations BT Standards? (Rec.601/709/2020/2100…) (Dec 3, 2026: beat 1 re-opened naming Rec.709/Rec.2020/ST 2084 up front + re-recorded, subtitles ported to ASR timing, beat 6 moved out to Ep27 — now 5 beats, 250.9 s plain) |
| 11 | ycbcr | What is Y′CbCr? (RESTRUCTURED Dec 4, 2026, later pass: the weighted-sum beat left — its "why" folded into Ep12's matrix-beat opening — and the NEW closing beat "The remap is the saving" took its place; finals 157.63 s. SPLIT Dec 4, 2026: part 1 of the former combined Y'CbCr episode — the model + a NEW origins beat on the analog-TV roots; 3 beats. The combined episode was REWORKED Dec 3, 2026, owner review: beat 3 gained the primaries→weights→BT.709-matrix derivation animation, beat 5 is now a live subsampling demonstration, whole-episode portrait layout audit fixed banner/caption collisions in beats 1/2/4/5/6, beat 6 chips are flat channel colors, and the beat 4→5 'robotic' join was fixed at the source — plains now assemble by decode+concat-filter instead of stream-copy, and the room-tone bed is in the rebuilt segments; combined finals were 262.20 s after the Dec 4 chroma-offset addition, −15.9 LUFS) |
| 12 | ycbcr-matrix | What is Y′CbCr Matrix? (FOLD Dec 4, 2026, later pass: beat 1 re-recorded with a new opening passage carrying the weighted-sum "why" — weights follow the eye's sensitivity — ahead of the matrix; plane-layout Y′ cells flattened to one uniform grey (168); finals 216.23 s. SPLIT Dec 4, 2026: part 2 of the former combined episode — its beats 3–6 renumbered 1–4: conversion matrix, range, chroma subsampling + chroma sample offset, plane layout) |
| 13 | ycbcr-texture | What is Y′CbCr Texture? (PRODUCED Dec 3, 2026) |
| 14 | dci-p3 | What is DCI-P3? |
| 15 | hdr | What is HDR? |
| 16 | pq | What is PQ? (PRODUCED Dec 4, 2026; was Ep17 — moved up Dec 6, 2026 in the swapchain move) |
| 17 | hlog | What is HLOG? (PRODUCED Dec 4, 2026; was Ep18 — moved up Dec 6, 2026) |
| 18 | hdr10-hdr10plus | What is HDR10 and HDR10+? (NEW — inserted Dec 6, 2026, owner decision, before Dolby Vision; PRODUCED Dec 6, 2026 to build-ready from the owner-approved script draft — Rueful Umbrella, ASR timings, 8 subtitle tracks, name chips for ST 2084 / ST 2086 / MaxCLL / MaxFALL / ST 2094-40 + shown-only CTA-861.3; test segments VM-verified 64.97 / 97.37 / 85.73 / 64.47 s, expected final ≈329.4 s; finals come from the owner's Mac clean build) |
| 19 | dolby-vision | What is Dolby Vision? (PRODUCED Dec 4, 2026; was Ep19, then Ep18 in the Dec 6 swapchain move — renumbered to Ep19 Dec 6, 2026 in the HDR10/HDR10+ insertion) |
| 20 | swapchain-colorspace | What is VK_EXT_swapchain_colorspace? (PRODUCED Dec 4, 2026; was Ep16, then Ep19 — renumbered to Ep20 Dec 6, 2026 in the HDR10/HDR10+ insertion; YouTube LIVE Dec 20, 2026 — https://youtu.be/jn9Xdd9bGQo, master playlist position 20) |
| 21 | hdr-color-data | What is HDR Color Data? (NEW — produced Dec 20, 2026 as Episode A of the Ep21 split, owner Decision F; finals 317.73 s landscape / 317.75 s portrait (verified), 8 subtitle tracks; reuses the combined episode's takes for verbatim sentences, new narration for the expanded GPU beat and the new close; beat 2 carries the fact audit's corrected relative-step wording; closes the HDR section) |
| 22–29 | alpha … additive-blend-modes | Alpha Compositing section (PLANNED — ruled Dec 20, 2026, Decision I; slugs: alpha, painters-algorithm, porter-duff, linear-vs-gamma-blending, premultiplied-alpha, order-independent-transparency, screen-door-transparency, additive-blend-modes; drafts delivered Dec 20, 2026; no folders yet) Order-Independent Transparency (Ep26) INSERTED after Premultiplied Alpha in the Dec 24, 2026 Order-Independent Transparency pass (setup only, no draft commissioned); Additive Blending and Linear vs Gamma Blending renumbered +1 to 27–28. Screen-Door Transparency (Ep28) INSERTED after Order-Independent Transparency and Linear vs Gamma Blending REPOSITIONED to Ep25, ahead of Premultiplied Alpha (Ep26), in the Dec 24, 2026 Screen-Door Transparency insert pass (setup only, no draft commissioned); Additive Blending renumbered to Ep29 and now closes the section. |
| 30 | light-perception | What is Light and Perception? (PRODUCED; heads the Light and Perception section; renumbered from Ep85 in the Decision R pass (Dec 20, 2026), to Ep95 in the Photography amendment, to Ep98 in amendments 2–3, to Ep100 in the Dec 21, 2026 four-rulings pass; renumbered to Ep35 in the Dec 21, 2026 final pass — the section moved up beside Displays and Projectors; the section was renamed Light and Perception Dec 21, 2026 (04:46 EST); folder `light-perception`; cards regenerated at hue 265.6°.) Renumbered to Ep71 in the Dec 21, 2026 color-first pass. Renumbered to Ep72 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep73 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep30 in the Dec 25, 2026 appendix restructure pass. |
| 31–42 | reflection … rainbow | Light and Perception section phenomena and close (the five phenomena — reflection, refraction, diffraction, interference, polarization — moved from Photography and Cameras to this section Dec 21, 2026; scattering and absorption planned; rainbow script-drafted closing the Light and Perception section; SPLIT in the Dec 26, 2026 Light section split pass — the section is now 13 episodes (Ep31–42): reflection 31, fresnel-effect 32 (NEW split-off stub, Reflection beats 3–4), refraction 33, dispersion 34 (NEW split-off stub, Refraction beat 3), total-internal-reflection 35 (NEW split-off stub, Refraction beat 4), diffraction 36, interference 37, thin-film-interference 38 (NEW split-off stub, Interference beats 3–4), polarization 39, scattering 40, absorption 41, rainbow 42; the four split-offs are setup-only stubs, production pending; Scattering and Rainbow trims to the 5:00 ceiling are pending production work) Renumbered +1 (was 72–79) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 73–80) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 74–81) to Ep31–38 in the Dec 25, 2026 appendix restructure pass. Expanded to Ep31–42 in the Dec 26, 2026 Light section split pass. |
| 43 | optics-lenses | What is Optic and Lenses? (renumbered Dec 20, 2026 in the split pass (was Ep35, then Ep48, then Ep23 in the split pass); renumbered to Ep37 in the Decision R pass (Dec 20, 2026); renumbered to Ep40 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep35 in the Dec 21, 2026 four-rulings pass, heading the new Optics and Lenses section; renumbered to Ep44 in the Dec 21, 2026 final pass; folder `optics-lenses`; cards regenerated at hue 63.1°.) Renumbered to Ep80 in the Dec 21, 2026 color-first pass. Renumbered to Ep81 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep82 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep39 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep43 in the Dec 26, 2026 Light section split pass. |
| 44–52 | convex-lens … zoom-lens | Optics and Lenses expansion (PLANNED — ruled Dec 21, 2026; seven new episodes in the Optics and Lenses section, after the produced survey at Ep39; slugs: convex-lens, concave-lens, focal-length, lens-aberration, lens-coating, aspheric-lens, zoom-lens; drafts delivered Dec 21, 2026; no folders yet) Renumbered +1 (was 81–87) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 82–88) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 83–89) to Ep40–46 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 40–46) to Ep44–50 in the Dec 26, 2026 Light section split pass. SPLIT in the Dec 26, 2026 Optics split pass (owner approved the recommended mix): Convex Lens (44) keeps beats 1–2, its beats 3–4 become What is a Real Image? (45, NEW, slug real-image); Focal Length (47) keeps beats 1–2, its beats 3–4 become What is Angle of View? (48, NEW, slug angle-of-view); the seven originals now span Ep44–52 with the two split-offs inside, and Concave Lens, Lens Aberration, Lens Coating, Aspheric Lens and Zoom Lens are trimmed to the length standard in the parallel production. Renumbered +2 (was 44–50) to Ep44–52 in the Dec 26, 2026 Optics split pass. |
| 53–61 | bayer-filter … white-balance | Cameras section (created Dec 20, 2026, evening as Photography and Cameras; expanded by the Decision R amendment, Dec 20, 2026 — shutter-speed, iso and contrast added; reduced Dec 21, 2026 to the six camera episodes — the five phenomena moved to the Light and Perception section and optics-lenses to the Optics and Lenses section; RENAMED Cameras in the Dec 21, 2026 fifth ruling; CAMERA TRIO inserted at the head in the Dec 21, 2026 atlas pass — bayer-filter (47), demosaicing (48), camera-raw (49) are setup-only stubs, no drafts commissioned; the six camera episodes renumber to 50–55; slugs: bayer-filter, demosaicing, camera-raw, exposure, shutter-speed, f-number, iso, contrast, white-balance) Renumbered +1 (was 88–96) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 89–97) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 90–98) to Ep47–55 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 47–55) to Ep51–59 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 51–59) to Ep53–61 in the Dec 26, 2026 Optics split pass. |
| 62 | display-fundamentals | Display Fundamentals (renumbered Dec 20, 2026 in the split pass (was Ep37, then Ep50, then Ep25 in the split pass); folder `display-fundamentals`; cards regenerated at hue 278.0°; heads the Screens section after the Dec 21, 2026 (04:56 EST) split.) Renumbered to Ep58 in the Dec 21, 2026 color-first pass. Renumbered to Ep59 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep60 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep56 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep60 in the Dec 26, 2026 Light section split pass. Renumbered to Ep62 in the Dec 26, 2026 Optics split pass. |
| 63 | screens | Screens Technology (renumbered Dec 20, 2026 in the split pass (was Ep39, then Ep52, then Ep27 in the split pass); renumbered to Ep27 in the Decision R Displays expansion (Dec 20, 2026); renumbered to Ep28 in amendments 2–3 (Dec 20, 2026); renumbered to Ep23 in the Dec 21, 2026 (04:46 EST) pass — Screens and CRT move before the projector family; confirmed at Ep23 in the Dec 21, 2026 (04:56 EST) split, in the new Screens section; folder `screens`; cards regenerated at hue 55.5°; STAYS as the screen survey — deep-dives at Ep59–63.) Renumbered to Ep59 in the Dec 21, 2026 color-first pass. Renumbered to Ep60 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep61 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep57 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep61 in the Dec 26, 2026 Light section split pass. Renumbered to Ep63 in the Dec 26, 2026 Optics split pass. |
| 64 | crt | What is CRT? (PLANNED — ruled Dec 20, 2026, Decision R amendment 3; standalone CRT episode, moved Dec 21, 2026 within the display block from Ep23 to Ep27, immediately before Screens, after the projector family (Ep23–26); moved again Dec 21, 2026 (04:46 EST) to Ep24, immediately after Screens; confirmed at Ep24 in the Dec 21, 2026 (04:56 EST) split, in the Screens section; draft: doc-review/ep60-crt-script-draft-2026-12-20.md; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; no folder yet) Renumbered to Ep60 in the Dec 21, 2026 color-first pass. Renumbered to Ep61 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep62 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep58 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep62 in the Dec 26, 2026 Light section split pass. Renumbered to Ep64 in the Dec 26, 2026 Optics split pass. |
| 65 | lcd-mini-led | What is LCD and Mini LED? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Screens survey's LCD and Mini LED beats; moved from Ep29 to Ep25 in the Dec 21, 2026 (04:56 EST) split, in the Screens section; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep61-lcd-mini-led-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep61 in the Dec 21, 2026 color-first pass. Renumbered to Ep62 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep63 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep59 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep63 in the Dec 26, 2026 Light section split pass. Renumbered to Ep65 in the Dec 26, 2026 Optics split pass. |
| 66 | qled | What is QLED? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Screens survey's QLED beat; moved from Ep30 to Ep26 in the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep62-qled-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep62 in the Dec 21, 2026 color-first pass. Renumbered to Ep63 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep64 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep60 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep64 in the Dec 26, 2026 Light section split pass. Renumbered to Ep66 in the Dec 26, 2026 Optics split pass. |
| 67 | oled | What is OLED? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Screens survey's OLED beat; moved from Ep31 to Ep27 in the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep63-oled-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep63 in the Dec 21, 2026 color-first pass. Renumbered to Ep64 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep65 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep61 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep65 in the Dec 26, 2026 Light section split pass. Renumbered to Ep67 in the Dec 26, 2026 Optics split pass. |
| 68 | plasma | What is Plasma? (PLANNED — ruled Dec 20, 2026, Decision R amendment 3; standalone episode split out of the combined MicroLED and Plasma episode; moved from Ep32 to Ep28 in the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep64-plasma-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep64 in the Dec 21, 2026 color-first pass. Renumbered to Ep65 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep66 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep62 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep66 in the Dec 26, 2026 Light section split pass. Renumbered to Ep68 in the Dec 26, 2026 Optics split pass. |
| 69 | microled | What is MicroLED? (PLANNED — ruled Dec 20, 2026, Decision R amendment 3; standalone episode split out of the combined MicroLED and Plasma episode; moved from Ep33 to Ep29 in the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep65-microled-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep65 in the Dec 21, 2026 color-first pass. Renumbered to Ep66 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep67 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep63 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep67 in the Dec 26, 2026 Light section split pass. Renumbered to Ep69 in the Dec 26, 2026 Optics split pass. |
| 70 | display-calibration | What is Display Calibration? (PLANNED — ruled Dec 20, 2026, Decision R amendment 2; moved from Ep34 to Ep30 in the Dec 21, 2026 (04:56 EST) split — closes the Screens section; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep66-display-calibration-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep66 in the Dec 21, 2026 color-first pass. Renumbered to Ep67 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep68 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep64 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep68 in the Dec 26, 2026 Light section split pass. Renumbered to Ep70 in the Dec 26, 2026 Optics split pass. |
| 71 | projectors | Projectors Technology (renumbered Dec 20, 2026 in the split pass (was Ep38, then Ep51, then Ep26 in the split pass); renumbered to Ep24 in the Decision R amendments 2–3 pass (Dec 20, 2026); renumbered to Ep23 in the Dec 21, 2026 pass; renumbered to Ep25 in the Dec 21, 2026 (04:46 EST) pass; renumbered to Ep31 in the Dec 21, 2026 (04:56 EST) split — OPENS the new Projectors section; folder `projectors`; cards regenerated at hue 75.5°; STAYS as the projector survey under Decision R (Dec 20, 2026) — deep-dives at Ep66–68.) Renumbered to Ep67 in the Dec 21, 2026 color-first pass. Renumbered to Ep68 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep69 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep65 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep69 in the Dec 26, 2026 Light section split pass. Renumbered to Ep71 in the Dec 26, 2026 Optics split pass. |
| 72 | dlp | What is DLP? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Projectors survey's DLP beat; in the Projectors section after the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep68-dlp-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep68 in the Dec 21, 2026 color-first pass. Renumbered to Ep69 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep70 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep66 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep70 in the Dec 26, 2026 Light section split pass. Renumbered to Ep72 in the Dec 26, 2026 Optics split pass. |
| 73 | 3lcd | What is 3LCD? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Projectors survey's 3LCD beat, carrying the color-brightness payoff; in the Projectors section after the Dec 21, 2026 (04:56 EST) split; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep69-3lcd-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep69 in the Dec 21, 2026 color-first pass. Renumbered to Ep70 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep71 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep67 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep71 in the Dec 26, 2026 Light section split pass. Renumbered to Ep73 in the Dec 26, 2026 Optics split pass. |
| 74 | lcos | What is LCoS? (PLANNED — ruled Dec 20, 2026, Decision R; deep-dive expanding the Projectors survey's LCoS beat and closing the Projectors section; scoping plan in doc-review/displays-expansion-plan-2026-12-20.md; draft: doc-review/ep70-lcos-script-draft-2026-12-20.md; no folder yet) Renumbered to Ep70 in the Dec 21, 2026 color-first pass. Renumbered to Ep71 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep72 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep68 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep72 in the Dec 26, 2026 Light section split pass. Renumbered to Ep74 in the Dec 26, 2026 Optics split pass. |
| 75 | paint | How does paint work? (heads the expanded Paint section; renumbered Dec 20, 2026 in the split pass (was Ep40, then Ep53 in the split pass); renumbered to Ep69 in the Decision R pass (Dec 20, 2026); renumbered to Ep72 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep74 in the Dec 21, 2026 four-rulings pass; renumbered to Ep83 in the Dec 21, 2026 final pass; folder `paint`; cards regenerated at hue 217.8°.) Renumbered to Ep34 in the Dec 21, 2026 color-first pass. Renumbered to Ep35 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep36 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep69 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep73 in the Dec 26, 2026 Light section split pass. Renumbered to Ep75 in the Dec 26, 2026 Optics split pass. |
| 76–80 | cmyk … kubelka-munk | Paint expansion (PLANNED — ruled Dec 20, 2026; slugs: cmyk, ink-vs-paint, yellow-vs-green, ryb, kubelka-munk; drafts delivered Dec 20, 2026; no folders yet) Renumbered +1 (was 35–39) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 36–40) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 37–41) to Ep70–74 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 70–74) to Ep74–78 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 74–78) to Ep76–80 in the Dec 26, 2026 Optics split pass. |
| 81–85 | measurement … gamut-coverage | Measurement section (PLANNED — ruled Dec 20, 2026, Decision J; slugs: measurement, psnr, delta-e, metamerism, gamut-coverage; script drafts delivered and provisionally accepted Dec 20, 2026; production needs the owner's explicit go; no folders yet) Renumbered +1 (was 40–44) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 41–45) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 42–46) to Ep75–79 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 75–79) to Ep79–83 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 79–83) to Ep81–85 in the Dec 26, 2026 Optics split pass. |
| 86 | image-codec-fundamentals | Image Codec Fundamentals (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep45 in the Dec 21, 2026 color-first pass. Renumbered to Ep46 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep47 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep80 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep84 in the Dec 26, 2026 Light section split pass. Renumbered to Ep86 in the Dec 26, 2026 Optics split pass. |
| 87 | tga-jpeg-png | TGA/JPEG/PNG (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep46 in the Dec 21, 2026 color-first pass. Renumbered to Ep47 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep48 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep81 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep85 in the Dec 26, 2026 Light section split pass. Renumbered to Ep87 in the Dec 26, 2026 Optics split pass. |
| 88 | hardware-image-codecs | Hardware Image Codecs (DXT/ASTC) (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep47 in the Dec 21, 2026 color-first pass. Renumbered to Ep48 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep49 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep82 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep86 in the Dec 26, 2026 Light section split pass. Renumbered to Ep88 in the Dec 26, 2026 Optics split pass. |
| 89 | bc7 | BC7 (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep48 in the Dec 21, 2026 color-first pass. Renumbered to Ep49 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep50 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep83 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep87 in the Dec 26, 2026 Light section split pass. Renumbered to Ep89 in the Dec 26, 2026 Optics split pass. |
| 90 | rgbm | What is RGBM? (PRODUCED Dec 4, 2026; renumbered Dec 20, 2026 in the split pass (was Ep22 in the sections order, then Ep38, then Ep44 in the split pass); renumbered to Ep60 in the Decision R pass (Dec 20, 2026); renumbered to Ep63 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep65 in the Dec 21, 2026 four-rulings pass; renumbered to Ep74 in the Dec 21, 2026 final pass; folder `rgbm`; cards regenerated at hue 120.4°.) Renumbered to Ep49 in the Dec 21, 2026 color-first pass. Renumbered to Ep50 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep51 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep84 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep88 in the Dec 26, 2026 Light section split pass. Renumbered to Ep90 in the Dec 26, 2026 Optics split pass. |
| 91 | openexr | What is OpenEXR? (NEW — produced Dec 20, 2026 as Episode B of the Ep21 split, owner Decision F; finals 343.74 s landscape / 343.76 s portrait, 8 subtitle tracks; all-new narration; sits immediately before BC6H per Decision H; renumbered to Ep61 in the Decision R pass (Dec 20, 2026); renumbered to Ep64 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep66 in the Dec 21, 2026 four-rulings pass; renumbered to Ep75 in the Dec 21, 2026 final pass; cards at hue 257.9°) Renumbered to Ep50 in the Dec 21, 2026 color-first pass. Renumbered to Ep51 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep52 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep85 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep89 in the Dec 26, 2026 Light section split pass. Renumbered to Ep91 in the Dec 26, 2026 Optics split pass. |
| 92 | bc6h | What is BC6H? (PRODUCED Dec 4, 2026; renumbered Dec 20, 2026 in the split pass (was Ep23, then Ep40, then Ep46 in the split pass); renumbered to Ep62 in the Decision R pass (Dec 20, 2026); renumbered to Ep65 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep67 in the Dec 21, 2026 four-rulings pass; renumbered to Ep76 in the Dec 21, 2026 final pass; folder `bc6h`; cards regenerated at hue 35.4°; home section Image Codecs, cross-listed in the HDR playlist.) Renumbered to Ep51 in the Dec 21, 2026 color-first pass. Renumbered to Ep52 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep53 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep86 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep90 in the Dec 26, 2026 Light section split pass. Renumbered to Ep92 in the Dec 26, 2026 Optics split pass. |
| 93 | video-codec-fundamentals | Video Codec Fundamentals (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep52 in the Dec 21, 2026 color-first pass. Renumbered to Ep53 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep54 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep87 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep91 in the Dec 26, 2026 Light section split pass. Renumbered to Ep93 in the Dec 26, 2026 Optics split pass. |
| 94 | h264 | H.264 (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep53 in the Dec 21, 2026 color-first pass. Renumbered to Ep54 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep55 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep88 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep92 in the Dec 26, 2026 Light section split pass. Renumbered to Ep94 in the Dec 26, 2026 Optics split pass. |
| 95 | h265 | H.265 (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep54 in the Dec 21, 2026 color-first pass. Renumbered to Ep55 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep56 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep89 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep93 in the Dec 26, 2026 Light section split pass. Renumbered to Ep95 in the Dec 26, 2026 Optics split pass. |
| 96 | vp9-and-family | VP9 and Family (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep55 in the Dec 21, 2026 color-first pass. Renumbered to Ep56 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep57 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep90 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep94 in the Dec 26, 2026 Light section split pass. Renumbered to Ep96 in the Dec 26, 2026 Optics split pass. |
| 97 | av1 | AV1 (PLANNED — commissioned Dec 20, 2026, owner Decision B; script draft in doc-review; no folder yet) Renumbered to Ep56 in the Dec 21, 2026 color-first pass. Renumbered to Ep57 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep58 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep91 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep95 in the Dec 26, 2026 Light section split pass. Renumbered to Ep97 in the Dec 26, 2026 Optics split pass. |
| 98 | h273-cicp | What is H.273 / CICP? (PRODUCED Dec 8, 2026; closes the Video Codecs section (Decision H); renumbered Dec 20, 2026 in the split pass (was Ep33, then Ep46, then Ep52 in the split pass); renumbered to Ep68 in the Decision R pass (Dec 20, 2026); renumbered to Ep71 in the amendments 2–3 pass (Dec 20, 2026); renumbered to Ep73 in the Dec 21, 2026 four-rulings pass; renumbered to Ep82 in the Dec 21, 2026 final pass; folder `h273-cicp`; cards regenerated at hue 140.4°.) Renumbered to Ep57 in the Dec 21, 2026 color-first pass. Renumbered to Ep58 in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered to Ep59 in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered to Ep92 in the Dec 25, 2026 appendix restructure pass. Renumbered to Ep96 in the Dec 26, 2026 Light section split pass. Renumbered to Ep98 in the Dec 26, 2026 Optics split pass. |
| 99–103 | point-sampling … anisotropic-filtering | Filtering section (PLANNED — ruled Dec 20, 2026; slugs: point-sampling, bilinear-filtering, mipmapping, trilinear-filtering, anisotropic-filtering; drafts delivered Dec 20, 2026) Renumbered +3 (was 94–98) in the Dec 21, 2026 atlas pass. Renumbered +1 (was 97–101) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 98–102) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 99–103) to Ep93–97 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 93–97) to Ep97–101 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 97–101) to Ep99–103 in the Dec 26, 2026 Optics split pass. |
| 104–109 | aliasing … taa | Anti-Aliasing section (PLANNED — ruled Dec 20, 2026; slugs: aliasing, supersampling, msaa, alpha-to-coverage, fxaa, taa; drafts delivered Dec 20, 2026 for the original five) Renumbered +3 (was 99–103) in the Dec 21, 2026 atlas pass. Alpha-to-Coverage (Ep101) INSERTED after MSAA in the Dec 23, 2026 Alpha-to-Coverage pass (setup only, no draft commissioned); FXAA and TAA renumbered +1 to 106–107. Renumbered +1 (was 102–107) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 103–108) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 104–109) to Ep98–103 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 98–103) to Ep102–107 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 102–107) to Ep104–109 in the Dec 26, 2026 Optics split pass. |
| 110–114 | convolution-kernel … bilateral-filter | Convolution section (PLANNED — ruled Dec 20, 2026; closes the CORE series — Bilateral Filter at Ep108 is the core-series finale; slugs: convolution-kernel, gaussian-blur, sharpening, edge-detection, bilateral-filter; drafts delivered Dec 20, 2026) Renumbered +3 (was 104–108) in the Dec 21, 2026 atlas pass. Renumbered +1 (was 107–111) in the Dec 23, 2026 Alpha-to-Coverage pass. Renumbered +1 (was 108–112) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 109–113) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 110–114) to Ep104–108 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 104–108) to Ep108–112 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 108–112) to Ep110–114 in the Dec 26, 2026 Optics split pass. |
| 115–128 | cielab … ycocg | Color Spaces and Models ATLAS (OPEN-ENDED — added Dec 21, 2026, atlas pass; a living reference section, NOT part of the closed core curriculum; 14 starter entries: cielab 109, cieluv 110, oklab 111, oklch 112, munsell-color-system 113, natural-color-system 114, ictcp 115, ipt 116, cam16 117, adobe-rgb 118, prophoto-rgb 119, acescg 120, scrgb 121, ycocg 122; fixed entry template: problem solved / coordinates / primaries, white point, transfer function where relevant / linear vs encoded / where used / conversion pitfalls; stubs only — no folders, drafts or production commissioned) Renumbered +1 (was 112–125) in the Dec 23, 2026 Alpha-to-Coverage pass. Renumbered +1 (was 113–126) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 114–127) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 115–128) to Ep109–122 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 109–122) to Ep113–126 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 113–126) to Ep115–128 in the Dec 26, 2026 Optics split pass. |
| 129–153 | dissolve … hard-light | Blend Modes ATLAS (OPEN-ENDED — added Dec 23, 2026, blend modes atlas pass; a living reference section, NOT part of the closed core curriculum; 25 entries: dissolve 123, darken 124, color-burn 125, linear-burn 126, darker-color 127, lighten 128, color-dodge 129, lighter-color 130, vivid-light 131, linear-light 132, pin-light 133, hard-mix 134, difference 135, exclusion 136, subtract 137, divide 138, hue 139, saturation 140, color 141, luminosity 142, multiply 143, screen 144, overlay 145, soft-light 146, hard-light 147; one episode per standard editor blend mode not already treated elsewhere in the series: Ep29 (What is Additive Blending?) treats Plus / Linear Dodge in depth, and Normal is the over operator itself (Ep24, What is Porter-Duff?) and gets no atlas entry; Multiply, Screen, Overlay, Soft Light and Hard Light — formerly surveyed in Ep29 — are treated here (entries 143–147), after Ep29's Dec 2026 refocus made it a purely additive episode; fixed entry template: the formula / its neutral element / darkens, lightens, or both / separable or non-separable / where editors expose it / behaviour in linear and HDR data; stubs only — no drafts or production commissioned) Renumbered +1 (was 126–145) in the Dec 23, 2026 Alpha-to-Coverage pass; Ep148–152 appended in the Dec 23, 2026 Blend Modes atlas append pass. Renumbered +1 (was 127–151) in the Dec 24, 2026 Order-Independent Transparency pass. Renumbered +1 (was 128–152) in the Dec 24, 2026 Screen-Door Transparency insert pass. Renumbered (was 129–153) to Ep123–147 in the Dec 25, 2026 appendix restructure pass. Renumbered +4 (was 123–147) to Ep127–151 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 127–151) to Ep129–153 in the Dec 26, 2026 Optics split pass. |
| 154–167 | working-color-space … opencolorio | Color in Software APPENDIX (OPEN-ENDED — added Dec 25, 2026, appendix restructure pass; a closing appendix section, NOT part of the closed core curriculum; 14 episodes: working-color-space 148, scene-referred-color-space 149, color-pipeline 150, davinci-resolve-sdr 151, davinci-resolve-hdr 152, blender-sdr 153, blender-hdr 154, unreal-engine-sdr 155, unreal-engine-hdr 156, unity-sdr 157, unity-hdr 158, substance-painter-sdr 159, substance-painter-hdr 160, opencolorio 161; the first thirteen are stubs only — setup Dec 25, 2026, no drafts or production commissioned; What is OpenColorIO? is the EXISTING produced episode, moved here from Ep30 as the appendix finale and carrying over as-is; the produced davinci-resolve-color / blender-color / unreal-engine-color episodes are the source material for their SDR/HDR split pairs and their folders stay untouched on disk; the appendix grows by appending, like the atlases) DISPLACED — AWAITING OWNER RULING: ACES (aces) and ICC Profiles (icc-profiles) are NOT in the new structure — the owner has not ruled on them; their folders and all production stay untouched on disk and nothing is deleted. Renumbered +4 (was 148–161) to Ep152–165 in the Dec 26, 2026 Light section split pass. Renumbered +2 (was 152–165) to Ep154–167 in the Dec 26, 2026 Optics split pass. |

Swapchain move (owner, Dec 6, 2026): VK_EXT_swapchain_colorspace
moved from Episode 16 to Episode 19, after PQ (now 16), HLOG (now
17) and Dolby Vision (now 18) — the swapchain declaration labels
the encodings those episodes take apart. Folder slugs unchanged;
cards/outros regenerated at the new hues (PQ 262.6°, HLOG 40.1°,
Dolby Vision 177.6°, swapchain 315.1°) and the four episodes
re-joined. The pre-move reference audit flagged narration
cross-references that break under the new order (swapchain beats
1–3's "last episode" framing, PQ's "Two episodes back" opener and
its closing "swapchain color space from the last episode") —
flagged to the owner Dec 6, 2026. RESOLVED the same day: the owner
approved the proposed fixes ("Fix the five lines as proposed") and
all five lines were rewritten minimally, re-recorded as
single-sentence splices (Rueful Umbrella, Ep15 precedent), and
verified by ASR in the takes and the rebuilt test segments —
swapchain beats 1–3 now anchor on "the last episodes" / "the H D R
episodes" / "you have already met", PQ opens "One episode back" and
closes with "The swapchain color space, when we get to it". All 7
subtitle languages updated; see the two episodes' manifest.md
entries of Dec 6, 2026. The owner's Mac rebuild (clean_all +
build_all for both slugs) produces the finals.

HDR10/HDR10+ insertion (owner, Dec 6, 2026): a NEW Episode 18,
"What is HDR10 and HDR10+?" (folder hdr10-hdr10plus), was
inserted BEFORE Dolby Vision — the owner judged the series was
missing a dedicated HDR10/HDR10+ episode (they were only surveyed
in Ep15's beat 5 and Ep18's rival beat). Dolby Vision → 19,
swapchain → 20, and everything after shifted +1; the series is
now 30 episodes. Folder slugs unchanged. Intro/outro cards were
generated for the new Ep18 (hue 177.6°) and regenerated for
Dolby Vision (315.1°), swapchain (92.7°) and every produced
downstream episode (RGBM 230.2°, BC6H 7.7°, Light and Perception
145.2°, Optics 282.7°, Display Fundamentals 60.2°, Projectors
197.7°, Screens 335.2°, Paint 112.7°) — finals NOT rebuilt on
the VM; the owner's Mac builds own the re-joins. Publishing
assets re-mapped by episode number (ep18 = HDR10+, ep19 = Dolby
Vision, ep20 = swapchain, ep21–28 generated fresh from the new
cards). The Dec 6 Unlisted stagings of Dolby Vision
(https://youtu.be/nYvyz2gLxtU) and swapchain
(https://youtu.be/fKDOE57IJ1s) are SUPERSEDED-PENDING: their
descriptions carry the old episode numbers and their cards /
thumbnails the old hues — both get re-staged after the Mac
rebuilds; the uploads are NOT deleted. Reference audit for the
insertion flagged ONE spoken line that breaks: Dolby Vision
beat 3 — "H D R ten plus — met briefly back in the H D R
episode — does a similar job on the same P Q base" — HDR10+ now
gets the full episode immediately before Dolby Vision, so "met
briefly" was wrong. RESOLVED Dec 6, 2026: the owner approved the
proposed fix and it was applied the same day — beat 3 now reads
"H D R ten plus — last episode's subject — does a similar job on
the same P Q base" (single-sentence splice in the take, all 7
subtitle languages updated; see dolby-vision/manifest.md). Checked
and still correct: Dolby Vision beat 1 ("the H D R episode",
"the P Q episode"), PQ's closing ("The swapchain color space,
when we get to it" — swapchain is still ahead of PQ), HLOG's
opener ("Last episode took apart P Q" — PQ still immediately
precedes HLOG) and closing (no forward reference), swapchain
beats 1–3 (the beat-1 recap list "P Q, H L G, Dolby Vision"
remains true but does not name HDR10+ — owner's call whether
that matters), the RGBM/BC6H pair references, and Display
Fundamentals' "next episode" (projectors) / "next-but-one"
(screens) pointers. Production headers and panels.py docstrings
in the shifted folders carry pre-insertion numbers — production
history, superseded by the dated manifest entries. The new
episode's script and production are a separate task; its folder
currently holds only the card-identity placeholder
build_umbrella.py and the generated cards.

Series reorder (owner, Nov 28, 2026): the old episodes 13–16 (SDR,
Y'CbCr, DCI-P3, HDR) moved up to positions 7–10, and the old 7–12
shifted to 11–16; episodes 1–6 and 17 are unmoved. Folder slugs are
NOT renamed — the number is presentation, not identity. Card hues
follow the NEW number (golden-angle formula over the new order in
build-tools/make_intro_cards.py), so the ten moved episodes got new
intro/outro cards; the Google Doc's "Episode N" tags were renumbered
to match (collision-safe placeholder pass), and build_all.py,
gen_dashboard.py and series-episode-map.md encode the new order.

Episode 7 split (owner, Dec 1, 2026): Ep7's six-beat cut ran ~7.8 min
against the series' ~3-minute format ("These were supposed to be
3 min videos"), so its beats 5–6 — sRGB texture sampling and sRGB
framebuffer blending, the graphics-API material — became a NEW
Episode 8, "What is sRGB Hardware Acceleration?" (renamed
Dec 2, 2026 to "What is an sRGB texture?"), in the new folder
ep18-srgb-hardware (the 18th production folder; display number 8).
The beats moved with their narration, clips, code and translations;
one framing sentence was recorded and spliced at the head of the new
episode's beat 1 (it opened mid-thought). Ep7 is back to 4 beats
(plain 198.738 s). The old Episodes 8–17 renumbered to 9–18 (slugs
unchanged) and their card hues follow the new numbers — SDR(7)=105.0,
sRGB HW(8)=242.6, Y'CbCr(9)=20.1, DCI-P3(10)=157.6, HDR(11)=295.1,
Light(12)=72.6, BT(13)=210.1, Optics(14)=347.6, Display(15)=125.1,
Projectors(16)=262.6, Screens(17)=40.1, Paint(18)=177.6 — with cards
regenerated for the new + renumbered episodes. The series is now 18
episodes. Episodes 1–6 are published and untouched. One spoken
cross-reference broke and was fixed: ep16-hdr beat 1's "Episode
Twelve takes that standard apart" (BT Standards) is now "Episode
Thirteen" — the sentence was re-recorded with Rueful Umbrella and
spliced into the take. The Google Doc's "Episode N" tags were NOT
renumbered for this split (the book is parked; the tags are the
manuscript's own structure, and the new episode's material lives in
the SDR tab's API section).

Folder rename + new Episode 10 (owner, Dec 3, 2026): the episode
folders were renamed to match the episode numbers — ep13-sdr →
sdr, ep18-srgb-hardware → srgb-texture, ep14-ycbcr →
ep10-ycbcr, ep15-dci-p3 → ep12-dci-p3, ep16-hdr → ep13-hdr,
ep7-light-perception → ep20-light-perception, ep8-bt-standards →
ep9-bt-standards, ep9-optics-lenses → ep21-optics-lenses,
ep10-display-fundamentals → ep22-display-fundamentals,
ep11-projectors → ep23-projectors, ep12-screens → ep24-screens,
ep17-paint → ep25-paint — and every slug reference in code and docs
was rewritten to match (subtitle filenames included; generated media
in out/ keeps its old names until the next build regenerates it under
the new slug). A NEW Episode 10, "What is a YCbCr texture?" (sampler
YCbCr conversion in graphics APIs — VK_KHR_sampler_ycbcr_conversion
and its Metal/Direct3D counterparts), was decided the same day; it was
PRODUCED the same day (Dec 3, 2026, built + VM-verified; see the
episode manifest) in folder ycbcr-texture. A later owner decision
the same day moved BT Standards to Episode 9, making YCbCr Episode 10
and this episode Episode 11 (card hue 295.1°); its folder rename to
ycbcr-texture rides the single rename pass. Ep9's content is unchanged — the owner ruled it
fine as-is; the new episode is new material, not a split of Ep9. The
series is now 19 episodes; DCI-P3..Paint shifted to 11–19 and their
card hues follow the new numbers. Earlier dated entries in this file
keep the old folder names — they record what the folders were called
at the time.

Rename pass to the FINAL 25-episode order (owner decisions, Dec 3,
2026; pass executed the same day): BT Standards moved to Episode 9,
immediately after "What is an sRGB texture?", and six new HDR-arc
episodes were inserted after HDR — "What is
VK_EXT_swapchain_colorspace?" (14), "What is PQ?" (15), "What is
HLOG?" (16), "What is Dolby Vision?" (17), "What is RGBM?" (18),
"What is BC6H?" (19) — all six as script drafts in doc-review/,
awaiting the owner's approval, with no folders yet (their slugs and
golden-angle hues are reserved in build_all.py, clean_all.py,
make_intro_cards.py and gen_dashboard.py). Folder renames in this
pass: ep9-ycbcr → ep10-ycbcr, ep10-ycbcr-texture →
ycbcr-texture, ep11-dci-p3 → ep12-dci-p3, ep12-hdr → ep13-hdr,
ep14-bt-standards → ep9-bt-standards, ep13-light-perception →
ep20-light-perception, ep15-optics-lenses → ep21-optics-lenses,
ep16-display-fundamentals → ep22-display-fundamentals,
ep17-projectors → ep23-projectors, ep18-screens → ep24-screens,
ep19-paint → ep25-paint. Subtitle filenames followed their folders;
generated media in out/ keeps its old names until the next build.
Card hues follow the new numbers (golden angle): BT(9)=20.1°,
YCbCr(10)=157.6°, DCI-P3(12)=72.6°, HDR(13)=210.1°,
Light(20)=92.7°, Optics(21)=230.2°, Display(22)=7.7°,
Projectors(23)=145.2°, Screens(24)=282.7°, Paint(25)=60.2°
(YCbCr texture stays 295.1° at 11); intro and outro cards for the
renumbered episodes were regenerated in this pass, and the finals
pick them up at the next build. One spoken reference broke and was
fixed in this pass: ep13-hdr beat 1's "Episode Thirteen takes that
standard apart" (BT Standards) is now "Episode Nine" — re-recorded
with Rueful Umbrella, with the same cue updated in every translated
script and subtitle track.

LUT insertion + rename pass to 27 episodes (owner decision, Dec 3,
2026, later the same day; pass executed the same day): a NEW
Episode 9, "What is a LUT?", was inserted immediately after "What is
an sRGB texture?" — the owner flagged LUTs as a missing episode, and
the manuscript has NO LUT coverage at all, so a book-section draft
for the SDR tab was drafted alongside the episode script draft
(both in doc-review/: lut-script-draft-2026-12-03.md and
lut-book-section-draft-2026-12-03.md — drafts only, awaiting the
owner's approval; the Google Doc is untouched). Everything from the
old Episode 9 on shifted +1, and the rename pass renamed the
produced folders in all three trees (VM, GitHub staging, Mac —
renamed in place after the owner's ep10-ycbcr Mac build finished):
ep9-bt-standards → bt-standards, ep10-ycbcr → ycbcr,
ycbcr-texture → ep12-ycbcr-texture, ep12-dci-p3 → ep13-dci-p3,
ep13-hdr → ep14-hdr, ep20-light-perception → ep21-light-perception,
ep21-optics-lenses → ep22-optics-lenses, ep22-display-fundamentals →
ep23-display-fundamentals, ep23-projectors → ep24-projectors,
ep24-screens → ep25-screens, ep25-paint → ep26-paint. Subtitle
filenames followed their folders (78 files); generated media in
out/ keeps its old names until the next build. The doc-review
drafts were renamed with the shift (swapchain → ep15, PQ → ep16,
HLOG → ep17, Dolby Vision → ep18, the YCbCr-texture script/book
drafts → ep12) and their internal episode references renumbered;
the RGBM/BC6H drafts are now Episodes 19/20, and the H.273/CICP
episode (Ep10's former beat 6, material held in
episodes/bt-standards/held-beat6-h273.md) is now Episode 27.
Card hues follow the new numbers (golden angle): LUT(9)=20.1°,
BT(10)=157.6°, YCbCr(11)=295.1°, YCbCr texture(12)=72.6°,
DCI-P3(13)=210.1°, HDR(14)=347.6°, Light(21)=230.2°,
Optics(22)=7.7°, Display(23)=145.2°, Projectors(24)=282.7°,
Screens(25)=60.2°, Paint(26)=197.7°, H.273(27)=335.2°; intro and
outro cards for the renumbered episodes were regenerated in this
pass, and the finals pick them up at the next build. One spoken
reference broke and was fixed in this pass: ep14-hdr beat 1's
"Episode Nine takes that standard apart" (BT Standards) is now
"Episode Ten" — re-recorded with Rueful Umbrella, with the same cue
updated in every translated script and subtitle track. A
spoken-reference audit of every produced script found no other
episode-number references in narration. The Facebook TOC post's
Ep9+ lines still show the 25-episode list; they are renumbered to
the 27-episode list at the TOC's next pass, which rides with Ep8's
launch (recorded as pending in publishing-checklist.md).

Ep11 split + rename pass 3 to 29 episodes (owner decisions, Dec 4,
2026; pass executed the same day): the combined "What is Y'CbCr /
YUV?" episode split in two — Episode 11, "What is Y′CbCr?"
(ycbcr, hue unchanged 295.1°), keeps the model beats (old beats
1–2) plus a NEW origins beat written and recorded for the split (the
analog-TV roots: black-and-white compatibility and scarce bandwidth
forced the luminance/chrominance split; PAL's YUV, NTSC's YIQ;
digital Y′CbCr is that split digitised); Episode 12, "What is Y′CbCr
matrix?" (new folder ycbcr-matrix), takes the old beats 3–6
(conversion matrix, range, chroma subsampling with the Dec 4
chroma-offset passage, plane layout) renumbered 1–4 with takes,
clips and timings intact. The YCbCr texture episode became Episode
13 and everything after it shifted +1: ep12-ycbcr-texture →
ycbcr-texture, ep13-dci-p3 → dci-p3, ep14-hdr → hdr,
ep21-light-perception → ep22-light-perception, ep22-optics-lenses →
ep23-optics-lenses, ep23-display-fundamentals →
ep24-display-fundamentals, ep24-projectors → ep25-projectors,
ep25-screens → ep26-screens, ep26-paint → ep27-paint; the HDR-arc
drafts are now Episodes 16–21 and H.273/CICP is Episode 28. A new
finale, Episode 29 "What is a Rainbow?" (ep29-rainbow; draft in
doc-review), closes the series at 29 episodes. Card hues follow the
new numbers: matrix(12)=72.6°, texture(13)=210.1°, DCI-P3(14)=
347.6°, HDR(15)=125.1°, Light(22)=7.7°, Optics(23)=145.2°,
Display(24)=282.7°, Projectors(25)=60.2°, Screens(26)=197.7°,
Paint(27)=335.2°, H.273(28)=112.7°, rainbow(29)=250.2°; intro/outro
cards for the nine renumbered produced episodes were regenerated
and their finals re-joined in this pass (Mac rebuilds pick the same
cards up from the synced inputs).

Episode 1 specifics: 7 beats; beat 2 (the "Color" section) is split into two
narration files (beat2a/beat2b) with two visuals (eye, then paint-swatch wall);
its clip mapping in build.py is {1:1, 2:7, 3:2, 4:3, 5:6, 6:4, 7:6}.

Episode 2 bit-depth section (reworked Nov 28, 2026, owner feedback): ch5's
generated clip (baked-in errors: "1 bits / 4 levels", garbled sidebar) was
replaced by a programmatic sampling-curve graph (make_ch5_graph.py — sunset
band + one value slice magnified; staircase snaps on, rounding samples light
their tread, 8→4 bits on "Fewer bits, coarser steps"), and ch6's demo rebuilt
(make_ch6_demo.py) as a real sunset PHOTO + gradient ramp quantized together.
Lesson for any narration that ENUMERATES values (bit depths, stops, steps):
time the visual's state changes from ASR word timestamps on the actual
narration audio (faster-whisper, segment time = raw / ATEMPO), NOT word
share — word share with a minimum hold pushed ch6's 6/5/4 steps audibly
late, which is exactly what the owner flagged. Every named value gets its
own held state, changing on its spoken word; the extreme low end (1–2 bits)
gets no footage of its own — its narration time is covered by holding the
descent's end state. Details in ep2's manifest.md (Nov 28, 2026 entry).

Lesson for ENCODING RAMPS (linear vs gamma bars, Ep6 beat 4 — fixed
Nov 28, 2026): the x-axis is the CODE fraction in both bars, and the pixel
written must be display-faithful — the pixel whose displayed light
(pixel^2.2) equals the light that code represents under that encoding.
Linear: code c represents light c → pixel = quantized_code^(1/2.2), so
perceptual mid-grey sits at ~18% of the codes. Gamma: code c represents
light c^2.2 → pixel = quantized_code itself, so perceptual mid-grey sits
at ~50% of the codes. Never mix axes (light in one bar, code in the
other) — the old Ep6 drawing did, and the two bars' characters came out
effectively swapped.

⚠️ overlays.py (Ep2) is mid-rework by the portrait persistent-title rollout:
as of Nov 28, 2026 ~15:07 UTC, apply_port passes 4-tuples (persistent flag)
but _apply's input-args loop still unpacks 3 values, so build_umbrella.py
CRASHES in the portrait overlay stage for every chapter
("ValueError: too many values to unpack"). The title rollout owns the fix
(the filter half of _apply already handles the 4th element; the args loop
needs the same treatment). Do not build Ep2 until that lands.

Episode 2 ch4 (Nov 28, 2026, owner: "Fix ch4 the same way now"): the
generated clips/ch4.mp4 (1-bit LED panels dominating a 10 s loop, garbled
mid-section text, duplicated channel panels; backed up as
clips/ch4-gen.bak.mp4) was replaced by make_ch4_depth.py — Act 1: one
component's value track (tick comb fades in on "In a computer", a marker
snapping between integer values under a readout chip) building into the
values table row by row (1 bit → 2 values · 0 – 1; 8 bits → 256 ·
0 – 255; 16 bits → 65,536 · 0 – 65,535), each row on its ASR-measured
spoken number; Act 2: three channel cards (R/G/B, 8 bits · 256 values)
and the arithmetic built on the spoken words — "8 + 8 + 8 = 24-bit
color", then "256 × 256 × 256 = 16,777,216" with "≈ 16.7 million
possible colors". The 1-bit content survives only as one table row. With
this, all three of Ep2's bit-depth chapters (ch4/ch5/ch6) are
programmatic. Details in ep2's manifest.md (Nov 28, 2026 entry).
Observation from that job: the Ep2 overlays.py on disk as of Nov 28,
2026 15:20 UTC already carries the _apply args-loop fix — apply_port ran
clean end-to-end in the ch4 test harness (seg + pseg + both overlay
stages at 33.533 s); the ⚠️ above describes the 15:07 UTC state.

## Pipeline

Per episode folder: `source.md` (manuscript extract), `script.md` (narration),
`clips/`, `audio/` (legacy Helio), `audio-umbrella/` (production narration),
`panels.py` (programmatic panels/headers), `build.py` (legacy),
`build_umbrella.py` (production build), `make_subtitles.py`, `join_umbrella.py`,
`manifest.md` (state + source-quality notes), `out/`, `subtitles/`.

**Master script (project root): `build_all.py`** — per episode runs
build_umbrella.py → make_subtitles.py → join_umbrella.py, continues past
failures, prints a summary.

RENAME GOTCHA (Dec 6, 2026): after a folder rename, the files inside the
Mac's `out/` keep their OLD-slug names — `out/` is not synced, so the
rename never reaches them — and the next build writes a NEW-slug plain
beside the stale one. `join_umbrella.py` then fails with "expected
exactly 1 plain cut". Before rebuilding renamed episodes on the Mac,
trash every old-slug `*.mp4` in each episode's `out/` (plain + joined
cuts, both orientations); the new build re-creates what it needs.

```
python3 build_all.py                 # all episodes
python3 build_all.py ep9 ep16        # selected (number or folder name)
python3 build_all.py --from ep7      # from an episode onward
python3 build_all.py --marathon      # + series marathon files (below)
```

**Marathon files (`--marathon`, added Nov 28, 2026):** after the build
and collect, the 18 with-intro-outro finals in `out/` are concatenated
in episode order into `out/series-marathon-landscape.mp4` and
`out/series-marathon-portrait.mp4` — one file per orientation for a
full-series review watch (~56 min). Stream copy only. An orientation
is skipped with a warning unless all 18 of its finals are present, and
a marathon failure never fails the build. Subtitle note: the finals'
stream layouts differ (Ep1 embeds 7 mov_text tracks, the rest are
video+audio only) and the concat demuxer silently drops mismatched
streams, so the marathon maps video+audio only unless all 18 layouts
are identical — it is a review cut, not a publishable; the portrait
finals carry burned captions anyway. Also works as
`build_all.py --collect-only --marathon` to regenerate the marathons
from existing finals without rebuilding.

Shared assets in `episode/`: series-intro-sting.mp4 / -portrait,
series-outro-sting.mp4 / -portrait, their `-48k` variants, and
dub-intro-melodica.wav. Cover art: `cover-page-image.png` (4096×4096 square,
concentric color tiles, orange centre "RGB: 255, 128, 0").

Nov 28, 2026 — the video pipeline does NOT use the master cover art: the
sting builders (build_sting_* / build_outro_*, incl. the colors-are-hard
variants) open `cover-art-video.png` instead, a variant of the cover with
the printed "RGB: 255, 128, 0" label on the centre tile painted out
(label was at x 1833–2262, y 2459–2528; patched with a texture clone of
the tile directly above it). Reason: make_intro_cards.py rotates the hue
of the whole composed card per episode (golden-angle EPISODE_HUES), so
on every hued episode the centre tile is teal/magenta/etc. while the
printed numbers still claimed 255, 128, 0 — false on 16 of 17 cards.
Owner ruling: keep the hues, remove the numbers. The master
`cover-page-image.png` is unchanged — on the book cover the tile really
is orange and the label is true there. All sting assets in `episode/`,
all 34 intro cards and all 34 outro cards were regenerated from the
variant; verified on Ep1/Ep2/Ep3/Ep7 portrait cards (centre tile orange /
teal / magenta / green, no label, title block still ends at y=897;
grabs in episodes/intro/verify-labelgone/).

Verification for every output: video duration == audio duration, stereo
48 kHz, no silent windows (check audio energy per ~20 s window), frame-grab
checks that each segment's visual matches its narration topic, headers
present, no "Beat N" text anywhere.

### macOS build requirements

- `brew install ffmpeg-full` — the stock Homebrew ffmpeg has NO libass, so
  the `subtitles` filter doesn't exist and portrait builds fail. Run builds
  with `PATH=/opt/homebrew/opt/ffmpeg-full/bin:$PATH`.
- `brew install --cask font-dejavu` (scripts pick DejaVu from
  ~/Library/Fonts on macOS, /usr/share/fonts on Linux — cross-platform paths
  are already patched into the scripts).
- `python3 -m pip install --user Pillow`.
- Generated clips are ~10 s each; narration is TTS (the `tts` CLI with
  `--voice avocado_v2:vd2_somber_umbrella`).

## Languages (post-production stage)

English is the default and gets vetted/finalized FIRST. Dubbing is a later
stage, not parallel work. Final files should carry the other languages as
extra audio tracks muxed into the same file (English flagged default) — audio
is a minor share of file size. TTS supports fr/es/it/pt/zh; Punjabi has no
TTS voice (subtitles only). Every episode already has 7-language subtitle
tracks in `subtitles/` (en/fr/es/it/pt/zh/pa), sentence-level, timings are
word-share estimates (~1 s accuracy, not forced alignment). Since Nov 26,
2026 (user request), `join_umbrella.py` also EMBEDS those 7 tracks into
both joined outputs as mov_text — shifted by the intro card's duration
(the SRTs are timed to the plain cut), English first and flagged default,
ISO language tags on every track; video/audio stream-copied. The sidecar
SRTs remain the source of truth. Translated
scripts are `script.<lang>.md` per episode (machine drafts). See
`i18n/README.md` and `i18n/glossary.md`. The sting is language-neutral; the
series title and "François" stay Latin-script in all languages.

Portuguese split (Dec 2, 2026, owner decision): Portuguese is TWO separate
tracks everywhere — Brazilian (pt-BR) and European (pt-PT) — applied
retroactively to Episodes 1–8. File scheme: `script.pt-br.md` /
`script.pt-pt.md` and `subtitles/<stem>.pt-br.srt` / `<stem>.pt-pt.srt`;
`make_subtitles.py` carries PT_BR + PT_PT sentence lists (Ep4's reads the
script files), and `join_umbrella.py` embeds 8 mov_text streams for those
episodes (en/es/fr/it/pa/pt-br/pt-pt/zh; Ep6 also has hi). Register audit
of the pre-split tracks: Ep1, 2, 3, 5, 6 were Brazilian; Ep7 and Ep8 were
European (despite earlier records saying Brazilian); Ep4 was MIXED
(European-leaning) and was replaced by two clean variants. The missing
variant in each episode was produced by register adaptation (você ↔
impersonal/tu, gerund ↔ estar a + infinitive, tela ↔ ecrã, arquivo ↔
ficheiro, clitic placement), preserving sentence segmentation and SRT cue
timestamps exactly. Episodes 9–18 still carry the single `pt` track until
they get the same treatment. Dubs: the split was extended to audio later
on Dec 2, 2026 (owner decision) — European Portuguese dubs for Ep1–Ep6
were recorded from the pt-PT scripts with Adoring Flower through new
per-episode `dub-pt-pt/` folders (all tempo fits in the 0.85–1.15 band;
assembled tracks match the published finals exactly) and staged in
~/workspace/translation-rollout/pt-pt-studio/ for the Studio upload; the
published Portuguese dub remains the Brazilian text (Ep4's dub used the
old mixed text) until that upload lands. Ep7/Ep8 have no dubs yet in any
language.
Caption system (Nov 27, 2026): the sentence-aware cue splitting piloted
on Ep1 (panels.split_sentences / panels.cue_chunks — a cue never crosses
a sentence boundary, long sentences break only at clause boundaries,
84 chars / 2 lines, 36 chars for zh; burned portrait captions in Inter
SemiBold on a rounded black box, fontsdir wired to build-tools/fonts/)
was rolled out to Episodes 2–9 on Nov 27, 2026 (batch A; Episodes 10–17
are a separate batch). Ep2 keeps the shared system in caption_sys.py
because its panels.py cannot be imported. All 7-language SRTs for
Episodes 2–9 were regenerated and structurally verified (cues tile the
narration, no sentence crossings, caps respected).
Batch B (Nov 27, 2026): the same system was rolled out to Episodes
10–17 — the caption block in each episode's panels.py is byte-identical
to Ep1's, make_subtitles.py splits via panels.split_sentences, and each
build_umbrella.py wires fontsdir to build-tools/fonts/. All 7-language
SRTs and burned .ass files were regenerated and structurally verified
(cues tile the narration, no sentence crossings, caps respected), and
one portrait segment per episode was test-rendered through the real
build path confirming Inter SemiBold on the rounded box. One known
deviation, produced by the reference algorithm itself and left as-is
for fidelity: Ep13's zh cue 11 runs 42 chars against the 36-char cap
(a spaceless run longer than the cap followed by a space cuts at the
first word boundary past the cap instead of character-cutting).
Caption position — social safe zone (Nov 27, 2026): on the live Facebook
Reel, Ep1's burned portrait captions sat at the very bottom of the
720x1280 frame (Cap style: alignment 2, MarginV 54; backing-box bottom
edge 29 px above the frame bottom), exactly where Reels / TikTok /
Shorts park their UI (Page name, description, "AI content" label, search
pill) — the owner: "Can't read subtitles." Ep1 PILOT fix, in
episodes/intro/panels.py only: CAP_MARGIN_V 54 → 330 and the Cap
style's MarginV 54 → 330. The two values must stay EQUAL — write_ass
derives the backing-box geometry from CAP_MARGIN_V, and the dialogue
events carry zero margins so the style's MarginV positions the text.
This .ass feeds only the portrait build, so landscape placement is
untouched; font, box style and sentence-aware splitting are unchanged —
position only. Verified on test renders of beats 1–3 through the real
portrait build path (episodes/intro/verify-cappos/): caption glyph
bottoms now sit 333–339 px above the frame bottom, the box bottom at
~305 px, so the whole box clears the bottom-300 px social UI zone while
staying in the lower third, just under the clip window. STATUS: Ep1
pilot — rollout to Episodes 2–17 (byte-identical caption blocks, plus
Ep2's caption_sys.py) is PENDING OWNER APPROVAL of the Ep1 position.
Propagation is mechanical: apply the same two-value change per episode
(the .ass regenerates automatically in the build; clear out/pseg).
Intro card position — social safe zone (Nov 27, 2026): the portrait
intro card had the same disease. The title block baked into the
portrait sting (acrostic glyphs y 784–1057, orange rule 1064–1067,
credit y 1084–1112) plus the episode-title overlay drawn by
make_intro_cards.py at y=1170 (glyph bottom 1211) left the credit
behind the Reels Page-name row and the episode title almost entirely
behind the description / "AI content" label. Fix at the source:
build-tools/build_sting_portrait.py now renders the cover art at
496x496 (was 672) at (112, 30) and tightens the stack — acrostic from
y=540 at 52 px pitch (was 776 / 57 px), rule at y=807, credit at
27 px (was 30) drawn at y=820, glyph bottom ~851; the regenerated
series-intro-sting-portrait.mp4 / -48k.mp4 keep the original audio,
stream-copied (pre-fix sting files + builder backed up under
build-tools/pre-safezone-backup/). make_intro_cards.py draws the
portrait episode title at y=864 (was 1170), glyph bottom ~905.
STANDARD: on the portrait intro card the ENTIRE title block —
acrostic, credit and episode title — ends at or above y=920, i.e.
at least 360 px above the frame bottom, clear of the bottom-350 px
social UI zone. Verified on Ep1's regenerated card
(episodes/intro/verify-introcard/): acrostic 548–801, rule
806–809, credit 825–851, title 871–905. Cards are STATIC inputs —
build_all.py never regenerates them; join_umbrella.py just reads
intro-card*.mp4 — so Episodes 2–17 still hold old-layout portrait
cards: regenerate each with build-tools/make_intro_cards.py and sync
it before that episode's next build; the source change alone does
not update them. The landscape card is unchanged (measured: acrostic
118–426, credit 456–486, episode title glyph bottom y=619 of 720;
YouTube has no persistent bottom overlay, so no safe-zone move is
needed). The portrait OUTRO was measured only, NOT changed: it
carries the old layout — credit glyph bottom y=1112, inside the
band; fixing it is a separate decision.
Intro card TITLE-FIRST layout — Ep1 PILOT (Nov 28, 2026): the owner
found the episode title under-emphasized ("the episode title isn't
emphasized enough. maybe it should be moved above the show title").
The card hierarchy is inverted: the EPISODE TITLE is now the
first/strongest read — drawn by make_intro_cards.py in a reserved
zone ABOVE the acrostic at up to 60 px (new fit_wrap() sizing: the
largest size whose wrap fits two lines; the old fit() shrank titles
to one line, ~36 px, which was the weakness), full-bright white with
an orange accent bar — and the acrostic + "by François" credit baked
into the stings drop below it as smaller secondary branding. Portrait:
cover art 400x400 at (160, 24); title zone y 452..604 (bar 452, title
from 468); acrostic 38 px from y=624 at 44 px pitch (glyphs
632..843), rule 858, credit 24 px at 870 — the whole block still ends
at y=897 <= 920, safe zone intact. Landscape: title zone at the top
of the right column (bar 84, EPISODE N label 102, title from 140,
glyphs to 278); acrostic 42 px from y=308 at 50 px pitch (glyphs
315..555), rule 572, credit 28 px at 586 (bottom 616). Card timing
untouched (sting trim 5.4 s, title fade-in 3.2 s, 10.0 s total, dub
master as before); the four intro sting videos were re-encoded from
the new frames with each file's original audio stream-copied.
Pre-change builders + stings + Ep1 cards are backed up under
build-tools/pre-titlefirst-backup/. STATUS: Ep1 pilot ONLY — only
intro's cards were regenerated (verify grabs:
episodes/intro/verify-introcard-v2/); Episodes 2–17 still hold
title-last cards, and the outro assets/builders still carry the
previous layout (an approved rollout would regenerate all cards and
mirror the outro builders). Series rollout PENDING OWNER APPROVAL.
Intro card TITLE-FIRST rollout — COMPLETE (Nov 28, 2026): the owner
approved the Ep1 pilot ("looks good") and chose to roll out
title-first everywhere immediately, hues later if approved. All 17
episodes' intro cards now carry the title-first layout (Episodes
2–17 regenerated with make_intro_cards.py; verified from the settled
portrait frames: every episode's title is the topmost/strongest text
and every portrait block ends at y=897 <= 920 — including Ep6, whose
two-line title lands at y=897 in the new layout; the y=921 case was
an artifact of the old layout). HUES NOT APPLIED: the EPISODE_HUES
demo table sits in make_intro_cards.py awaiting the owner's verdict,
and the rollout was generated with the table zeroed, so production
cards remain series orange. The OUTRO is mirrored: the four outro
assets' video streams are now bit-identical copies of the new intro
stings with the silent audio tracks re-muxed (stereo 48 kHz / mono
44.1 kHz, 6.000 s; portrait credit bottom y=1112 -> y=897, landscape
486 -> 617), and build_outro_portrait.py / build_outro_landscape.py
geometry now mirrors the new sting builders exactly (verified:
single-frame renders reproduce the intro stings' text bands
pixel-for-pixel). Pre-change outro builders + assets are backed up
in build-tools/pre-titlefirst-backup/. publishing/assets/
ep1-reel-cover-introcard.png was replaced with the 6.5 s frame of
the NEW Ep1 title-first portrait card, ready to swap onto the live
Reel. Cards are static inputs: episodes pick the new cards (and the
new outro) up on their next build, no cache-clear needed.
Intro card LONG-TITLE fit (Dec 4, 2026): fit_wrap() in
make_intro_cards.py requires every wrapped line to fit the column
(not just the line count) after Ep16's one-word title
("VK_EXT_swapchain_colorspace?") rendered at 60 px and overflowed;
wrap() additionally breaks a word at its underscores if it cannot
fit whole even at the floor size, so no wrapped line can exceed
the column. STALE-CARD LESSON (same day): Ep16's fixed card was
regenerated on the VM but never synced — cards sit outside the
dashboard cron's sync categories — and two Mac builds shipped the
pre-fix card. After regenerating ANY episode's cards, sync all
four card files to the Mac explicitly and byte-verify.
Per-episode HUE system — DEMO (Nov 28, 2026): at the owner's
request ("how hard is it to make the intro card graphic a different
hue for each episode?"), make_intro_cards.py now carries an
EPISODE_HUES table (slug -> degrees) and applies the rotation to the
COMPOSED card via ffmpeg's hue filter (after the title overlay, so
sting art, acrostic first letters and accent bar shift together;
white/grey text is achromatic and unaffected; layout, timing and
audio untouched). Ep1 = 0° — the series orange stays the home base.
Demo strawman assignment: even spacing by episode order,
hue(n) = (n-1) * 360/17 ≈ 21.2° steps. Demo renders (Ep1 portrait
at +90/+180/+270 beside the orange original, Ep1 landscape at
+180, and a 17-episode contact strip) live in
episodes/intro/verify-huedemo/. PRODUCTION CARDS UNCHANGED by
the demo — every production card stays as-is until the owner rules
on the system; note the table ships live in the tool, so any future
make_intro_cards.py run regenerates cards WITH the hues.
Per-episode HUE system — GOLDEN-ANGLE APPLIED (Nov 28, 2026): the
owner demoed both spacings and approved the GOLDEN-ANGLE assignment,
superseding the even-wheel strawman above. EPISODE_HUES in
build-tools/make_intro_cards.py is now computed in code from
hue(n) = ((n − 1) × 137.508) % 360 over the explicit episode order
(rounded to 0.1°): Ep1 0.0, Ep2 137.5, Ep3 275.0, Ep4 52.5, Ep5
190.0, Ep6 327.5, Ep7 105.0, Ep8 242.6, Ep9 20.1, Ep10 157.6, Ep11
295.1, Ep12 72.6, Ep13 210.1, Ep14 347.6, Ep15 125.1, Ep16 262.6,
Ep17 40.1. Ep1 = 0° — the series orange stays the home base, and
Ep1's two cards are byte-identical to the previous production cards.
All 34 production intro cards were regenerated through the normal
tool path (pre-change tool backed up in
build-tools/pre-golden-backup/). Verified: every card is 10.00 s;
every portrait block still ends at y=897; every settled portrait
frame is PIXEL-IDENTICAL to the owner-approved golden-angle demo
render in episodes/intro/verify-huedemo-golden/cards/ (so the
demo note's measured landed hues stand: Ep2 teal 165.9°, Ep3
magenta-purple 301.5°, Ep14 red-orange 18.2°, etc.).
make_infographic.py imports EPISODE_HUES and picks the golden
values up automatically (Ep1 accent unchanged). Cards are static
inputs feeding only the join: episodes pick the hued cards up on
their next build_all run, NO cache-clear needed. OUTRO: HUED per episode — DONE (Nov 28, 2026; owner ruled
option (a), "Hue the outros per episode too"). All 17
join_umbrella.py (still byte-identical to each other, md5
2a691e76…) now prefer an EPISODE-LOCAL outro card —
outro-card-landscape.mp4 / outro-card-portrait.mp4 in the episode
folder, the same lookup pattern as the intro card — and fall back
to the shared series outro (episode/series-outro-sting[-portrait]-
48k.mp4) when no local card exists. The 34 local cards are
generated by build-tools/make_outro_cards.py, which runs the
shared outro's video through the same ffmpeg hue=h=<deg> rotation
with the episode's EPISODE_HUES value (imported from
make_intro_cards.py) and stream-copies the silent audio; Ep1 (0°)
is a plain stream copy of the shared outro. Verified: all 34
cards 6.000 s, audio max −91 dB (silent), settled-frame hues
within 3.4° of the approved demo's landed hues, portrait credit
bottom y=897 on every card; a scratch Ep2 join test proved the
patched join picks the local (teal) outro and, with the local
card renamed away, falls back to the shared (orange) outro at
unchanged final duration. Outros feed only the join: episodes
pick the hued outros up on their next build_all run, NO
cache-clear needed.

Persistent PORTRAIT subsection titles (owner decision, Nov 28, 2026):
"All episodes, portrait only — persistent subsection title." In
portrait, the subsection/beat title now stays on screen for the WHOLE
subsection (until the next subsection title or the beat ends) instead
of showing ~2.9–3.6 s and fading — "it's good to remember what this
is talking about". LANDSCAPE IS UNCHANGED (brief headers stay brief).
The episode title / intro card is unchanged; support chips are
unchanged; no durations or audio changed (subtitle timings stay
valid). Mid-beat subsection titles (from subsection-title-audit.md)
REPLACE the current persistent title at their timed start and then
persist until the beat ends or the next mid title starts. Beats that
deliberately have NO header (Ep1 beat 3, "Real World Application"
removed by owner ruling) stay bare — no title is invented and the
previous beat's title does not carry over. Per-episode mechanisms:
Ep1/Ep2 — overlays.py _apply() gained a persistent item flag (fade-in
only, no fade-out); apply_port() hands the header (and Ep2 ch3's mid
titles) segment-long / until-next-title windows. Ep4/6/7/8/9/10/13/14/
15 — build_umbrella.py portrait header filter lost its fade-out
(fade-in only; the shared landscape filter keeps its 2.6 s fade-out).
Ep11/Ep12 — hdr_filters() gained a portrait-only persistent_ends
mode (each title's end = next title's start or segment end).
Ep16/Ep17 — panels.title_fc() portrait branch is persistent (titles
sorted by start, fade-in only, enable window to next start/segment
end); its landscape branch is unchanged. Ep5 — ALREADY COMPLIANT,
no change: its portrait is a designed panels.py frame whose title is
drawn at the top for the whole beat. Ep3 — CONVERTED (see below).
Banner style/position per episode is exactly as before — only the
timing changed; in blurred-pad layouts the banner sits at the top of
the 720x1280 frame, clear of the centred clip (~y437–842) and of the
caption zone (MarginV 330). Ep8/Ep17 keep their cached-segment skip
logic, so the owner's rebuild must clean first (see rebuild block in
the rollout report). Verified per episode from test portrait
segments + frames in each episode's verify-persistent-titles/.
Ep3 header conversion (Nov 28, 2026): Ep3's titles ("What is a Hue",
"What is Saturation?", …) were BAKED INTO the landscape clips by
make_clips.py (black band, orange left text, ~3.2 s) — the outlier
that triggered this change; in portrait they shrank mid-frame.
Fixed at the source: make_clips.py header()/header_at() now return
None (clips render header-free; _header_img kept for reference), and
build_umbrella.py gained an overlay header system — landscape brief
(~3.2 s, recreating the baked band's look), portrait an Ep2-style top
banner (dark banner y 96–176, orange top rule, white centred text)
that PERSISTS. Beat 4's mid-beat "What is Lightness?" (word share
28/77) replaces "Value vs Lightness" at its start in both
orientations (brief in landscape, persistent in portrait). Title
list = panels.TITLES. make_portrait.py is flagged as a legacy mirror
that does NOT apply the banner — build_umbrella.py is the production
path. NOTE: because the baked headers lived in the clips, Ep3's
owner rebuild must re-run make_clips.py before build_all (see the
rebuild block). Same ride-along fix in make_clips.py b4(): the
orange "vs" between the HSV/HSL profiles is now drawn centred at
(555, 380) with anchor="mm" — the profiles sit at px 110 and 700
(300 wide × 380 tall at y=190; spans 110–410 and 700–1000, centre
between them x=555, vertical centre y=380); the old (470, 330)
top-left draw landed its visual centre around (494, 350). Verified
from a rendered beat-4 frame (measurement in
episodes/hsv/verify-persistent-titles/).

## State as of Nov 26, 2026

- The full 17-episode series was produced and delivered with the old Helio
  narration; it is being RE-VOICED with Rueful Umbrella and rebuilt with the
  CHAOS branding, 4 s music title cards, and the visual standards above.
- Production has moved to the owner's MacBook (much faster than the build
  VM's ~1.5 shared CPUs). Ep9 was the pilot: built end-to-end on the Mac.
  Division of labor: the assistant authors everything on the VM (scripts,
  narration, fixes); the owner builds locally with build_all.py. Changed
  production inputs are flushed to the Mac continuously (10-minute job,
  manifest-based).
- Narration + build_umbrella.py for Ep12, 14, 16, 17 are DONE and synced;
  Ep1 has a standard build_umbrella.py too (its one-off audition script is a
  dead end — ignore it). make_subtitles.py exists for all 18 episodes.
- TTS caveat: the voice backend occasionally produces a "dragged" take
  (~60 wpm, long silences) for a passage — Ep14 beat2 came out 3.2× too
  long. Always duration-check new narration against the original (flag
  >1.6×); the fix is re-recording in sentence groups and concatenating.
  Second symptom (Nov 26, 2026): a "false-start" take — a mangled first
  attempt at a sentence, ~1.5 s of dead silence, then a clean restart,
  all baked into the MP3 (Ep13 beat4, heard at ~2:02 in the joined cut).
  Full-file Whisper transcription can MISS this (its language model
  absorbs one of the two bursts); verify suspected repeats with
  isolated-window transcription plus a fine-grained energy profile.
  The fix is the same: re-record the beat (sentence groups if needed).
- Pronunciation rule (Nov 26, 2026): acronyms pronounced as WORDS are
  written as words in spoken text — MPEG = "em-peg", JPEG = "jay-peg",
  ACES = "Aces"; acronyms pronounced as letters stay spaced (D V B,
  R G B). Deliberate exception: SMPTE stays letter-spelled ("S M P T E")
  by owner ruling (Nov 26, 2026), despite the industry "simp-tee"
  habit — do not "fix" it.
- `dashboard.html` (generator: `build-tools/gen_dashboard.py`) tracks
  production state; it is refreshed by a scheduled job on the assistant's
  side while production runs.
- File sync: finished, verified files are mirrored to the owner's Mac at
  /Users/fcoulombe/src/ColorScienceBook/ (this folder). Files over 50 MB are
  split into .part-aa/.part-ab pairs for transfer. The Mac may be asleep —
  a failed write means "sync pending", not breakage.
- Known cosmetic issue: on some beats of Eps 7/12/16/17 the topic header
  briefly overlaps the diagram's own top title for ~3 s (headers stay
  legible). Fix = re-render header overlays per episode; owner hasn't ruled.
- Reproducibility rule (owner): the scripts and files must be able to
  re-create every episode from scratch. Keep that true — when you change a
  step, change the script, not just the output.

- EP3 BUILD FIX (Nov 28, 2026): Ep3's build_umbrella.py landscape header chain (from the persistent-title rollout) consumed filter label [lv] but loop_fc() was called without out="lv", so it emitted [v] — unlinked pad + duplicate label, ffmpeg exit 234 on every landscape beat; the owner's full build failed at Ep3 seg1. Fixed at the source (loop_fc(clip, d, out="lv")), verified by running the episode's real build_umbrella.py end-to-end on the VM (plains 179.33/179.35 s, headers verified in frames, grabs in episodes/hsv/verify-ep3fix/), synced byte-verified. Lesson: rollout test harnesses must execute the shipped build script's literal filter strings, not a parallel replica chain — the replica wired [lv] correctly and masked the bug. Details in episodes/hsv/manifest.md.

CICP move (owner, Dec 8, 2026): H.273 / CICP moved from Episode 29
to Episode 21, immediately after swapchain — the swapchain episode's
"a label, not a conversion" thesis is CICP's whole subject, and its
code points namecheck Ep10's BT standards, Ep11–13's matrix and
Ep16/17's PQ (transfer 16) and HLG (transfer 18). RGBM -> 22,
BC6H -> 23, Light -> 24, Optics -> 25, Display -> 26, Projectors
-> 27, Screens -> 28, Paint -> 29; rainbow stays 30. The 8 produced
folders were renamed to match, cards/outros regenerated at the new
positional hues (CICP 230.2°, RGBM 7.7°, BC6H 145.2°, Light 282.7°,
Optics 60.2°, Display 197.7°, Projectors 335.2°, Screens 112.7°,
Paint 250.2°), and stale drawn "Episode N" corner labels in four
panels.py files (Light 13, Optics 15, Projectors 17, Paint 19 —
pre-Dec-6 numbers) were corrected to the new numbers. The spoken
cross-reference audit found NO numbered references in Ep20–28
narration (relative references only — Display's "next episode /
next-but-one" still land on Projectors / Screens), so no
re-records were needed; Ep20's staging (ueqVTpBPNSw) stands.
(Superseded Dec 9, 2026: Ep20 was re-staged with the menu fix as
K0FyxOSgSv0 and ueqVTpBPNSw was deleted — see the Ep20 manifest.)
(Superseded again Dec 20, 2026: the staged upload was replaced with
the fixed cut as jn9Xdd9bGQo, 326.23 s, at the owner's request so he
can verify the fix; K0FyxOSgSv0 was deleted — never link it. Ep19's
live description has no Next line, so no chain repair was needed.)
(Published the same day: the owner approved the fixed cut on sight
of the re-upload and ordered it published — Ep20 is YouTube LIVE at
jn9Xdd9bGQo, appended to the master playlist at position 20, and
Ep19's description gained its Next line. The Mar 3, 2027 feed slot
stands.)

CICP move REVERSED (owner, Dec 19, 2026): H.273 / CICP moved from
Episode 21 back to Episode 29, immediately before the rainbow
finale — the owner judged the episode specific to video codecs and
formats, so it belongs towards the end of the series, after the
codecs material, rather than inside the HDR block; the Dec 8
rationale (it extends Ep20's label thesis) was reconsidered, the
Vulkan enums being whole color spaces rather than the three-number
triple. RGBM -> 21, BC6H -> 22, Light -> 23, Optics -> 24,
Display -> 25, Projectors -> 26, Screens -> 27, Paint -> 28;
rainbow stays 30. The 9 produced folders were renamed to match
(ep22-rgbm -> rgbm, ep23-bc6h -> bc6h,
ep24-light-perception -> light-perception,
ep25-optics-lenses -> optics-lenses,
ep26-display-fundamentals -> display-fundamentals,
ep27-projectors -> projectors, ep28-screens -> screens,
ep29-paint -> paint, ep21-h273-cicp -> h273-cicp),
cards/outros regenerated at the new positional hues (RGBM 230.2°,
BC6H 7.7°, Light 145.2°, Optics 282.7°, Display 60.2°,
Projectors 197.7°, Screens 335.2°, Paint 112.7°, CICP 250.2°) and
the four drawn "Episode N" corner labels updated (Light 23,
Optics 24, Projectors 26, Paint 28). All nine episodes rebuilt on
the VM (owner away from his Mac; VM builds authorized for now).
The same pass spliced a corrected beat-4 line into CICP
(single-sentence splice, Rueful Umbrella; pre-fix take kept as
audio-umbrella/beat4-pre-default-fix.bak.mp3): the old line
claimed a player handed no label "assumes BT.709"; the verified
convention is resolution-based — BT.601 for standard definition,
BT.709 for high definition (FFmpeg and mpv both resolve
unspecified this way; H.273 itself defines no default). A BT.601
name chip was added at the new spoken mention (series chip rule).
Spoken cross-reference audit for this move: ONE positional
reference breaks — CICP beat 1's "The last episode showed the
display being told, live, at the swapchain" (its new predecessor
is Paint, Ep28; swapchain is Ep20) — flagged to the owner,
NOT rewritten. Display's "the next episode goes deep on
projectors" still lands correctly (Display 25 -> Projectors 26).
Staged-chain fallout (action deferred to the already-pending
re-stage): the staged Unlisted descriptions for Ep20–23 carry the
old chain — Ep20's Next names CICP (now Ep29; its next is RGBM),
BC6H's Previous names CICP, and the staged CICP upload
(youtu.be/Dk4OG-gGGK8) is now Ep29, so its chain position is
wrong until re-staged. No uploads were touched or deleted.
