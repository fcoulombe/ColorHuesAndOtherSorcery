# What is a Convex Lens? — build manifest

## SPLIT — Dec 26, 2026 (owner-approved recommended mix; series 169)
Re-cut to beats 1–2 (Ep44, 381 narration words). Beats 3–4 became
"What is a Real Image?" (Ep45, episodes/real-image/). Beat 2
RE-RECORDED whole (Rueful Umbrella) for the seam repair: the
focal-length tease now reads "three episodes from now" (Focal
Length is Ep47); new take 78.12 s raw / 84.91 s fitted,
speech_end 84.587, tail 0.326 (beat 2 is last — no TAIL_PAD).
TAIL_PAD {1: 0.35} (beat 1 unchanged: tail 0.370 + 0.35 = 0.72 s
of air at the join). Timings re-derived (faster-whisper small);
subtitles regenerated in all 8 tracks (en 46 cues; the corrected
closing line verified in all 7 translations). Estimated final
≈2:44 (plain 146.79 s + cards). Cards regenerated at the
169-order position (hue 152.8°) — see the card pass note.
Pre-split out/ finals and clips/beat3–4 renders are STALE.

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
