# What is Iridescence? — build manifest (Ep38)

Goal: this episode must be re-creatable from scratch from this folder.
Run `python3 build.py` here (chain: make_clips.py → build_umbrella.py
→ make_subtitles.py → join_umbrella.py) to rebuild everything into
`out/`.

## SPLIT PRODUCTION — Dec 26, 2026 (Light and Perception split, Package C)
Created by splitting **What is Interference? (Ep37)** in two; this
episode is its former beats 3–4. The setup stub (stub.md) is
deleted — the episode is produced now.

- Beat 1 — Coatings: Interference Hired to Undo Reflection:
  **RE-RECORDED seam fix** (new take in
  `audio-umbrella/beat1.mp3`, 1,326,692 B; timings current).
  One sentence changed against the inherited beat: "Episode
  Seventy-Two left a problem on the table" → "The Fresnel effect
  left a problem on the table"; everything else verbatim.
  **202 words, 9 sentences.** Fitted length 88.696 s,
  speech_end 88.130 s, measured tail 0.566 s → TAIL_PAD
  {1: 0.16}, identical in panels.py, build_umbrella.py and
  make_clips.py.
- Beat 2 — Structural Color: The Butterfly's Stack of Films:
  inherited verbatim (former Interference beat 4 take,
  `audio-umbrella/beat2.mp3`, 1,305,572 B). **204 words,
  9 sentences.** Total episode: **406 words** — NOTE: the split
  design doc said 405; the panels count is 406 because the seam
  fix replaced the 2-word "Episode Seventy-Two" with the 3-word
  "The Fresnel effect" (+1 word over the original 201-word
  beat) — actual counted numbers govern.
- NEW CINEMATIC OPENING (beat 1, t < A[2] = 18.76 s): new plate
  `clips/plate-soapfilm.mp4` (1280×720, 24 fps, 10.00 s) —
  iridescent soap-film/oil-slick color play, dark photographic
  register, no people, no readable text. Generated as a still
  (no video generator available) and encoded as a 10 s plate
  with the color play carried programmatically (slow hue drift,
  ±28° over the 10 s loop, in the plate encode). Inherited
  overlays preserved over it: the "Now hire the same effect"
  title, the "Bare glass — About 4% reflected per surface" chip
  at A[1] (2.54 s) and the dozen-surfaces band. From A[2] the
  drawn quarter-wave coating cross-section is inherited
  unchanged (magnesium chip on word_start(1, 6, 5)).
- Beat functions re-based: old beat 3 → beat 1 (anchors(3)→(1),
  word_start(3,6,5)→(1,6,5)), old beat 4 → beat 2
  (anchors(4)→(2)). Plates in clips/: plate-soapfilm.mp4 (new),
  plate-morpho.mp4 (copied from interference — the only plate
  the inherited beat-2 function references; plate-lens.mp4 is
  NOT carried: its only use was the replaced opening).
- Subtitles (make_subtitles.py run Dec 26, 2026): tables are
  the parent episode's former beats 3–4 rows in all 7
  languages, with one edit per language — beat-1 sentence 2
  names the Fresnel effect instead of "episode seventy-two",
  minimally rewritten, rest of the row verbatim. Cue counts:
  en 53, fr 47, es 48, it 45, pt-br 44, pt-pt 44, zh 28, pa 40
  (+ English Studio SRT, 53 cues).
- Chapters: 0:00 Intro / 0:10 beat 1 / 1:39 beat 2
  (seg1 = 88.696 + 0.16 = 88.86 s analytic).
- FONT FIX: DejaVuSans.ttf + DejaVuSans-Bold.ttf bundled in
  `fonts/`; make_clips.py resolves episode-local fonts first,
  system path as fallback (screen-door-transparency pattern).
- CARDS PENDING: no intro/outro cards exist in this folder yet;
  they are generated centrally later. No build was run in this
  pass (proof frames only); finals ride the next Mac build.

## SOURCE note
Facts are anchored in source.md, carried from the parent
episode (coating and Morpho anchors are this episode's record).
American "color" in all show text.

## NARRATION note
Rueful Umbrella, one take per beat in audio-umbrella/. Beat 1's
take is the Dec 26, 2026 seam re-record; beat 2's take is the
parent episode's original. Loudness chain is
build_umbrella.py's standard, applied at build time.
