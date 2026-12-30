# What is Order-Independent Transparency? — build manifest

Goal: this episode must be re-creatable from scratch from this
folder. Run `python3 build.py` here (chain: make_clips.py →
build_umbrella.py → make_subtitles.py → join_umbrella.py) to
rebuild everything into `out/`.

Produced Dec 24, 2026 under the owner's same-day production
commission (he looked for the episode on YouTube and asked for
it there). The episode was inserted into the Alpha Compositing
section on Dec 24, 2026 as **Episode 26** (Alpha Compositing
22–28) of the 152-episode order; sections.json is the source
of truth. Card hue: hue(26) = ((26−1)×137.508) mod 360 = 197.7°.

STATUS (Dec 24, 2026): PRODUCED AND BUILT ON THE VM (the
owner's commission asked for the finished episode, so this one
was built here rather than prep-only). Finals in `out/`:
landscape-with-intro-outro **248.63 s**, portrait-native
**248.70 s**, each 1 video + 1 audio + **8 subtitle streams**,
full decode clean, join self-checks OK. A staging package sits
in files/publishing/staging/alpha-section/
ep26-order-independent-transparency/ (READY FOR STAGING
UPLOAD; nothing uploaded by production).

## SOURCE note
Script written for this production (script.md): 4 beats —
1 The Order That Does Not Exist · 2 Exact, and Expensive ·
3 The Approximation Everyone Ships · 4 Where It Lives;
sentences 7/7/10/7. Every load-bearing claim was audited
against primary sources BEFORE recording, per the owner's
standing rule: files/doc-review/
ep26-oit-claim-audit-2026-12-24.md (20 claims; McGuire &
Bavoil, JCGT 2013, read in full; Everitt, NVIDIA 2001; Yang
et al., CGF 2010). Facts are anchored in source.md. Production
rules the audit imposed: no engine is named anywhere (the
paper's Unreal Engine 3 figure is a test scene, not a
shipping claim); McGuire & Bavoil are named by surname with
the year spoken "twenty thirteen"; "over" is stated
non-commutative only (it is associative — the script never
claims otherwise); depth peeling's inventor is not named
(Mammen 1989 / Everitt 2001 priority is two-sided). The
closing "That is the next episode" is positionally true —
Additive Blending is Ep27. American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take
per beat in audio-umbrella/, recorded Dec 24, 2026.
Narration-only word count **540** (129/137/147/127), counted
and verified BEFORE recording, inside the Dec 23, 2026 length
standard (~530 complex / 660 hard cap). Raw takes 49.40 /
51.52 / 59.92 / 51.64 s; fitted at ATEMPO 0.92. TAIL_PAD
{1: 0.05, 2: 0.16, 3: 0.44}, set from the measured ASR
speech-end tails, brings the first three joins to ≈0.72 s of
air. Timings derived with faster-whisper (small model).
Loudness at build time: the series chain, −16 LUFS /
TP −1.5 target. Plain cut 231.61 s; final with cards
248.63 s (4:09) — under the 5:00 ceiling.

## VISUALS note
Fully programmatic renderer (make_clips.py) — the
transparency math is COMPUTED, never painted. A software
renderer at 640×360 evaluates real premultiplied fragments
(three pinwheel panes whose depth order genuinely cycles —
all six orders occur in the triple-overlap region in
near-equal shares, measured; a glass volume; 110 drifting
particles), finished with upscale/bloom/grain/vignette in
the series' dark register; overlays at full resolution.
Beat 1: surfaces draw in per-object submission order with a
live draw-order readout; centre markers carry the panes'
true centre depths (all 4.88 — the sorter's dilemma in one
number); per-pixel probes show the three cyclic orders
A→B→C, B→C→A, C→A→B read from the live depth maps; the
closing stretch cycles all six pane permutations (the image
changes each time) before settling on the per-pixel-correct
composite. Beat 2: depth peeling extracts the scene's five
real per-pixel layers in five passes with accumulating
layer thumbnails; the linked-list demo collects the real
fragments of a 20×19-cell patch (1,874 fragments) into
per-pixel lists, sorts them on the spoken word, and
composites; the pool meter uses the scene's real fragment
counts (typical frame 124,386; busy frame 163,367).
Beat 3: weighted blended OIT per McGuire & Bavoil eq. 6/7
verbatim (float64 accumulation), the three buffers shown
building fragment by fragment, then the proof: the draw
order shuffles while the resolved image does not change —
measured in-process: float64 accumulation max abs diff
between two opposite orders 1.8e-15 (rounding only),
resolved image identical. The honesty shot is a true split
render: behind a near pane of α 0.92, the far pane's overlap
luminance is 0.149 exact vs 0.271 weighted blended (1.82×
bleed). Beat 4: a shipped-style diorama (glass canopy,
strand-textured hair cards, particle fountain) resolved
with the same weighted blend; the additive bridge adds two
plateau discs whose overlap measures 0.999 ≈ the spoken
0.45 + 0.55 = 1.00. Chips land on their spoken words
(anchors from timings.json). Beat clips at full segment
length, 1280×720, 30 fps: 53.73 / 56.17 / 65.57 / 56.13 s,
all decode clean. (One clip-render crash was fixed and the
render relaunched once under the standing retry
authorization: a PIL rounded_rectangle on a sub-radius pool
bar fill at the pool phase's first frames.)

## COVER VERIFICATION (from the rendered cards, frames at 6.5 s)
- Landscape intro card: "Episode 26" and "What is
  Order-Independent Transparency?" seen exactly, Title Case;
  azure mosaic at the Ep26 golden-angle hue (197.7° from
  sections.json position).
- Portrait intro card: "What is Order-Independent
  Transparency?" — title only, no episode number (the
  Nov 26, 2026 rule).
- In-final frame at 6.5 s of the landscape final re-verified
  after the join: card reads "Episode 26" ✓.
- Outro cards: the shared series outro hue-rotated to 197.7°.

## SUBTITLES
subtitles/ holds 8 SRTs timed against the PLAIN cut plus
order-independent-transparency.en.studio.srt. Plain total
231.61 s. Cue counts: en 70, fr 64, es 62, it 62, pt-br 61,
pt-pt 60, zh 47, pa 55. Content check: first cue at the
episode opening in every language; beat-1 text matches
script.md / script.<lang>.md sentence 1 in all 8 languages
(pt-BR and pt-PT distinct) ✓. Terminology matched to the
section's tables (premultiplied-alpha): "over" kept;
premultiplied in the sibling's forms; Porter-Duff in the
sibling's per-language renderings. "Revealage" — McGuire &
Bavoil's own coinage — is kept untranslated in every
language (the section's OpenEXR precedent). Depth peeling
keeps its English name in fr/es/it/pt, is 深度剥离 in
Chinese, transliterated in Punjabi. Translated scripts
script.<lang>.md — machine drafts, native review
recommended.

## TIMINGS note
timings.json from make_timings.py (faster-whisper small,
ASR on the fitted takes): sentence counts 7/7/10/7 match
the script; sentence starts (fitted, s) — beat 1: 0 / 9.33 /
21.07 / 28.28 / 38.24 / 43.83 / 49.41; beat 2: 0 / 3.78 /
19.67 / 24.20 / 37.11 / 50.35 / 52.44; beat 3: 0 / 3.91 /
9.87 / 12.17 / 22.15 / 34.17 / 38.37 / 44.26 / 50.80 /
56.65; beat 4: 0 / 2.85 / 13.20 / 22.59 / 35.24 / 45.87 /
54.11. Chapters (chapters.md) from the built segment
durations 53.77 / 56.18 / 65.65 / 56.22 s: beats at 0:10 /
1:03 / 1:59 / 3:05.

## Dec 24, 2026 (late) — beat-1 probe-label flicker fix

Owner, watching the staged upload: "The abc letters flicker in this
scene." Diagnosis (code + rendered frames): beat1() re-ran
live_probe() EVERY frame against the animated pinwheel depth maps;
it returns the first candidate whose current order matches, and
near a depth tie that pick flipped between two pixels — probe
('A','B','C') jumped grid (320,180)<->(324,186) on 43 of window 1's
153 frames — so the crosshair and its letter stack jittered at
frame rate. The letters' content never changed; the anchor moved.
Compounding it, the default tag anchor put the lower stack's header
across pane B's centre dot ("Front to ba" + dot in the owner's
grab), and in window 2 the connecting arcs were drawn AFTER the
tags, so they could overdraw them.

Fix (make_clips.py only; geometry, colours, permutation sequence,
timings, narration, captions and beats 2-4 untouched): new
fixed_probes() chooses each probe ONCE per window — a candidate
whose true order equals the shown order on EVERY frame of the
window (frame-by-frame check against the animated depth maps;
midpoint-margin snapshot alone was not enough — window 2's tied
candidate (345,247) is wrong on 88/289 frames), tie-broken by the
largest minimum depth separation at the window midpoint — plus a
tag-anchor placement search that keeps the stacks clear of each
other, the crosshairs, and (window 1) the centre callouts. The
letter stacks are now drawn at the very end of beat 1, on top of
panes, particles, crosshairs, arcs and callouts. Picks: W1 ABC
(704,482) tag (554,508), BCA (698,258) tag (548,166); W2 ABC
(704,482) tag (554,390), BCA (704,266) tag (554,292), CAB
(488,342) tag (338,368). Order violations after fix: 0/155 and
0/289 frames.

Rebuilt on the VM (beat-1 clips re-rendered; clean_all +
build_all, SUMMARY OK 1809 s). Finals unchanged: landscape-with-
intro-outro 248.63 s, portrait 248.70 s, 8 subtitle streams each
(cue counts identical), join checks OK, full decode clean, card
still "Episode 26". Frame-diff verification on the shipped
landscape final (tight letters boxes, consecutive frames, steady
state): W1 BCA letters max diff>40 = 0 px (135 pairs), W1 ABC = 1,
W2 BCA = 0, W2 CAB = 0; letter-mask bounding boxes constant in all
five stacks (count wobble <=7 px = h264 AA-edge noise). The only
larger in-box events are the three arcs' scripted fade-in onsets
passing BEHIND the text (glyph masks stationary) — pre-existing
design, arcs now under the tags. (Pre-fix comparison: ~250 changed
px in the label zone on many consecutive frames.) Staging package
NOT updated and nothing uploaded — a CRF 26 portrait preview is at
out/preview-ep26-portrait-crf26.mp4 (10.0 MB) for the owner's
verdict first.
