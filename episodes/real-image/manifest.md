# What is a Real Image? — build manifest

## SPLIT-OFF — Dec 26, 2026 (owner-approved recommended mix; Ep45)
Created from episodes/convex-lens/ beats 3–4, inherited whole:
392 narration words, NO re-record (takes md5-verified:
beat1 ex-beat3 769a6a31…, beat2 ex-beat4 e5a1a07e…; timings are
the parent's beats 3–4 subset). TAIL_PAD {1: 0.20} (the parent's
beat-3 pad; beat 2 is last). NEW cinematic opening on beat 1:
generated photographic plate clips/plate-forming.mp4 (1280×720,
24 fps, 10.000 s — candle at left, brass lens centre throwing its
cone, the inverted flame formed on the screen at right) under a
slow push-in glide for t < A[2] (20.65 s); the band "Every point
of the object, gathered to a point of its own" lands at A[1]
(2.96 s); the parent's ray diagram takes over complete at A[2].
Proof frames: hidden_files/optics-mix-proof-2026-12-26/real-image/
(opening-band, diagram-takeover verified). Subtitles regenerated
in all 8 tracks (en 44 cues; plain duration 153.11 s; estimated
final ≈2:50). Cards regenerated at the 169-order position
(hue 290.4°) — see the card pass note. make_clips.py carries the
episode-local fonts/ fix (DejaVu bundled) for the Mac build.

# What is a Convex Lens? — build manifest

Goal: this episode must be re-creatable from scratch from this
folder. Finals are produced by the owner's Mac build_all (chain:
build_umbrella.py → make_subtitles.py → join_umbrella.py);
make_clips.py, make_timings.py and the card tools were run here
on the VM during prep.

Prepared Dec 21, 2026 under the owner's production go for the
Optics and Lenses section, from the approved draft
(files/doc-review/ep81-convex-lens-script-draft-2026-12-21.md).
Final flat position (sections.json, Dec 21, 2026): **Episode
81**, in the Optics and Lenses section (80–87) of the
125-episode order. Card hue: hue(81) = ((81−1)×137.508) mod
360 = 200.6°.

STATUS (Dec 22, 2026): **PREP COMPLETE — render-ready.** The
beat-2 placement flag (below) was fixed on the owner's approval
and the full pipeline run: narration takes, timings.json,
TAIL_PAD patched, beat clips rendered and audited, subtitles
in all 8 tracks + studio SRT, chapters.md. Finals PENDING the
Mac build.

## ✅ FLAG RESOLVED — beat-2 refraction line (Dec 22, 2026)
The draft's beat-2 narration said refraction "gets an episode
of its own **later in this series**". In the final order,
Refraction is Episode 73 — it PRECEDES this episode (81), so
the line was false as drafted and the take was held on
Dec 21, 2026. The owner approved the minimal correction on
Dec 22, 2026 ("Fix it"): "refraction, which **got** an episode
of its own **earlier** in this series". Applied in script.md,
panels.py (NARR; DISPLAY derives from it) and the
make_subtitles.py tables — English plus all 7 translations,
each keeping its own style (FR "a eu … plus tôt", ES "tuvo …
antes", IT "ha avuto … più indietro", PT-BR/PT-PT "teve …
mais cedo", ZH 前面已经有了, PA ਪਹਿਲਾਂ … ਮਿਲ ਚੁੱਕਾ ਹੈ). Verified:
no future-form copy of the line survives anywhere in the
folder or in the generated subtitle/script outputs, and the
corrected line appears in the English subtitle track.
A full-episode audit of every spoken positional claim was run
before recording; all others check out against the final map:
focal length "gets an episode of its own, two episodes from
now" = Ep83 ✓; "Next episode turns the lentil inside out" =
Ep82 Concave Lens ✓; the beat-1 survey callback ("The survey
that opened this section said…") = Ep80, past tense ✓.

## SOURCE note
Narration is the owner-approved script draft of Dec 21, 2026,
used VERBATIM apart from the one approved clause above
(4 beats: 1 The Lentil That Gathers Light · 2 Two Bends, One
Crossing · 3 Real Images: Light That Actually Arrives · 4 The
Magnifier: An Image That Isn't There; 6/9/8/7 sentences).
Facts are anchored in source.md. American "color" in all
show text.

## NARRATION note
Rueful Umbrella (avocado_v2:vd2_somber_umbrella), one take per
beat in audio-umbrella/, recorded Dec 22, 2026 with
build-tools/umbrella_record.py. Raw takes 56.60 / 80.36 /
76.44 / 64.24 s; fitted at ATEMPO 0.92 → 61.52 / 87.35 /
83.09 / 69.83 s. TAIL_PAD {1: 0.35, 2: 0.39, 3: 0.20} brings
the first three joins to ≈0.72 s of air. Loudness is applied
in the build chain (−16 LUFS / TP −1.5 target).

## TIMINGS note
timings.json was produced with the episode's stock
make_timings.py using faster-whisper **small** (int8, word
timestamps) — no fallback was needed. Sentence counts match
the script exactly in every beat (6/9/8/7); the source field
inside timings.json states the model.

## VISUALS note
Cinematic-first per the owner's Dec 14, 2026 ruling. Plate
(1280×720, 24 fps, 10.000 s): plate-lens.mp4 — a biconvex lens
gathering a beam to a bright point, dark suite, no people, no
readable text (frame-verified). Drawn: the biconvex profile and
converging bundle, the two-bends ray with the burning-glass
scene, the three rules in one diagram, the real inverted image
on a screen, the magnifier's virtual image on dashed backward
extensions. The meniscus is not drawn or named, per the draft.

## CLIPS note
clips/beat1–4.mp4 rendered on the VM with make_clips.py
(30 fps, full segment length). Strict audit against fitted
take + TAIL_PAD: beat1 61.97 (exp 61.87, +0.10), beat2 87.83
(exp 87.74, +0.09), beat3 83.37 (exp 83.29, +0.08), beat4
69.90 (exp 69.83, +0.07) — all within 0.1 s and full-decode
verified with no errors. Plain episode total 302.7 s
(312.7 s with cards).

## SUBTITLES note
make_subtitles.py outputs: 8 language tracks + English studio
SRT in subtitles/. Cue counts: en 90, fr 80, es 75, it 75,
pt-br 72, pt-pt 72, zh 55, pa 67 (studio 90). Every track has
cues in all 4 beats and ends at 00:05:02,723. Translated
scripts script.<lang>.md ×7 regenerated from the corrected
tables.

## COVER VERIFICATION (owner requirement — from the rendered
cards themselves, frames read at 4.6 s)
- Landscape intro card in this folder shows "Episode 45" and
  "What is a Convex Lens?" — a PRE-RENUMBER card (hue 290.4°).
  Cards were regenerated at the final numbers by the Dec 21,
  2026 final card run on the Mac (Episode 81, hue 200.6°);
  the VM card copies were not pushed.
- Portrait intro card: "What is a Convex Lens?" only — no
  episode number, by design on portrait cards.

## FINALS
PENDING — prep-only mode (owner instruction, Dec 21, 2026,
09:58 EST). Non-syncing files pushed to the Mac Dec 22, 2026
(byte-verified): timings.json, script.md, chapters.md,
manifest.md, source.md, script.<lang>.md ×7, subtitles/
(9 SRTs). Synced automatically by the sync cron: folder-root
*.py (incl. the corrected panels.py / make_subtitles.py),
audio-umbrella/*.mp3, clips/*.mp4. Cards come from the Mac
final card run.

## 2D CONSTRUCTION REDRAW — Dec 28, 2026 (Optics 2D standard, Ep44 pattern-setter)
make_clips.py ONLY changed (md5 f80befaa02c8620c66b577a80120ee61, pushed
md5-verified). Both beats' numpy-3D constructions replaced by flat 2D
diagrams on the clean dark panel (10,10,14); render() bypasses the
cinematic plate composite for panel frames (_PANEL_FRAME). Beat 1 keeps
its cinematic plate opening for t < A[2]; the construction takes over
at A[2]. Shared lens geometry both beats: true biconvex profile from
circular arcs, half-height 160, R = 300 (sagitta ~46), glass blue
(120,170,255) alpha 95, outline (200,220,255) w6, rim arrowheads
outward, named "Biconvex lens" at introduction. PARENT SPHERES
(amended standard §2): each surface's arc extended dashed (w4) into
its full circle with centre of curvature marked (cross + dot + "C") —
beat 1 during the introduction window A[2]→A[3]−0.4 (left C below the
axis, right C above: the focal/centre rays cross the other two spots);
beat 2 at S1 setup only (t < 4.2 s, before the rays enter).
Beat 1: object arrow (FG w8), three gold principal rays (parallel /
centre / focal, thin-lens f = 180 px), screen bar with the inverted
gold image arrow ON it; A[5] object slides nearer and the image plane
recedes; A[6] focus search — lens slides ±14 px, screen searches
±90 px around the image plane, image arrow blurred/ghosted off-plane
(continuations clipped at the bar) and solid sharp at the plane; A[7]
image grows then shrinks to a miniature. "Screen" label moved from
(950,562) to beside the bar top (sxp+18,300, anchor lm) — the 562
baseline was struck by the focal ray / tall image arrows (M5-class);
"Upside down — and real" moved (830,230) → (830,252) for air under
the new lens-name label (M4).
Beat 2 (anchors A = [0, 5.63, 12.13, 29.74, 34.04, 49.67, 59.87]):
S1 axis + object inside f (object x500, lens x660, f = 256 px) + F
marks BOTH sides (ticks + "F" below axis; the old single cyan F mark
at x430 is gone); S2 (A[1]) two solid-gold principal rays leaving the
lens still spreading; S3 (A[2]) cyan dashed (16/12, w5) back-
projections to the dashed upright virtual arrow (x233, 2.67x) +
existing label "Virtual image — upright, larger" (moved (330,480) →
(300,530): the object label now sits at (500,478), M4 stagger), eye
glyph fades in at A[2]+7 s with the rays extended to it; S4 (A[3])
gold line at y144 (existing wording) + screen bar sliding into the
cone to x900 catching a diffuse wash, rays clipped at the bar, out by
A[4]; S5 construction complete and still — "The magnifying glass"
chip REMOVED (standard §5 sanctioned); S6 (A[5]) existing band line
at y610, all diagram ink kept out of y585–640, band now end-gated at
A[6] (M2); S7 (A[6]) construction + every label + gold line + band
fade fully out within 1.5 s, then "Next — the lens turned inside
out" stands alone centred at (640,360) for the rest of the beat.
TEXT FIX: drawn line "Next — the lentil turned inside out" →
"Next — the lens turned inside out" (make_clips.py only; narration /
subtitle "lentil" occurrences are the recorded narration and STAY —
see the build report). Build: Mac, lock-serialized, BUILD EXIT 0.
Verify: joined masters 170.133333 s (canonical 170.133, Δ 0.0003),
8 subtitle streams both orientations, all 9 SRT md5s byte-identical
to backup, intro/outro card md5s unchanged. New masters: landscape
604e4c57aa3df1631bd1efb36cf132d3, portrait
2f58f165abf6a113bd003e3108d0e746. Backup:
files/hidden_files/optics-2d-backup-2026-12-28/real-image/ (Mac
masters both orientations + VM staging + MD5SUMS.txt). Proof frames
(17, joined master): files/hidden_files/optics-2d-proof-2026-12-28/
real-image/. Staging package ep44-real-image refreshed (landscape
master replaced, md5-verified; SRTs/thumbnail/description identical).
