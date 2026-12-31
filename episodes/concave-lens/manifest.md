# What is a Concave Lens? — build manifest

## TRIM — Dec 26, 2026 (owner-approved recommended mix; Ep46)
Narration words per beat now [135, 173, 170, 159] (total 637). Beats [1, 2, 3, 4] re-recorded whole (Rueful Umbrella); timings re-derived; TAIL_PAD re-measured {1: 0.2, 2: 0.25, 3: 0.49}; subtitles regenerated in all 8 tracks; plain duration 273.85 s, estimated final ≈4:51. Beat 4's close carries the seam repair: aberration is told three episodes from now under the mix (was two). Beat 4's second sentence drops the approved draft's 'the same bookkeeping as beat two' — planning language sitting in spoken narration — replaced by 'the prescription is written with a minus sign for exactly this reason'; FLAGGED for the owner. The on-screen closing line in make_clips.py was corrected to 'three episodes from now' in the same pass. Beat 2's close (focal length decides the angle = the next episode's whole subject) is TRUE under the mix and kept. Pre-trim out/ finals are STALE.


Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep (Dec 21, 2026).

Produced Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, on the approved draft
(files/doc-review/ep46-concave-lens-script-draft-2026-12-21.md),
used verbatim. Final flat position (sections.json, Dec 21, 2026):
**Episode 82**, in the Optics and Lenses section (80–87) of
the 108-episode order. Card hue: hue(46) =
((46−1)×137.508) mod 360 = 67.9°.

STATUS (Dec 21, 2026): PREP COMPLETE except landscape beat clips
— see CLIPS note. Everything build_all.py consumes is in place:
script.md, narration takes, timings.json, TAIL_PAD patched,
cards, subtitles, chapters.md. Finals PENDING the Mac build.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM (4 beats: 1 Thin in the Middle · 2 The Point the Light Never Visits · 3 Only Virtual Images · 4 Fixing the Eye, and Teaming Up; 8/8/10/6 sentences).
Facts are anchored in source.md. Spelling follows the owner's
Dec 20, 2026 rule: American "color" in all show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 21, 2026 with
build-tools/umbrella_record.py. Raw takes 64.96 / 78.44 / 83.08 / 73.24 s; fitted
at ATEMPO 0.92. TAIL_PAD {1: 0.37, 2: 0.31, 3: 0.55} brings the first three
joins to ≈0.72 s of air. Loudness is applied in the build chain
(−16 LUFS / TP −1.5 target).

## TIMINGS note (deviation, disclosed)
timings.json was produced per-beat with a driver using
faster-whisper **tiny** (int8) instead of the template's small
model: on Dec 21, 2026 the VM was shared by the full parallel
production fleet and the small model was OOM-killed on every
attempt (six full-run attempts plus per-beat small and base
attempts). Sentence counts match the script exactly in every
beat; the source field inside timings.json states the model
honestly. One alignment crash (focal-length beat 1, a number
expansion edge in the inherited table) was worked around in the
driver only; the episode's make_timings.py is unmodified.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s, dark photographic register, no
people, no readable text): plate-glasses.mp4 (eyeglasses on a dark surface, thin-edge lens profile in the glass). The diverging geometry is genuinely diagrammatic and stays drawn: the biconcave profile, parallel rays spreading on exit, dashed backward extensions to the virtual focal point and to the upright virtual image, the negative-meniscus eye correction, the peephole band (a band only — a real door viewer is multi-element, per the draft's flag, and is not drawn as a single element).
Four frames per episode were spot-checked during prep; five
text-overlap defects found in the first pass (concave beat 2,
aberration beat 1, zoom beat 3, coating beat 2) were fixed in
make_clips.py and re-verified from re-rendered frames.

## CLIPS note
clips/beat1–4.mp4 render on the VM with make_clips.py (30 fps,
full segment length; expected segment durations ≈ the fitted
takes plus TAIL_PAD; episode total 5:37 including the
10 s intro card — see chapters.md). Rendering ran under extreme
fleet contention on Dec 21, 2026 and was still in progress when
this manifest was written; per-beat render workers retry
automatically and skip finished beats. If any beat clip is
missing when the parent syncs, run `python3 make_clips.py` in
this folder on the Mac first (all inputs it needs — timings,
plates, panels — are in place), then build_all.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s, FINAL numbers)
- Landscape intro card: "Episode 46" (pre-atlas card; regenerated as Episode 82 in the final card run) and "What is a Concave Lens?"
  seen exactly, Title Case; card-tool hue 67.9° =
  golden-angle hue(46). 
- Portrait intro card: "What is a Concave Lens?" only — no episode number,
  by design on portrait cards.

## SUBTITLES note
subtitles/ holds 8 SRTs (en default; es/fr/it/pa/pt-br/pt-pt/
zh) plus the English Studio SRT; script.<lang>.md translated
scripts alongside script.md — machine-draft translations,
sentence-aligned to the English in every language. English cue
count 93.

## FINALS
PENDING — prep-only mode (owner instruction, Dec 21, 2026, 09:58
EST): no finals were produced on the VM. When the owner fires
build_all on the Mac, this folder produces landscape + portrait
finals with exactly 8 subtitle tracks (en default; es/fr/it/pa/
pt-br/pt-pt/zh) into files/out/. Non-syncing files the parent
must bulk-push to the Mac for this episode: intro-card.mp4,
intro-card-portrait.mp4, outro-card-landscape.mp4,
outro-card-portrait.mp4, timings.json, script.md,
script.<lang>.md (x7), subtitles/ (9 files), chapters.md,
manifest.md, source.md. Synced automatically: folder-root *.py,
audio-umbrella/*.mp3, clips/*.mp4.


---
ATLAS RENUMBER (Dec 22, 2026): this episode's final number is Episode 82 (Optics and Lenses, Episodes 80–87, in the 125-episode final order). Card verifications in this file cite the pre-atlas card; cards were regenerated at the final numbers by the Dec 21, 2026 final card run on the Mac, and the VM card copies were not pushed.

## 2D CONSTRUCTION REDRAW — Dec 28, 2026 (optics 2D standard)
All ray constructions redrawn as clean 2D diagrams on the dark
panel (make_clips.py only; narration/audio/subtitles/timings/cards
unchanged). Beat 1: opening cinematic kept; main construction =
axis -> true biconcave profile (R 260, height 320) named "Concave
lens", with BOTH surfaces' parent spheres (dashed full circles,
centres of curvature on the opposite sides of the glass, cross+dot
"C" marks, dashed radius lines — amended standard §2, mandatory
for Ep45) fading out at A[3] as the traced parallel bundle (Snell,
n=1.52) spreads wider than it arrived. Beat 2: diverging bundle,
cyan dashed back-projections to the traced virtual focal point
(F, cyan dashed tick), screen bar with gold wash patch widened to
the traced spread; ± chips unchanged at y560-648. Beat 3: object
arrow -> traced rays -> cyan dashed back-projections -> smaller
upright virtual arrow between lens and F, eye glyph; the face-on
page-through-the-lens passage (A[7]<=t<A[8]) KEEPS its rendered
3D view (through-lens scene, not a construction). Beat 4: myopia
in profile (bold eye circle, red retina arc): focus short of the
retina, then the named concave profile in front spreads the rays
onto the retina (labels crossfade staggered); Galilean pairing =
convex objective + concave eyepiece at the same height inside the
tube outline, one bundle traced through both; construction fades
out at A[5] so the closing lines stand alone on the panel.
Text: no wording removed; two elements MOVED for clearance (beat 2
"The patch widens..." line to y150 centred x615, beat 2 sub-line
"The light behaves..." to (270,472), "Screen" label right of the
bar); added words are only the mandated introduction labels
("Concave lens", "C" symbols). Known inherent overlay: beat 1's
steepest exiting ray passes behind the translucent "Diverging"
chip (fan geometry; chip text fully legible). A fade bug found in
proofing (ImageDraw does not alpha-blend; panel frames drop
alpha) is fixed by pre-blending diagram ink against the panel in
_ac(). Backup: hidden_files/optics-2d-backup-2026-12-28/
concave-lens/ (Mac masters both orientations + staging package +
source, MD5SUMS.txt). Proof frames (27+2):
hidden_files/optics-2d-proof-2026-12-28/concave-lens/.
Verified on the joined masters: landscape 290.900 s (canonical
290.900), portrait 290.933 s, 8 subtitle streams each, SRTs
byte-identical to backup, card files md5-unchanged. New landscape
master md5 62389339a4780c26db699bd0520fcd79; staging package
refreshed. Build note: the section lock was found stale once
(holder gone, no build running) and removed so the queue could
proceed; builds remained serialized.

ICON AUDIT (Dec 31, 2026 — doc-review/optics-icon-audit-2026-12-31.md):
beat 3's through-the-lens passage (A[7] <= t < A[8], the "Look
through a concave lens at this page" sentence) no longer renders
the bar-pattern wall. It is now the photographic plate
clips/plate-page.png: a generated cinematic photograph of a
rimmed concave lens standing over a printed book page (no people,
no readable text), with the through-glass print composited
minified to 0.55x and upright (generated book plate + generated
full-page print texture, ellipse-masked composite, glass sheen
restored from the blurred original interior; recipe in the audit
doc). The image model twice drew the glass as a magnifier
(print enlarged) — the minification is composited, not generated,
so the physics reads correctly. _page_plate() in make_clips.py
serves the plate with a 1.00 -> 1.035 push-in; the passage's two
text overlays, anchors, narration and all other beats are
untouched.
Build note from the same pass: the passage takes the panel path
(_set_panel(True)) so render() does not run the plate through
_cine()'s luminance composite, which blends any dark photographic
frame with the default scene plate (first audit build showed a
double exposure; fixed in commit 8d2958e and re-rendered). Built
in the VM tree (Mac clone contended by other crews' in-flight
changes): landscape 290.900 s, md5 1e59bf05593965fbd9d319256622b3f2;
portrait 290.933 s, md5 418c51f75d885ca30b619829f4952a4a; staging
package refreshed, 16 subtitle files verified.
