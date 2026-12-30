# What is Interference? — build manifest (Ep37)

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

## SPLIT RE-CUT — Dec 26, 2026 (Light and Perception split, Package C)
This episode was re-cut from four beats to two. The former beats
3–4 (Coatings / Structural Color) now form **What is Thin-Film
Interference? (Ep38)** in `episodes/thin-film-interference/`,
carrying their takes, timings, plates and translations with them;
beats 3–4 audio was removed from this folder's `audio/` and
`audio-umbrella/` after the move was verified there.

- Beat 1 — When Waves Add, and When They Erase: **RE-RECORDED**
  (new take in `audio-umbrella/beat1.mp3`, timings current).
  Sentences 1–10 verbatim from the original; the falsified
  three-devices close was replaced by S11 "The rest of this
  episode is one such device: a soap film." and S12 "The next
  episode hires two more — a lens coating, and a butterfly."
  **206 words, 12 sentences.** Fitted length 92.739 s,
  speech_end 92.130 s, measured tail 0.609 s → TAIL_PAD
  {1: 0.12} (fleet ~0.73 s total tail), identical in panels.py,
  build_umbrella.py and make_clips.py.
- Beat 2 — Thin Films: Color from a Layer of Almost Nothing:
  inherited verbatim (original Dec 20, 2026 take). **199 words,
  9 sentences.** Total episode: **405 words.**
- make_clips.py beat 1 tail rewritten to match: at A[10]
  (82.37 s) a "One such device" header + the soap-film chip
  only; at A[11] (87.46 s) a "Next episode" label + the
  lens-coating and butterfly chips. Everything before A[10]
  unchanged. Beats 3–4 clip functions and renders removed.
- Subtitles regenerated (make_subtitles.py run Dec 26, 2026):
  tables trimmed to beats 1–2 in all 7 languages; beat-1
  sentences 11–12 are fresh translations of the two new
  sentences (pt-BR and pt-PT genuinely distinct). Cue counts:
  en 52, fr 51, es 47, it 49, pt-br 46, pt-pt 46, zh 29, pa 41
  (+ English Studio SRT, 52 cues).
- Chapters: 0:00 Intro / 0:10 beat 1 / 1:43 beat 2
  (seg1 = 92.739 + 0.12 = 92.86 s analytic).
- FONT FIX: DejaVuSans.ttf + DejaVuSans-Bold.ttf bundled in
  `fonts/`; make_clips.py resolves episode-local fonts first,
  system path as fallback (screen-door-transparency pattern).
- CARDS PENDING: intro/outro cards are generated centrally
  later — the card files in this folder predate the re-cut and
  are NOT current. No build was run in this pass (proof frames
  only); finals ride the next Mac build.

## SOURCE note
Narration sentences 1–10 of beat 1 and all of beat 2 are the
owner-approved script draft of Dec 20, 2026
(files/doc-review/ep75-interference-script-draft-2026-12-20.md),
verbatim. Facts are anchored in source.md. American "color" in
all show text.

## NARRATION note
Rueful Umbrella, one take per beat in audio-umbrella/. Beat 1's
take is the Dec 26, 2026 seam re-record; beat 2's take is the
original. Loudness chain is build_umbrella.py's standard
(compressor + measured loudnorm), applied at build time.
