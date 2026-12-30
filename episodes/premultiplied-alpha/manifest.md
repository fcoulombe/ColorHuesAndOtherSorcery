# What is Premultiplied Alpha? — build manifest

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

Produced Dec 21, 2026 under the owner's production order for the
Alpha Compositing section (Dec 21, 2026 "Go"), on the approved draft
(files/doc-review/ep61-premultiplied-alpha-script-draft-2026-12-20.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 61**, in the Alpha Compositing section (58–63) of the
108-episode order. Card hue: hue(61) = ((61−1)×137.508) mod 360
= 330.5°.

STATUS (Dec 21, 2026): PREP-ONLY, per the owner's pipeline change of
Dec 21, 2026 (09:58 EST) — every production input is complete and
verified in this folder; NO finals were built on the VM and nothing
sits in files/out/ for this episode. The Mac `build_all` run
produces the finals with no further work. Files that do NOT ride
the 10-minute sync and must be pushed in bulk: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md, subtitles/,
script.<lang>.md, chapters.md, manifest.md, source.md.

## SOURCE note
Narration is the owner-approved script draft of Dec 20, 2026, used
VERBATIM (4 beats: 1 The Multiply Done Early · 2 Filtering Is Where
It Pays · 3 Light That Occludes Nothing · 4 The Price, and the
Label That Matters; 13/11/12/10 sentences). Production rules
honored: the worked example is exactly (0, 0.7, 0, 0.5) →
(0, 0.35, 0, 0.5); the "close to mandatory" hedge is kept;
mipmapping is never named (Ep96 owns it); the filtering fringe of
beat 2 is kept distinct from Ep8's gamma fringe. Facts are anchored
in source.md (Porter & Duff 1984 governs). American "color" in all
show text.

FLAG (owner awareness, no action taken): beat 2's narration says
fringes were blamed on "blending in encoded space" (Episode Eight).
The wording is the approved draft's, recorded verbatim; every
on-screen text in this episode says "gamma space" per the series
wording rule.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per beat
in audio-umbrella/, recorded Dec 21, 2026. Raw takes 86.52 / 76.04 /
79.00 / 79.88 s; fitted at ATEMPO 0.92. TAIL_PAD {1: 0.43, 2: 0.51,
3: 0.23} brings the first three joins to ≈0.73 s of air. Loudness
at build time: the series chain, −16 LUFS / TP −1.5 target.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plates
(1280×720, 24 fps, 10.000 s, dark photographic, no people, no
readable text): plate-panes.mp4 (translucent colored glass panes),
plate-flame.mp4 (a candle flame in darkness — beat 3's emission
plate). Programmatic overlays carry the information: the
straight-vs-premultiplied pixel cards with the worked example, the
filtering-halo demo (straight bleeds, premultiplied stays clean),
the precision staircase and the PNG/OpenEXR format split stay
drawn. Chips land on their spoken words. Beat clips at full
segment length, 1280×720, 30 fps: 94.57 / 83.23 / 86.17 / 86.90 s
(segments 94.47 / 83.16 / 86.10 / 86.83 + encoder padding). VM
render adaptations as in the neighbouring manifests (rawvideo
frame stream, JPEG plate cache, veryfast/crf 20 clip encodes —
this VM only).

## COVER VERIFICATION (from the rendered cards, frames at 4.6 s)
- Landscape intro card: "Episode 61" and "What is Premultiplied
  Alpha?" seen exactly, Title Case. Saturated-pixel circular mean
  hue 358.9° → implied base sting hue 28.4° (358.9 − 330.5) —
  hue OK.
- Portrait intro card: "What is Premultiplied Alpha?" (title
  only), mean hue 359.7° → implied base 29.2° — hue OK.
- Outro cards: the shared series outro hue-rotated to 330.5°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
premultiplied-alpha.en.studio.srt. Plain total 350.56 s. Cue
counts: en 104, fr 95, es 90, it 93, pt-br 90, pt-pt 90, zh 71,
pa 84. Translated scripts script.<lang>.md — machine-draft
translations, sentence-aligned [13,11,12,10] in every language.
Chapters in chapters.md. Segments (plain cuts): 94.47 / 83.16 /
86.10 / 86.83 s.

## TIMINGS note
timings.json was produced with the VM memory fallback the whole
Dec 21, 2026 fleet used: faster-whisper **base** (int8, beam 1,
45 s chunks) instead of small (repeated OOM kills on this shared
VM). Standard make_timings.py alignment and format;
make_timings.py (small) can regenerate on the Mac if desired.

## DEVIATIONS FROM THE DRAFT
None in the narration. See the FLAG above for the one wording
tension (draft wording kept verbatim; screen text follows the
series rule).

## SENTENCE ADDED — Dec 23, 2026 (owner-approved)
At François's direction (Dec 23, 2026), one sentence was added to
beat 1, immediately after the formula-collapse sentence and before
"The whole Porter-Duff family…": "It is also cheaper arithmetic:
one multiplication per channel, already paid, that no composite in
the chain has to spend again." Carried through every copy:
script.md, panels.py (NARR; DISPLAY derives), make_subtitles.py
tables (all 8 languages, beat-1 index 11), and the 7 translated
scripts (regenerated from the tables). Beat 1 re-recorded WHOLE
with Rueful Umbrella: raw take 86.52 → 100.44 s; fitted speech_end
93.739 → 108.891 s. Independent ASR check confirms the sentence is
in the audio at the right place. timings.json re-derived with
faster-whisper **small** (the Dec 21 base fallback superseded for
all four beats; beats 2/4 speech_ends unchanged, beat 3 within
0.03 s). Subtitles regenerated: cue counts en 106, fr 97, es 92,
it 95, pt-br 92, pt-pt 92, zh 73, pa 86; plain total 350.56 →
365.69 s. chapters.md updated (beats at 0:10 / 1:59 / 3:22 /
4:48). Anchor shift for beat 1 visuals: new sentence = index 11;
old 11 → new 12, old 12 → new 13; indices 0–10 unchanged.
Non-syncing files (script.md, timings.json, subtitles/, translated
scripts, chapters.md) pushed to the Mac serially, byte-verified,
Dec 23, 2026. Beat clips NOT re-rendered on the VM (the beat-1
visual rework re-times to the new timings; finals remain a Mac
build).

## VISUAL REWORK — beats 1–2, Dec 23, 2026 (owner-approved)
Beat 1's static pixel cards are replaced by the multiply-gate
sequence, re-timed to the new beat-1 timings (14 sentences; new
sentence at index 11, anchors remapped: old 11 → 12, old 12 → 13,
indices 0–10 unchanged). A stream of glowing green discs crosses
three backdrop lanes: phase 1 lands each disc with a "× α" flash
and a running "multiplications" counter (stops at ×10); the
stream then routes through a glowing α gate — the hero disc
crosses with readout chips "Green 0.7 · α 0.5" (A[6]) →
"Green 0.35 · α 0.5" (A[7]) — and post-gate discs land dimmed
with no flash and no counter tick. The hero then holds centre
for emission / occlusion (captions verbatim: "Emission — the
light it contributes" / "Occlusion — what it blocks", A[9]),
and the beat closes on the over formula collapsing at A[10]:
the straight form appears with "front × α front" highlighted,
the term folds away, and the line settles into the collapsed
band ("Front over back = front + back × (1 − α front)"); the
existing closing band lands at A[13].
Beat 2's grid demo is replaced by a real-math interpolation
demo: a red-orange sprite whose transparent surround stores blue
at α = 0, resized with REAL resampling in two panels — straight
(channels resized independently; the hidden blue averages in
and the sprite grows a blue halo) vs premultiplied (weighted,
resized, divided back; the edge stays clean) — over an
interpolation strip between an opaque red pixel and a
transparent blue one (straight passes through muddy purple;
premultiplied fades cleanly through transparent red). All
beat-2 headers, captions and anchors unchanged.
Re-rendered on the VM Dec 23, 2026 (serial, thread-capped)
after a daemon restart killed the first render mid-beat-1:
clips/beat1.mp4 109.70 s (segment 109.60 + padding),
clips/beat2.mp4 83.23 s (segment 83.16 + padding); both pass a
full decode check. Frame-verified by eye: phase-1 flash +
counter (×2 at 4.6 s, ×5 at 10.0 s), disc positions differ
between frames 1 s apart (motion), gated chain landing with no
flash (30.3 s), hero mid-gate with the 0.7 chip (44.5 s), hero
landed with the 0.35 chip (52 s), emission/occlusion hero with
both captions (66 s), formula pre-collapse with the highlighted
term (74 s) and post-collapse settled form (82 s), closing band
(103 s). Beat 2 settled frame (70 s): straight strip runs
red → muddy purple → blue, premultiplied strip fades red →
transparent; fringe-pixel means at the shrunken size — straight
RGB (91, 81, 189) vs premultiplied (115, 75, 149): the blue
halo is in the straight panel only. Portrait framing checked
the way build_umbrella.py derives it (720×405 band over a
blurred pad): all content inside the band and legible in both
beats. Episode NOT rebuilt; staged upload untouched. Finals
remain a Mac build.

## BEAT 1 + BEAT 2 VISUALS REWORK v2 — Dec 23, 2026 (owner-approved proposal: doc-review/ep25-opening-and-filtering-proposal-2026-12-23.md)

VISUALS ONLY — narration, script.md, timings.json, panels.py and all
subtitle files untouched. Both clips re-rendered at identical durations
(beat1 109.70 s, beat2 83.23 s, full decode clean); expected episode
final stays 382.73 s.

BEAT 1 — the multiply gate is RETIRED. It argued the wrong side: ten
different discs each compositing once is the premultiplied pattern, not
the redundancy; its counter tallied landings, not the per-channel
multiplications the performance sentence claims; and the cost argument
ran a minute before the sentence it illustrated. New design: ONE hero
element composited over a chain of FOUR successive backdrop cards
(crops of the episode's panes plate), twice. Straight run: formula
strip with "front × α front" lit per composite, R/G/B channel ticks
per composite, "inside composites" tally climbing ×3/×6/×9/×12; the
back-scale term "back × (1 − α front)" is shown greyed in BOTH runs
and never counted (it exists in both forms — the honest count is the
front term only: 3 channels × 4 composites = 12 vs 0). S1 performs
the weighting on visible numbers (Green 0.7 → 0.35). The storage
moment (S7) morphs the chip to "Green 0.35 · α 0.5" beside the
separate tally "Paid once, at storage ×3"; the composites tally does
not move. Kept from the Dec 23 build: hero ride chips, the
emission/occlusion hero dressing, the _formula collapse, the closing
band. Payoff (S11, the performance sentence): the chain replays
premultiplied — the front-term slot sits EMPTY at every composite,
the run tally stays ×0, and the final hold shows both tallies
("Straight — ×12 inside the composites" / "Premultiplied — ×0 · paid
once, at storage"). S12 flashes the family operators in collapsed
premultiplied forms under the stack.

BEAT 2 — panels, headers, captions, anchors and the interpolation
strip kept; the demo content replaced. (i) Stored-data reveal per
panel: the sprite's stored RGB with alpha forced opaque — straight
shows the warm disc in the full-strength BLUE field (52, 92, 255;
the owner's explicit choice — the surround stays blue even though
beat-2 S2's narration says "red"); premultiplied shows a BLACK
surround. (ii) Zoom band: 13 edge texels of source row 64 magnified
with per-texel alpha values, a bilinear kernel footprint sweeping
the edge, and the output texel filled with the TRUE kernel mean of
the stored arrays (PIL's separable triangle kernel, verified offline
to match the 2-D resample exactly). (iii) Chained staged shrink
240 → 168 → 118 → 82 → 58 px, each stage a real resample of the
previous (straight: per-channel float resampling — NOT PIL RGBA
resize, which premultiplies internally; premultiplied: weight by
alpha, resample in float, divide back). The word "mipmapping"
appears nowhere on screen (Ep96 owns it).

VERIFICATION (from rendered pixels): beat-1 tallies read ×3 (t=3.3),
×6 (15.6), ×12 hold (22.3), ×12 frozen through the storage scene
with "Paid once, at storage ×3" (52.0), and ×12 + "this run ×0" with
the two-line summary at the payoff hold (93.6). Stack identity: the
straight and premultiplied chains' finished composites are the same
float computation — in-process frames at the two holds are
PIXEL-IDENTICAL (mean abs diff 0.0, max 0); rendered frames differ
only by codec noise (mean 1.52). Zoom band: rendered output texel
at the sweep's end (83.5, 50.5, 84.9) vs the kernel mean computed
directly from the source arrays (85.7, 50.8, 85.0) at alpha 0.594 —
agreement within x264 noise. Reveal views asserted equal to the
stored arrays with alpha forced opaque (max diff 1.0 = uint8
rounding, both panels). Fringe means at the final 58 px stage,
partial-alpha texels (0.03 < a < 0.97, n = 408), composited over
the panel colour: STRAIGHT (86.7, 42.2, 57.0) vs PREMULTIPLIED
(96.3, 40.0, 40.0) sampled from the rendered frame (source arrays:
(84.7, 44.7, 64.0) vs (96.3, 41.8, 45.0)) — the straight fringe
carries +17 more blue and −10 less red: decisively bluer, the same
relationship as the Dec 23 baseline at 96 px (straight (91, 81, 189)
vs premultiplied (115, 75, 149)). Portrait derivation checked:
tallies, formula strip, texel blocks and both 58 px sprites legible
inside the 720×405 band.

## TRIM TO UNDER 5 MINUTES (Dec 24, 2026)

Owner decision (Dec 24, 2026): no episode over 5 minutes; the
approved plan (files/doc-review/alpha-trim-proposals-2026-12-24.md)
cut this episode 814 -> 602 words. Executed as approved; final
narration count 602 words exactly — beats 175 / 147 / 135 / 145;
sentence counts 11 / 10 / 11 / 9. Eight one-word micro-trims
inside unprotected or already-compressed sentences landed the
count (plan per-item savings ran optimistic on em-dash
sentences, as on Ep23): beat 1 worked example drops "that is";
beat 2 opener drops "deeper", averaging sentence drops
"together", stored-color sentence drops "own"; beat 3 drops
"an alpha of zero" -> "zero alpha" and "perfectly precise" ->
"precise". All protected elements survive: the tally spine, the
worked 0.7 × 0.5 example, emission/occlusion, the collapsed
formula, beat 2's filtering demo and full Ep8 cross-reference,
beat 3's emitter definition and flame/flare/glow triplet, beat
4's formats split, consequences and the complete Ep26 handoff.

WORDING FIX (owner-approved with the plan): beat 2's
cross-reference now reads "Episode Eight blamed fringes on
blending in gamma space" (was "encoded space") — narration,
captions and all subtitle tracks; "encoded space" no longer
occurs anywhere in the episode's text. This closes the
rulings-pile item for this episode.

All four beats re-recorded whole (Rueful Umbrella,
umbrella_record.py). New raw takes 70.48 / 62.16 / 58.44 /
61.16 s at 139–149 wpm (no dragged takes). Fitted segments
(ATEMPO 0.92 + TAIL_PAD, pads unchanged): 77.04 / 68.08 /
63.75 / 66.48 s. NEW PLAIN TOTAL 275.34 s (4:35.3) — under
the 5:00 ceiling; the plan's ≈4:47 estimate assumed the old
takes' slower pace. Expected landscape-with-intro-outro
≈ 292 s (cards add ≈17 s).

timings.json re-derived (faster-whisper small; sentence counts
11/10/11/9 match). Anchors remapped in make_clips.py: beat 1
mid-stage re-based (emission labels and slot fade now key on
the emission sentence, new A[8]; formula at new A[9]; the
absolute tuned times 55.0/56.0/71.4/73.2 converted to
anchor-relative); beat 1's premultiplied replay now runs
inside the closing sentence with anchor-relative landings
(A[10]+1.5/+3.1/+4.7/+6.3), and the Porter-Duff OPERATOR
FLASH IS REMOVED — its narration sentence was cut by the
plan, and the series chip rule times on-screen text to spoken
words (documented deviation, visual only). Beat 2's absolute
demo times (sweeps, shrink steps, edge readouts in both
_filter_panel passes) converted to anchor-relative with the
step spacing compressed 2.3 -> 1.8 s to fit the shorter
sentences; closing band at new A[8]. Beat 3 float band/chip
at new A[9]/A[10]. Beat 4 closing band at new A[7]. All four
clips re-rendered and verified: decode clean, durations
77.13 / 68.17 / 63.83 / 66.57 s (segments +0.08–0.09 s).

Subtitles: translation tables edited for all 7 languages
(cuts deleted, compressions paralleled, gamma-space fix
carried into every language); all 9 tracks regenerated. Cue
counts: en 83, fr 76, es 73, it 76, pt-br 72, pt-pt 72,
zh 56, pa 69 (studio en 83 at +10 s). Translated scripts
regenerated. chapters.md regenerated (beat starts 0:10 /
1:27 / 2:35 / 3:38). Spelling sweep clean. Episode NOT
rebuilt on the VM; staged upload untouched — François
rebuilds on the Mac, then the replacement pass re-stages.
