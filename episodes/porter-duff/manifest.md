# What is Porter-Duff? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep60-porter-duff-script-draft-2026-12-20.md), used
verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 60**, in the Alpha Compositing section (58–63) of the
108-episode order. Card hue: hue(60) = ((60−1)×137.508) mod 360
= 193.0°.

STATUS (Dec 21, 2026): PREP-ONLY, per the owner's pipeline change of
Dec 21, 2026 (09:58 EST) — every production input is complete and
verified in this folder; NO finals were built into files/out/ for
this episode. The Mac `build_all` run produces the finals with no
further work. Files that do NOT ride the 10-minute sync and must be
pushed in bulk: intro-card.mp4, intro-card-portrait.mp4,
outro-card-landscape.mp4, outro-card-portrait.mp4, timings.json,
script.md, subtitles/, script.<lang>.md, chapters.md, manifest.md,
source.md.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (4 beats: 1 Two Pixels, Laid on Top of Each Other · 2 Over:
The Painter, as Algebra · 3 In, Out, Atop, Xor: The Cookie Cutters ·
4 Plus, and the Shape of the Whole Family; 11/10/10/9 sentences).
Porter & Duff 1984 governs the substance (no Wikipedia article).
Production rules honored: the operator count is never stated
(sources disagree); "xor" is spoken "exclusive-or" at first use.
Facts are anchored in source.md. American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026. Raw takes 70.16 / 77.24 /
83.40 / 72.04 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.36, 2: 0.49,
3: 0.36} brings the first three joins to ≈0.73 s of air. Loudness
at build time: the series chain, −16 LUFS / TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic, no people, no
readable text): plate-panes.mp4 (translucent colored glass panes).
Programmatic overlays carry the information: the four-region
coverage diagram, the over formula build, the in/out/atop/xor
operator grid and the plus addition stay drawn; the operator-name
chips land on their spoken words. Diagrams were verified from
rendered frames (the four regions and the operator grid were
re-drawn once after the first frame check showed a too-small
overlap). Beat clips at full segment length, 1280×720, 30 fps:
76.70 / 84.53 / 91.10 / 78.40 s (segments 76.62 / 84.45 / 91.01 /
78.30 + encoder padding). VM render adaptations as in the
neighbouring manifests (this VM only).

## COVER VERIFICATION (from the rendered cards, frames at 4.6 s)
- Landscape intro card: "Episode 60" and "What is Porter-Duff?"
  seen exactly, Title Case. Saturated-pixel circular mean hue
  218.8° → implied base sting hue 25.8° (218.8 − 193.0) — hue OK.
- Portrait intro card: "What is Porter-Duff?" (title only), mean
  hue 220.2° → implied base 27.2° — hue OK.
- Outro cards: the shared series outro hue-rotated to 193.0°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
porter-duff.en.studio.srt. Plain total 330.38 s. Cue counts:
en 98, fr 93, es 91, it 92, pt-br 88, pt-pt 87, zh 66, pa 78.
Translated scripts script.<lang>.md — machine-draft translations,
sentence-aligned [11,10,10,9] in every language. Chapters in
chapters.md. Segments (plain cuts): 76.62 / 84.45 / 91.01 / 78.30 s.

## TIMINGS note
timings.json was produced with the VM memory fallback the whole
Dec 21, 2026 fleet used: faster-whisper **base** (int8, beam 1,
45 s chunks) instead of small (repeated OOM kills on this shared
VM). Standard make_timings.py alignment and format;
make_timings.py (small) can regenerate on the Mac if desired.

## SCRATCH VERIFICATION (VM, Dec 21, 2026)
The full chain was exercised in a scratch copy
(~/workspace/.scratch-verify/files/episodes/porter-duff, mirrored
tree depth, x264 threads capped at 3 and the plain-assembly at
veryfast/crf 16 in the scratch copy ONLY — the real folder's
scripts are untouched): headers generated; all four landscape
segments built through the loudness chain (compressor + measured
loudnorm + room-tone bed + header overlay + burned-caption .ass
generation); the landscape plain assembled and verified at
330.436 s (target 330.38 + encoder padding), 1280×720. Portrait
segment 1 built; the remaining portrait segment encodes were
repeatedly OOM-killed on this shared VM (the same encode completes
routinely on the Mac, where the canonical build runs), so the
final join was not re-verified here. No finals exist in this
folder's out/ — by design (prep-only).

## DEVIATIONS FROM THE DRAFT
None in the narration.

## PLUS DEDUPE + STALE-POINTER FIX — Dec 23, 2026
François's decision (Dec 23, 2026): Ep24 Porter-Duff and Ep26
Additive and Blend Modes stay separate episodes, but Plus is
deduped — Ep26 keeps the full Plus treatment; Ep24 beat 4's Plus
passage shrinks to a family-portrait mention. The old passage
also carried a stale line the audits missed: it called additive
blending "the whole subject of the next episode," but the next
episode is Premultiplied Alpha (Ep25) — the same beat's own
close says so. Beat 4's first three sentences were replaced
with four: the plus description now ends at "...two lights
occupy the same pixel." and a new sentence follows — "It is the
family's odd one out — and it comes back two episodes from now,
opening the blend modes, where adding light is the whole
subject." The rest of beat 4 is unchanged. Beat 4: 9 → 10
sentences in every language; the removed "next episode"
additive claim is gone from all 8 subtitle tracks, the EN
studio SRT and all 7 translated scripts (verified per file).
Whole-beat re-record (Rueful Umbrella, no splices): raw take
72.04 → 75.12 s; fitted segment 78.30 → 81.65 s; beat-4 speech
78.02 → 81.35 s. Timings re-derived with faster-whisper
**small** (this pass; beats 1–3 reproduced from the same
pass). Subtitle cue counts now: en 99, fr 93, es 91, it 92,
pt-br 89, pt-pt 88, zh 67, pa 79; plain total 333.73 s.
make_clips.py beat4() anchors remapped +1 at/after the
insertion (scene 1 now spans the whole Plus passage, t < A[4];
algebra plate A[4]–A[7], band at A[6]; closing list from A[7],
Next chip at A[9]) and scene 1's header retitled "One member
breaks the pattern" (the two-glow plus demo itself is
unchanged). Beat-4 clip re-rendered: 78.40 → 81.73 s, full
decode clean, scene boundaries frame-checked against the new
narration. Chapters unchanged (beats 1–3 untouched; beat 4
still starts 4:22). Non-syncing files pushed to the Mac
serially, byte-verified; episode NOT rebuilt, staged YouTube
upload NOT touched.

## OPERATOR-EXAMPLE REWORK (Dec 23, 2026, owner-approved)
The flat gold/cyan squares in beats 2–4 are replaced by one shared
pair of real pictures, combined by a true Porter-Duff compositor
(`_pd` in make_clips.py — premultiplied math, standard factors for
over / in / out / atop / xor / plus): the BACK is a PIL dusk-landscape
card (gradient sky, moon, layered ridges, rounded-rect silhouette)
and the FRONT is a warm smoke wisp with real partial alpha (0 at the
edges, ~0.85 in the dense core), so every "both" region is a genuine
per-pixel blend. Beat 1 is untouched.

- Beat 2 (Over): landscape card in place; the wisp slides and fades
  in over it (entrance fade now applies at u=0, so the wisp is
  invisible before its anchor). RE-RENDERED and verified:
  clips/beat2.mp4 = 84.53 s (matches the pre-rework clip; full decode
  clean). Settled frame shows the true over blend where the wisp
  crosses the card.
- Beat 3 (In / Out / Atop / Xor): the same pair at identical
  positions in all four panels; only the operator differs.
  RE-RENDERED and verified: clips/beat3.mp4 = 91.10 s (matches the
  pre-rework clip; full decode clean). Pixel-sampled at the dense
  overlap (αf 0.78, αb 1): In returns the front pixel unchanged,
  Out returns zero, Atop returns alpha 1 with the front-over-back
  blend, Xor returns the back colour at alpha 1−αf (the smoke is
  knocked out; only the mathematically correct (1−αf)-weighted
  landscape ghost remains). Back-only and front-only sample points
  also check out for all four operators, and the rendered frame's
  pixels match the computed arrays.
- Beat 4 (Plus): the new plus scene is IN THE CODE (two radial light
  glows — warm and cool — combined with the real plus, the overlap
  lens brighter than either source), but the clip is NOT RENDERED:
  beat 4's narration is being rewritten (the Plus dedupe), and
  clips/beat4.mp4 is intentionally absent until the rewrite job
  re-renders it against the new timings. Do not treat
  clips/beat4.mp4.bak (the pre-rework clip) as current.

Portrait framing for beats 2–3 was checked the way build_umbrella.py
derives it (landscape scaled to 720×405 over a blurred pad): both
beats' panels, labels and formulas stay legible. The episode was not
rebuilt and the staged YouTube upload was not touched; the new clips
reach the Mac via the sync cron. The .bak files in clips/ are the
pre-rework renders, kept for reference.

---

## Dec 23, 2026 (evening) — practical operator examples, animated finale, and one successor sentence (owner-approved 17:57 + 18:07 EST)

**Beat 3 — gear-and-wash panels (visuals only).** The smoke-over-landscape
panels are replaced by one practical pair in all four panels: BACK = a pale
slate-grey gear icon (178, 186, 198), drawn at 4x and downscaled so the rim
carries real partial alpha (776 rim pixels between 0.05 and 0.95; glyph
152 px across, centre hole part of the silhouette); FRONT = a translucent
amber paint wash (243, 170, 66), a soft diagonal band peaking at alpha
0.88, narrower than the gear and spilling past it on both sides. Same _pd
compositor and true factors; per-panel choreography on the existing
anchors (In A[1], Out A[2], Atop A[4], Xor A[6]): ingredients (gear fades
in, wash wipes across into the plain overlap) → the operation lands as the
operator is named → hold. Panel labels unchanged.
Array verification (pre-encode, exact): IN alpha == αf·αb everywhere and
its colour is pure wash amber wherever present (no back grey anywhere);
OUT alpha is exactly 0 inside the gear (a true hole) and equals the wash
outside; ATOP alpha equals the gear alpha (max err 6e-8) — whole gear,
grey where unwashed, amber-over-grey where washed, nothing outside the
silhouette; XOR inside the gear is the gear grey at alpha (1 − αf) — the
honest thin-wash ghost (at the dense-wash sample αf = 0.52 the ghost sits
at 0.48) — and equals the wash outside. Rendered-clip sampling (over the
panel colour) matches within ≤4/255 at every flat-region sample; the one
rim sample deviates up to 25 in blue because it sits on a 1-px alpha
cliff where x264 4:2:0 chroma smears the edge — the arrays underneath are
exact. clips/beat3.mp4 re-rendered at the identical 91.100 s, full decode
clean. Pre-rework clip kept as clips/beat3.pre-gear.bak.

**Beat 4 finale — the sentences performed (visuals).** The t ≥ A[7]
text-over-black sequence is replaced: S8 plays as three crossfading
vignettes on the spoken clause onsets (photo-editor landscape cards
stacking with a real over; an OS window sliding over a desktop, its soft
shadow honestly composited; a game particle bursting with real plus over
a darkened plate, the overlap brighter than either source), captions
arriving with the motion; S9 is the storage cascade — six pixels (colour
chip beside its alpha chip) scaling by their alpha one by one until the
row sits premultiplied; S10 folds the stored row into a strip that
slides down and clicks into place as the existing "Next — premultiplied
alpha" chip fades in around it. Plus scene and algebra plate (S1–S7)
unchanged. Frame-checked from the rendered clip at the new anchors.

**Beat 4 narration — ONE sentence changed (owner-approved 18:07 EST).**
OLD: "It is the family's odd one out — and it comes back two episodes
from now, opening the blend modes, where adding light is the whole
subject."
NEW: "It is the family's odd one out — and it comes back two episodes
from now as a whole episode of its own, where adding light is the whole
subject."
(Reason: Ep26's approved refocus makes it a purely additive episode — it
no longer opens the blend modes.) Updated in script.md, panels.py,
make_subtitles.py (all 7 translated tables) and all 7 translated scripts,
each with a faithful translation of the new sentence. Beat 4 re-recorded
WHOLE (Rueful Umbrella, umbrella_record.py); independent faster-whisper
small ASR confirms the new sentence verbatim and the old sentence absent.
timings.json re-derived (make_timings.py, faster-whisper small; beats
1–3 sentence starts verified identical to the previous file). New beat-4
anchors: S8 at 52.52, S9 at 65.61, S10 at 76.13; clause onsets 55.11 /
58.89. New durations: beat-4 segment 81.91 s (was 81.35 fitted / 81.73
clip), plain total 333.99 s, expected landscape-with-intro-outro
**350.99 s** (was 350.80). clips/beat4.mp4 re-rendered against the NEW
timings (82.00 s with the render's standard pad; the build trims to the
segment), full decode clean. All subtitle tracks regenerated (en 100,
fr 94, es 92, it 93, pt-br 90, pt-pt 89, zh 67, pa 80 cues; studio 100 at
+10 s); beats 1–3 cues verified identical to the previous files in every
language, the new sentence present (translated) in beat 4 of every
track. chapters.md unchanged — beat start times did not move.

Portrait legibility re-checked the build_umbrella way (720×405 over the
blurred pad): gear panels, labels, cascade chips and the Next chip all
stay legible. The episode needs a Mac rebuild; the staged upload
https://youtu.be/kPZl-mvYGf4 stands until then. Nothing public.

---

## TRIM TO STANDARD — Dec 24, 2026 (owner-approved plan, executed in full)

Owner decision (Dec 24, 2026, publishing chat): the staged Alpha episodes
over the length ceiling trim to the locked standard before anything
publishes; Ep24 joined the batch the same morning. Plan:
files/doc-review/alpha-trim-proposals-2026-12-24.md (Ep24 section) —
every cut and compression applied exactly as written there.

**Narration: 805 → 635 words** (beats 183/201/222/199 → 139/150/167/179;
sentences 11/10/10/10 → 9/9/8/9). The plan's headline said 633: its
per-cut deltas were one word optimistic in beat 2 (the cut "shortest
summary" sentence measures 15 words, not 16) and one in beat 4 (the
"Step back" merge saves 8, not 9). The plan's replacement texts were
applied verbatim; 635 is within the plan's ±5 tolerance and under the
660 cap. All four beats CHANGED, so all four were re-recorded WHOLE
(Rueful Umbrella, umbrella_record.py, no splices). New raw takes
55.92 / 58.24 / 63.56 / 68.16 s (were 70.16 / 77.24 / 83.40 / 75.36);
fitted segments 61.14 / 63.79 / 69.45 / 74.09 s; **plain total 268.47 s**
(was 333.99); **expected landscape-with-intro-outro ≈ 285.5 s ≈ 4:45**
(the plan estimated ≈4:40 at the old takes' pace; the new takes run a
touch slower — still well under the 5:00 ceiling).

Preserved verbatim, as required: the beat-4 successor sentence ("It is
the family's odd one out — and it comes back two episodes from now as a
whole episode of its own, where adding light is the whole subject.") in
script.md, panels.py and all 7 translated tables (byte-identical to the
pre-trim tables); the Plus dedupe (Plus treated exactly once, as the odd
one out; its beat-1 roster mention unchanged); beat 3's four operator
definitions and the gear/amber demo content (wording compressions only);
beat 4's finale vignettes, storage cascade and both Ep25 handoffs.
Independent faster-whisper small ASR of the new takes confirms the
successor sentence present and every cut passage absent ("deceptively
simple", "on the page", "in one breath", "shortest summary", "rover",
"exotic", "quietly", "at all" — none spoken).

**Translations:** all 7 tables in make_subtitles.py rebuilt to the new
sentence alignment [9, 9, 8, 9] — unchanged sentences carried over
byte-identical, changed sentences re-drafted to mirror the English cuts
(pt-BR and pt-PT kept distinct). Subtitle cue counts now: en 81, fr 76,
es 72, it 77, pt-br 72, pt-pt 72, zh 56, pa 64; studio SRT 81 at +10 s.
timings.json re-derived (make_timings.py, faster-whisper small).
chapters.md updated: beats at 0:10 / 1:11 / 2:15 / 3:24.

**Anchor remaps in make_clips.py** (sentence indices shifted by the
cuts): beat 1 — plate scene now t < A[4], headers on A[1]/A[3], regions
at A[5], decision band A[6]–A[8], roster chips word_onset(1, 8, …);
beat 2 — chaining visual at A[6] (the "normal painting operation" chip
keeps index A[5], which now lands on the painter's-algorithm sentence
the cut summary belonged to); beat 3 — panel anchors A[1]/A[2]/A[4]/A[6]
unchanged, the reverse-twin chip block REMOVED with its sentence;
beat 4 — plate scene t < A[6], algebra band at A[5], finale on A[6]
(vignettes, word_onset(4, 6, "when", occ 1/2)), cascade on A[7]/A[8].
All four clips re-rendered against the new timings: 61.23 / 63.87 /
69.53 / 74.17 s, full decode clean; frame checks confirm the roster
chips, the four resolved gear/wash panels, the OS-window vignette and
the folded cascade + Next chip all land on the new narration. Old clips
kept as clips/beatN.pre-trim.bak. plate-panes.mp4 untouched, as planned.
One deliberate non-change: the Next chip's on-screen subtitle still
reads "The storage the algebra quietly assumed" — chip text from the
Dec 23 design, outside the narration plan's scope.

The episode needs a Mac rebuild; the staged upload stands until the
trimmed packages are refreshed. Nothing public.
